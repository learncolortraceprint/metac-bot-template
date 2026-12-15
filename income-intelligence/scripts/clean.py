"""Post-build cleaning of RESEARCH_DATABASE.sqlite (run after build_db.py; idempotent).
1. Assign model_id to unclassified records by transparent keyword rules (logged in notes as 'model_id: rule').
2. Normalise status ('declining' -> active, with note).
3. Halal screen for known excluded categories not flagged by collectors.
4. Mark duplicates: is_primary=1 for the best-evidenced record per normalised name.
"""
import sqlite3, os, re
DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "deliverables", "RESEARCH_DATABASE.sqlite")
con = sqlite3.connect(DB)
NUMERIC = ["monthly_revenue_usd","mrr_usd","monthly_profit_usd","est_opex_usd_month","cac_usd",
           "startup_capital_usd","owner_hours_week","asking_price_usd"]
for col in NUMERIC:  # 0. type validation: misplaced text goes to notes, field -> NULL
    bad = con.execute(f"SELECT business_id,{col} FROM businesses WHERE {col} IS NOT NULL AND typeof({col}) NOT IN ('integer','real')").fetchall()
    for bid, val in bad:
        con.execute(f"UPDATE businesses SET {col}=NULL, notes=COALESCE(notes,'')||? WHERE business_id=?", (f"; [moved from {col}: {val}]", bid))
    if bad: print(f"type-fixed {len(bad)} values in {col}")
RULES = [  # (regex over name+niche+problem, model_id) first match wins
 (r"chrome extension|extensions? for (gemini|chatgpt)", "chrome_extension"),
 (r"shopify app|built for shopify", "shopify_app"),
 (r"wordpress|\bwp\b", "wordpress_plugin"),
 (r"\bapi\b|sdk|mcp", "api_business"),
 (r"ios|iphone|android|mobile app|app store|superwall|revenuecat|fitness app|calorie|habit", "mobile_app"),
 (r"faceless|youtube automation|short-form videos on autopilot", "ai_workflow"),
 (r"agency|done-for-you|we (build|provide|sell|submit|find)|services?\b|consulting|help desk|content production", "productized_service"),
 (r"perfume|fragrance|furniture|watch|ecommerce brand|cpg|esim|luxury", "ecommerce"),
 (r"course|education|exam|sat\b|interview|learn|coding adventure|teach", "digital_product"),
 (r"job search|jobs posted|directory|directories", "niche_directory"),
 (r"newsletter", "paid_newsletter"),
 (r"community|creators? .*(make living|sell)", "membership"),
 (r"lead|prospect|outreach|sdr|gtm|dialer|linkedin|reddit", "ai_agent"),
 (r"\bai\b|gpt|llm|generat|video|image|voice", "ai_workflow"),
 (r"mac app|macos|windows|desktop|taskbar", "micro_saas"),
 (r".", "micro_saas"),
]
HARAM = re.compile(r"prediction market|betting|sportsbook|casino|astrology|fortune-telling|tarot|psychic|loot ?box|trading signal|forex signal|adult|onlyfans|erotic|vape|alcohol|pork|hormone prescrib", re.I)
for bid, name, niche, prob, notes in con.execute(
        "SELECT business_id,name,niche,problem_solved,notes FROM businesses WHERE model_id IS NULL").fetchall():
    text = " ".join(filter(None, [name, niche, prob])).lower()
    mid = next(m for rx, m in RULES if re.search(rx, text))
    con.execute("UPDATE businesses SET model_id=?, notes=? WHERE business_id=?",
                (mid, "; ".join(filter(None, [notes, f"model_id assigned by keyword rule -> {mid} (unverified)"])), bid))
con.execute("UPDATE businesses SET status='active', notes=COALESCE(notes,'')||'; DECLINING' WHERE status='declining'")
for bid, text in con.execute("SELECT business_id, COALESCE(name,'')||' '||COALESCE(niche,'')||' '||COALESCE(problem_solved,'') FROM businesses WHERE halal_ok IS NOT 0").fetchall():
    if HARAM.search(text):
        con.execute("UPDATE businesses SET halal_ok=0, notes=COALESCE(notes,'')||'; halal_ok=0 by lead keyword screen' WHERE business_id=?", (bid,))
cols = [r[1] for r in con.execute("PRAGMA table_info(businesses)")]
if "is_primary" not in cols:
    con.execute("ALTER TABLE businesses ADD COLUMN is_primary INTEGER DEFAULT 0")
    con.execute("ALTER TABLE businesses ADD COLUMN norm_name TEXT")
