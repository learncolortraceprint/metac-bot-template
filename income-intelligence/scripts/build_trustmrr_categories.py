"""Build staging/agent_trustmrr.jsonl from transcribed TrustMRR category cards and startup .md extracts.

Usage: python3 -I scripts/build_trustmrr_categories.py
Inputs : raw/trustmrr_cat_*_2026-12-15.json   (cards: name, slug, desc, rev30, mrr, total, for_sale)
         raw/trustmrr_startups/*.json         (detail extracts from https://trustmrr.com/startup/{slug}.md)
Output : staging/agent_trustmrr.jsonl
Skips slugs/names already present in staging/trustmrr_home.jsonl and staging/trustmrr_api.jsonl
(except the detail-page records, which carry new fields: margin, channels, pricing, monthly history).
TrustMRR revenue = 'verified' (payment-provider API). Founder-entered profit margin = 'founder_reported'.
"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-15"
AGENT = "agent_trustmrr"
GENERIC = re.compile(r"^(stealth|private|anonymous|hidden|confidential|unnamed)", re.I)

def money(s):
    if s is None: return None
    s = str(s).replace("$", "").replace(",", "").strip().lower()
    if s.startswith("gmv"): return None
    mult = 1
    if s.endswith("k"): mult, s = 1_000, s[:-1]
    elif s.endswith("m"): mult, s = 1_000_000, s[:-1]
    try: return round(float(s) * mult, 2)
    except ValueError: return None

# ---- explicit model / halal / skip annotations (agent judgement) ----
SKIP = {  # offline/local services, no description, or not an online business
    "nordgard", "the-blizzard-wizard-snow-removal-company", "mayfair-home-cleaning-aurora-newmarket-king-bradford-york-region-on",
    "leskohomes", "ave-rides-llc", "bakering-app-sl", "bhs-inc", "go-far-global-ltd", "fast-corp-ltd",
    "red-leg-dev-llc", "volods-ltd", "swiftsole-development-llc-zafar-habib-mbr", "fonles-studios-corp", "nytfire-apps",
}
HALAL0 = {
    "project-a": "fortune-telling/astrology", "ibergour": "pork (jamon iberico)",
    "startup-08db11993c57": "loot-box style paid pack openings (gambling-like)",
    "propgpt-ai-props-analysis": "sports betting", "moneymaker1": "sports betting advice",
    "numbers-game-limited": "football predictions (betting)", "hidden-business-5": "sports betting tools",
    "mrpredictions": "betting tips", "lounasmodels": "adult content agency",
    "startup-dc2b43e2c549": "trading strategies/signals", "setup-ai-chart-analysis": "trading signals",
    "gpt-scrambler": "AI-detector evasion (deceptive)", "assignmentgpt-ai": "homework ghost-writing (deceptive)",
    "whisai": "real-time interview cheating (deceptive)", "job-bridge": "real-time interview cheating (deceptive)",
    "belord-llc": "astroturf recommendations on Reddit/X (deceptive marketing)",
    "reddit-agency": "Reddit seeding to get ChatGPT recommendations (likely astroturfing)",
    "eloking": "game rank boosting (ToS-violating account sharing)",
    "polifly": "prediction markets",
}
MODEL = {  # slug -> model_id overrides
    "hypeproxies": "api_business", "stella-proxies": "api_business", "b2c-b2b-proxy-company": "api_business",
    "1lookup": "api_business", "didit": "api_business", "llm-gateway": "api_business", "apiframe": "api_business",
    "image-charts": "api_business", "web3forms": "api_business", "talent-tech-global-limited": "api_business",
    "autocontent-api": "api_business", "conductor": "api_business", "soldcomps": "api_business",
    "dataexpert-techcreator": "membership", "codedex": "membership", "codefast": "digital_product",
    "shipfast": "digital_product", "kitze": "digital_product", "5-day-sprint": "membership", "lior-chamla": "membership",
    "capgo": "micro_saas", "guidanz-inc": "b2b_automation", "agiletestware-llc": "b2b_automation",
    "lunarbuild": "productized_service", "parallel-drive": "productized_service", "authoritystack-ai": "micro_saas",
    "screenshot-to-code-whimsyworks-inc": "micro_saas", "convertlabs": "vertical_saas", "fintech-dev-software": "micro_saas",
    "rtmp-in": "micro_saas", "led-light-controller-led-lamp": "mobile_app", "photo-sharing": "mobile_app",
    "creativeclaw": "ai_workflow", "czat-ai": "ai_workflow", "qr-code-ai": "micro_saas", "yadaphone": "micro_saas",
    "lensai-reverse-image-search": "chrome_extension", "snap2pass": "ai_workflow", "bamboovpn": "mobile_app",
    "sandimax": "digital_product", "ai-toolbox": "chrome_extension", "expressnumber": "micro_saas",
    "stealth-venture-31": "micro_saas", "coldcallerpro": "paid_database", "stud-finder-wall-detector-tool": "mobile_app",
    "dashla": "mobile_app", "tolltracker": "mobile_app", "bluevpn": "mobile_app", "widgets": "micro_saas",
    "topdividendtools": "niche_directory", "housingpanda": "marketplace", "rendler-studio-inc": "productized_service",
    "refined-listings": "vertical_saas", "leverage": "vertical_saas", "property-vendors": "niche_directory",
    "book-the-move": "vertical_saas", "chatwith": "ai_agent", "bali-villa-hub": "marketplace",
    "renderahouse": "ai_workflow", "ai-kitchendesign": "mobile_app", "textwork": "vertical_saas",
    "realtor-studio": "productized_service", "aicasadesign-com": "ai_workflow", "lyvia": "ai_workflow",
    "realty-ops": "vertical_saas", "easy-moving-permits": "productized_service", "rooftops-ai": "vertical_saas",
    "agents-metrics-l-l-c": "paid_database", "instantinterior-ai": "ai_workflow", "landscapioai": "ai_workflow",
    "promatic": "vertical_saas", "xona-ai": "ai_workflow", "dealrun": "vertical_saas", "roombase": "productized_service",
    "gumroad": "marketplace", "easytools-sp-z-o-o": "marketplace", "brand-on-demand-inc": "marketplace",
    "stack-influence": "marketplace", "arntreal": "ecommerce", "startup-c1c2309f6b2e": "ecommerce",
    "shugert-marketing": "productized_service", "mycater": "marketplace", "ricardo": "ecommerce",
    "cartboss": "shopify_app", "doors-delivered": "ecommerce", "sneakmart": "ecommerce", "ibergour": "ecommerce",
    "eloking": "marketplace", "zachis-stealth-comp": "ecommerce", "dotmarket-eu": "marketplace",
    "atelier-nuage": "ecommerce", "rankr": "micro_saas", "startup-08db11993c57": "ecommerce", "uv-blocker": "ecommerce",
    "maynuu": "vertical_saas", "low-content-ai": "amazon_kdp", "hidden-venture-12345": "productized_service",
    "calendesk": "vertical_saas", "legalone": "productized_service", "techaccountingpro": "productized_service",
    "playsafe": "asset_licensing", "v62form": "productized_service", "voxnow": "ai_workflow",
    "send-letters-online-uk": "productized_service", "dictation-daddy": "ai_workflow", "get-brazil-visa": "productized_service",
    "legal-tech": "vertical_saas", "patentfig": "ai_workflow", "car-docs-ro": "business_templates",
    "xelio-technologies-inc": "micro_saas", "ik-generator": "pro_calculator", "thrive-financial": "vertical_saas",
    "dmca-claim": "shopify_app", "classyaction": "mobile_app", "foodsas": "vertical_saas", "adawcag": "productized_service",
    "threadrecap": "ai_workflow", "toptradus": "productized_service",
    "online-edtech": "membership", "corsidia": "lead_gen", "kibu": "vertical_saas", "ramen-club": "membership",
    "ae-intelligence": "ai_workflow", "private-enterprise-9": "membership", "mindset-app": "mobile_app",
    "magicslides-app": "ai_workflow", "shadow-co": "micro_saas", "sherpa": "membership", "ai-money-group": "membership",
    "tree-nerd-academy": "digital_product", "aprende-hebreo": "membership", "dataford-inc": "membership",
    "verbi": "mobile_app", "kortex-notebooklm": "chrome_extension", "sneaker-labs": "digital_product",
    "freetcf": "membership", "fastwrite-io": "ai_workflow", "startup-a66a92db7a72": "digital_product",
    "speak-silq": "mobile_app", "cure-my-swing": "digital_product", "cindy-molchany": "productized_service",
    "tactical-football-analysis": "paid_newsletter", "fran-aisalondres-com": "paid_newsletter",
    "mediaboost": "productized_service", "music-review-world": "productized_service", "supascribe": "micro_saas",
    "harbour-city-scoop": "paid_newsletter", "ideasplusbusiness": "affiliate_site", "heynews": "ai_workflow",
    "startup-dc2b43e2c549": "digital_product", "the-autopilot-newsletter": "paid_newsletter",
    "stuttgart-market-letter": "paid_newsletter", "baptiste-corno": "paid_newsletter", "hidden-business-70": "niche_directory",
    "saasxtra": "affiliate_site", "usagebar": "micro_saas", "catholic-daily": "mobile_app", "war-watch": "data_monitoring",
    "mrpredictions": "membership", "euroalternative": "niche_directory", "map24-com": "affiliate_site",
    "statspanda-com": "programmatic_seo", "ai-startup-newsletter": "paid_newsletter", "gpt-scrambler": "ai_workflow",
    "pressdrop-io": "productized_service", "ki-weekly": "paid_newsletter", "news-gg": "ai_agent", "hokai": "niche_directory",
    "pidgeon": "mobile_app", "coffee-revelation": "paid_newsletter",
    "medpilot": "ai_agent", "evergreen-support-llc": "productized_service", "michael-veail": "lead_gen",
    "helios": "productized_service", "chatdash-llc": "ai_agent", "walead-ai": "micro_saas", "uhoh-com": "productized_service",
    "clawdi": "ai_agent", "enquiry-genie": "vertical_saas", "hirevire": "micro_saas", "pmsuite": "micro_saas",
    "chat-data-llc": "ai_agent", "adelante-ltd": "ai_agent", "dm-champ": "ai_agent", "setter-ai-llc": "ai_agent",
    "confidential-startup-72": "ai_agent", "fidelatoo": "micro_saas", "printerxr": "affiliate_site",
    "pdb-online-diensten": "niche_directory", "anonymous-startup-28": "productized_service", "wp-critique": "productized_service",
    "documind-ltd": "ai_workflow", "eztrackr-inc": "micro_saas", "belord-llc": "ai_agent", "openassistantgpt": "ai_agent",
    "feedguardians": "ai_agent", "arcton": "ai_agent", "chatium": "micro_saas",
    "cometly": "micro_saas", "gigradar": "ai_agent", "indexsy-consulting-ltd": "productized_service",
    "defined-chase": "productized_service", "shopquantum": "productized_service", "simple-analytics": "micro_saas",
    "friendfilter-groupfilter": "chrome_extension", "clipster": "marketplace", "presswhizz": "marketplace",
    "propgpt-ai-props-analysis": "mobile_app", "karma": "micro_saas", "localrank-so": "micro_saas",
    "analytics-mates": "micro_saas", "reddit-agency": "productized_service", "moneymaker1": "membership",
    "cash-cow-inc-1": "digital_product", "data-bloo": "micro_saas", "wpfunnels-llc": "wordpress_plugin",
    "backlinker-ai": "ai_workflow", "zontracker": "micro_saas", "numbers-game-limited": "membership",
    "seo-stack": "micro_saas", "hidden-business-5": "micro_saas", "solvent-global": "membership",
    "applyall": "productized_service", "jobhuntify-com": "pro_calculator", "stealth-company-global-job-board": "niche_directory",
    "fiveml-ltd": "micro_saas", "jobboardsearch": "niche_directory", "confidential-startup-71": "niche_directory",
    "directroles": "paid_database", "psg-cracked": "digital_product", "whisai": "ai_workflow", "groove-hiring": "vertical_saas",
    "jobsolv-signature-service": "productized_service", "christian-tech-jobs": "niche_directory", "job-bridge": "ai_workflow",
    "letmeapply": "chrome_extension", "jugglehire": "micro_saas", "lounasmodels": "productized_service", "ucv": "ai_workflow",
    "rareroles": "paid_database", "luke-consulting-development": "membership", "remocate": "niche_directory",
    "road-to-offer": "micro_saas", "briahsoft-technologies-llc": "paid_database", "sprintjob": "ai_workflow",
    "poach-vc": "paid_database", "odexy": "micro_saas", "jobsolv": "ai_workflow",
    "myplots": "marketplace", "mobileapp": "mobile_app", "stealth-venture-15": "mobile_app",
    "iptv-player-vpn-app-bundle": "mobile_app", "avenue-ticketing-inc": "marketplace", "depuff-ai": "mobile_app",
    "vignette-id": "mobile_app", "nutria-9e3eaa": "mobile_app", "zony": "mobile_app", "unnamed-company-30": "ai_workflow",
    "stencil-ai": "mobile_app", "stealth-02": "mobile_app", "stealth-03": "mobile_app",
    "pastel": "ai_agent", "aisdr-inc": "ai_agent", "think-again": "digital_product", "salesrobot-inc": "micro_saas",
    "superfruits": "micro_saas", "coldsire": "b2b_automation", "angel-match": "paid_database",
    "upscale-system-llc": "micro_saas", "prosp": "micro_saas", "prymatica": "productized_service",
    "themailsupply": "b2b_automation", "converti": "micro_saas", "callcloud": "micro_saas", "superjoin": "b2b_automation",
    "leadx": "paid_database", "magnetic-funnels": "productized_service", "fluxsales": "vertical_saas",
    "lancer-app": "ai_agent", "ai-dm-setter": "ai_agent",
    "comp-ai": "vertical_saas", "amazing-marvin-amazing-gmbh": "micro_saas", "liinks": "micro_saas",
    "plutio-super-work-ai": "micro_saas", "podawaa": "micro_saas", "cow": "micro_saas", "ai-suitup": "ai_workflow",
    "post-bridge": "micro_saas",
    # recommendation-derived
    "sendable": "micro_saas", "coaching-marketing-kit": "business_templates", "second-dot-llc": "api_business",
    "myfrank": "vertical_saas", "white-glove-content": "productized_service", "car-dealer-tracker": "vertical_saas",
    "hidden-business-90": "mobile_app", "airix": "micro_saas", "pdf-vault": "digital_product", "screen-charm": "micro_saas",
    "submitsaas": "productized_service", "gehirn-md": "micro_saas", "refgrow": "micro_saas", "akal-ai-inc": "ai_agent",
    "startup-01b0eb69e64a": "micro_saas", "rewarx-ai-product-photography-generator": "ai_workflow",
    "karmable-inc": "productized_service", "ai-photo-editor-app": "mobile_app", "nettify": "micro_saas",
    "setup-ai-chart-analysis": "mobile_app", "startup-b9a1c98bef27": "mobile_app", "jiro-build": "digital_product",
    "lyro": "ai_workflow", "turbostarter": "digital_product", "colorize-cc": "ai_workflow", "aiwritebook": "ai_workflow",
    "startup-0e18ebf4e600": "ai_workflow", "vidai-llc": "ai_workflow", "fast-scaling-saas": "micro_saas",
    "tinyscale-ai": "ai_workflow", "anonymous-startup-43": "mobile_app",
}
DEMO_B2B = {"vertical_saas", "api_business", "b2b_automation", "paid_database", "productized_service", "lead_gen",
            "shopify_app", "wordpress_plugin", "ai_agent"}

def existing_keys():
    slugs, names = set(), set()
    for f in ("staging/trustmrr_home.jsonl", "staging/trustmrr_api.jsonl"):
        p = os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        for line in open(p):
            r = json.loads(line)
            for k in ("source_url", "url"):
                m = re.search(r"trustmrr\.com/startup/([^/.?]+)", r.get(k) or "")
                if m: slugs.add(m.group(1))
            n = (r.get("name") or "").strip()
            if n and not GENERIC.match(n): names.add(n.lower())
    return slugs, names

def base(name, slug, desc, model, halal_reason):
    halal_ok = 0 if halal_reason else 1
    return {"name": name, "url": f"https://trustmrr.com/startup/{slug}", "model_id": model,
            "customer_demographic": "B2B" if model in DEMO_B2B else None,
            "problem_solved": desc or None, "revenue_evidence": "verified", "halal_ok": halal_ok,
            "source_date": TODAY, "collected_by": AGENT, "confidence": "high"}

def main():
    ex_slugs, ex_names = existing_keys()
    cards = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "raw/trustmrr_cat_*_2026-12-15.json"))):
        d = json.load(open(f))
        for name, slug, desc, rev30, mrr, total, fs in d["cards"]:
            c = cards.setdefault(slug, {"name": name, "slug": slug, "desc": desc, "rev30": rev30, "mrr": mrr,
                                        "total": total, "for_sale": fs, "cats": [], "src": d["url"]})
            c["cats"].append(d["category"])
            if len(desc or "") > len(c["desc"] or ""): c["desc"] = desc
    details = {os.path.basename(f)[:-5]: json.load(open(f))
               for f in glob.glob(os.path.join(ROOT, "raw/trustmrr_startups/*.json"))}
    out, seen = [], set()

    # 1) detail-page records (richest)
    for slug, d in details.items():
        rev = d["revenue"]
        r30 = rev.get("30d_snapshot", rev.get("30d"))
        model = MODEL.get(slug, "micro_saas")
        desc = d.get("value_prop") or d.get("description") or (cards.get(slug) or {}).get("desc")
        r = base(d["name"], slug, desc, model, HALAL0.get(slug))
        r["url"] = d.get("website") or r["url"]
        months = d.get("monthly", {})
        trend = ", ".join(f"{k}:${v:,.0f}" for k, v in list(months.items())[-6:])
        margin = d.get("profit_margin_30d_pct")
        r.update(monthly_revenue_usd=r30, mrr_usd=d.get("mrr"), revenue_period="last 30 days verified (TrustMRR .md, synced Dec 2026)",
                 monthly_profit_usd=round(r30 * margin / 100, 2) if (margin is not None and r30) else None,
                 profit_evidence="founder_reported" if margin is not None else None,
                 product_pricing=d.get("pricing"), acquisition_channels=d.get("channels"),
                 tech_requirements=d.get("tech"), customer_demographic=d.get("audience") or d.get("persona") or r["customer_demographic"],
                 asking_price_usd=d.get("asking_price"), status="for_sale" if d.get("for_sale") else "active",
                 source_url=d["url"], niche=", ".join((cards.get(slug) or {}).get("cats", [])) or None)
        notes = [f"12m verified ${rev.get('12m'):,.0f}; all-time ${rev.get('all_time'):,.0f}",
                 f"30d growth {rev.get('growth_30d_pct')}%", f"recent months {trend}"]
        if margin is not None: notes.append(f"profit margin {margin}% (owner-entered; monthly_profit derived = 30d rev x margin)")
        for k in ("team_size", "funding", "users", "active_subscriptions", "domain_rating", "multiple", "offers", "additional", "seller_message", "note", "note2"):
            if d.get(k) not in (None, ""): notes.append(f"{k}={d[k]}")
        r["notes"] = "; ".join(notes)
        if slug == "anonymous-startup-28":
            r.update(owner_hours_week=3, maintenance_workload="~12 h/month founder-stated; client WP updates/security",
                     automation_potential="medium")
        if slug == "ai-toolbox":
            r.update(owner_hours_week=5, est_opex_usd_month=100, maintenance_workload="~5 h/week founder-stated; opex <$100/mo founder-stated",
                     platform_dependency="high (Chrome Web Store; ChatGPT/Claude/Gemini UIs can break extension)")
        if slug == "coldsire":
            r.update(status="for_sale", failure_reason="Revenue declining since Jan 2026 (verified $29.8k->$9.6k/mo) with no sales effort; deliverability-infrastructure commoditised",
                     platform_dependency="high (Google Workspace / Microsoft 365 resale; cold-email tooling)")
        if slug == "stealth-venture-31":
            r.update(failure_reason="Verified revenue fell from $24.5k (Aug 2026) to $4.3k (Nov 2026) though listing claims 'profitable, 30% YoY'; founded Feb 2026 per profile, so TTM/YoY claims conflict; 25% margin (paid Google Ads)",
                     confidence="high")
        if slug == "web3forms":
            r["notes"] += "; CAUTION: Paddle key expired 2026-11-17 so TrustMRR table shows $0 after that date - sync artifact, not a collapse; 30d snapshot $47,541 used"
        if slug == "tree-nerd-academy":
            r.update(retention_churn="n/a (one-time purchase, lifetime access)", competitor_density="low",
                     maintenance_workload="low est. (static course content; exam syllabus changes rarely)")
        out.append(r); seen.add(slug)

    # 2) category cards
    for slug, c in cards.items():
        if slug in seen or slug in SKIP or slug in ex_slugs: continue
        if not GENERIC.match(c["name"]) and c["name"].lower() in ex_names: continue
        if GENERIC.match(c["name"]) and not c["desc"]: continue
        model = MODEL.get(slug, "micro_saas")
        name = c["name"] if not GENERIC.match(c["name"]) else f"{c['name']} ({slug})"
        r = base(name, slug, c["desc"], model, HALAL0.get(slug))
        rev30, mrr = money(c["rev30"]), money(c["mrr"])
        r.update(niche=", ".join(c["cats"]), monthly_revenue_usd=rev30, mrr_usd=mrr,
                 revenue_period="last 30 days verified (TrustMRR category card, Dec 2026)",
                 status="for_sale" if c["for_sale"] else "active", source_url=c["src"])
        notes = [f"all-time {c['total']}", f"categories: {', '.join(c['cats'])}"]
        if c["for_sale"]: notes.append("listed FOR SALE (price not on card)")
        if rev30 == 0 and mrr == 0: notes.append("zero revenue in last 30 days -> likely dormant, stalled or payment-sync gap (survivorship control; not marked failed because cause unknown)")
        if HALAL0.get(slug): notes.append(f"halal exclusion: {HALAL0[slug]}")
        r["notes"] = "; ".join(notes)
        out.append(r); seen.add(slug)

    # 3) recommendation objects embedded in detail pages (verified 30d revenue + growth)
    for slug_d, d in details.items():
        for name, slug, cat, rev, growth, price, desc in d.get("recommendations", []):
            if slug in seen or slug in ex_slugs or slug in SKIP: continue
            if not GENERIC.match(name) and name.lower() in ex_names: continue
            if GENERIC.match(name) and not desc: continue
            model = MODEL.get(slug, "micro_saas")
            nm = name if not GENERIC.match(name) else f"{name} ({slug})"
            r = base(nm, slug, desc, model, HALAL0.get(slug))
            g = float(growth.replace("%", "").replace("+", ""))
            r.update(niche=cat, monthly_revenue_usd=money(rev), revenue_period="last 30 days verified (TrustMRR recommendation block)",
                     asking_price_usd=money(price), status="for_sale" if price else "active", source_url=d["url"],
                     notes=f"30d revenue growth {growth}; seen in recommendation block of {slug_d}.md" +
                           ("; DECLINING >20% in 30d (survivorship control)" if g <= -20 else "") +
                           (f"; halal exclusion: {HALAL0[slug]}" if HALAL0.get(slug) else ""))
            out.append(r); seen.add(slug)

    with open(os.path.join(ROOT, "staging/agent_trustmrr.jsonl"), "w") as f:
        for r in out:
            f.write(json.dumps({k: v for k, v in r.items() if v is not None}, ensure_ascii=False) + "\n")
        f.write(json.dumps({"kind": "source", "name": "TrustMRR category pages", "url": "https://trustmrr.com/category",
                            "access_method": "firecrawl", "status": "partial",
                            "notes": "31 categories; each /category/{slug} page shows only ~30 top startups by all-time revenue (no pagination used per protocol), so small businesses are under-represented. 13 category pages + index + 9 startup .md pages scraped 2026-12-15 (23 Firecrawl scrapes)."}) + "\n")
    print(len(out), "business records")

if __name__ == "__main__":
    main()