con.execute("UPDATE businesses SET norm_name = lower(trim(name)), is_primary=0")
# generic anonymous names are never merged
rank = {"verified": 0, "broker_listed": 1, "founder_reported": 2, "third_party_est": 3}
groups = {}
for bid, nn, ev, prof, rev in con.execute("SELECT business_id,norm_name,revenue_evidence,monthly_profit_usd,monthly_revenue_usd FROM businesses"):
    key = nn if not re.match(r"^(anonymous|stealth|private|confidential|hidden|unnamed)", nn or "") else f"#{bid}"
    score = (rank.get(ev, 9), prof is None, rev is None)
    if key not in groups or score < groups[key][0]:
        groups[key] = (score, bid)
con.executemany("UPDATE businesses SET is_primary=1 WHERE business_id=?", [(b,) for _, b in groups.values()])
# same TrustMRR startup page captured twice under different names (skeptic_A: ids 75/562) -> keep one
dups = con.execute("""SELECT source_url, MIN(business_id) FROM businesses WHERE is_primary=1 AND source_url LIKE '%/startup/%.md'
    GROUP BY source_url HAVING COUNT(*)>1""").fetchall()
for url, keep in dups:
    con.execute("UPDATE businesses SET is_primary=0 WHERE source_url=? AND business_id<>? AND is_primary=1", (url, keep))
print("same-page duplicates collapsed:", len(dups))
con.execute("UPDATE businesses SET source_date='2020-11-07', confidence='low', notes=COALESCE(notes,'')||'; source is a 2020 Indie Hackers post (redated by skeptic audit)' WHERE name LIKE 'Agile Docs%'")
con.execute("DROP VIEW IF EXISTS v_businesses")
con.execute("CREATE VIEW v_businesses AS SELECT * FROM businesses WHERE is_primary=1")
con.commit()
q = lambda s: con.execute(s).fetchone()[0]
print("unique (primary) businesses:", q("SELECT COUNT(*) FROM v_businesses"),
      "| halal-excluded:", q("SELECT COUNT(*) FROM v_businesses WHERE halal_ok=0"),
      "| null model:", q("SELECT COUNT(*) FROM businesses WHERE model_id IS NULL"),
      "| with profit:", q("SELECT COUNT(*) FROM v_businesses WHERE monthly_profit_usd IS NOT NULL"),
      "| failed/shut:", q("SELECT COUNT(*) FROM v_businesses WHERE status IN ('failed','shut_down')"))

# 4b. Records whose figure came from a TrustMRR 'recommended startups' panel on ANOTHER startup's page (skeptic_B audit)
for nm in ["Nostalgiebuch","Setup Ai - Chart Analysis","Stealth Company (ai-photo-editor-app)","Karmable, Inc."]:
    con.execute("""UPDATE businesses SET confidence='medium', notes=COALESCE(notes,'')||'; figure read from the recommended-startups panel on the source page (a different startup''s page); verify on the business''s own TrustMRR page' WHERE name=?""", (nm,))
con.commit()

# 5. Apply skeptic verdicts (Phase 7) if present: analysis/skeptic_verdicts.json = [{name, verdict, notes, extra_penalty, extra_penalty_reason}]
import json
SV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analysis", "skeptic_verdicts.json")
if os.path.exists(SV):
    n = 0
    for v in json.load(open(SV)):
        cur = con.execute("SELECT penalty, penalty_reasons FROM opportunities WHERE name=?", (v["name"],)).fetchone()
        if not cur:
            print("skeptic verdict for unknown opportunity:", v["name"]); continue
        pen = (cur[0] or 0) + (v.get("extra_penalty") or 0)
        reasons = "; ".join(filter(None, [cur[1], f"skeptic: {v['extra_penalty_reason']}" if v.get("extra_penalty") else None]))
        con.execute("""UPDATE opportunities SET skeptic_verdict=?, skeptic_notes=?, penalty=?, penalty_reasons=?,
            total_score = s_profit+s_automation+s_wtp+s_recurring+s_capital+s_cac+s_time_to_rev+s_defensibility-? WHERE name=?""",
            (v["verdict"], v.get("notes"), pen, reasons, pen, v["name"]))
        n += 1
    con.commit(); print("skeptic verdicts applied:", n)

# 6. Fairness: opportunities no skeptic reviewed get a provisional penalty = median skeptic extra penalty,
#    so reviewed and unreviewed items rank on equal footing (Phase 7). Clearly labelled; replaced if later reviewed.
if os.path.exists(SV):
    import statistics
    med = statistics.median([(x.get("extra_penalty") or 0) for x in json.load(open(SV))])
    con.execute("""UPDATE opportunities SET skeptic_verdict='not reviewed (provisional penalty)', penalty=COALESCE(penalty,0)+?,
        penalty_reasons=COALESCE(penalty_reasons,'')||?, total_score=total_score-? WHERE skeptic_verdict IS NULL""",
        (med, f"; provisional -{med}: median skeptic penalty, not individually reviewed", med))
    con.commit(); print("provisional penalty applied to unreviewed opportunities:", med)
