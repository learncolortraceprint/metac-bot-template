"""Parse a Firecrawl scrape of a TrustMRR page into staging JSONL records.

Usage: python3 -I scripts/parse_trustmrr.py raw/<file>.json staging/<out>.jsonl
Extracts (a) the 'Top 100' MRR table and (b) marketplace listing cards (revenue, price).
TrustMRR figures are pulled from payment providers (Stripe / LemonSqueezy / Polar ...)
via API keys, so we tag them evidence 'verified' - but MRR != profit (profit unknown).
"""
import json, re, sys, datetime

src, out = sys.argv[1], sys.argv[2]
md = json.load(open(src))["markdown"]
today = datetime.date.today().isoformat()

def money(s):
    s = s.replace("$", "").replace(",", "").strip().lower()
    mult = 1
    if s.endswith("k"): mult, s = 1_000, s[:-1]
    elif s.endswith("m"): mult, s = 1_000_000, s[:-1]
    try: return float(s) * mult
    except ValueError: return None

recs = {}
# (a) Top-100 table rows
for line in md.splitlines():
    if not line.startswith("|") or "<br>" not in line: continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) < 5: continue
    parts = cells[1].split("<br>")
    name = parts[1].strip() if len(parts) > 1 else None
    desc = parts[-1].strip() if len(parts) > 2 else ""
    mrr = money(cells[3])
    if not name or mrr is None: continue
    recs[name] = dict(name=name, url=None, problem_solved=desc,
        mrr_usd=mrr, monthly_revenue_usd=mrr, revenue_period="MRR (TrustMRR live)",
        revenue_evidence="verified", status="for_sale" if "FOR SALE" in cells[1] else "active",
        notes=f"TrustMRR Top-100 rank {cells[0]}; MoM growth {cells[4]}",
        source_url="https://trustmrr.com/", source_date=today)

# (b) listing cards: **Name** \ Category \ Revenue \ $x \ Price \ $y ... ](url)
card = re.compile(r"\*\*(.+?)\*\*\s*\\\s*\\\s*(.+?)\\\s*\\\s*Revenue\\\s*\\\s*(\$[\d.,]+[km]?)\\\s*\\\s*Price\\\s*\\\s*(\$[\d.,]+[km]?)\\.*?\]\((https://trustmrr\.com/startup/[^)]+)\)", re.S)
for m in []:  # disabled: /api/ai covers these cards with clean JSON (regex mis-joined cards)
    name, cat, rev, price, url = (g.strip() for g in m.groups())
    if name.startswith("Private") or name.startswith("Anonymous"):
        name = f"{name} ({url.rsplit('/',1)[-1]})"
    r = recs.setdefault(name, dict(name=name))
    r.update(url=url, niche=cat, monthly_revenue_usd=r.get("monthly_revenue_usd") or money(rev),
             revenue_period=r.get("revenue_period") or "last-30-day revenue (TrustMRR card)",
             revenue_evidence="verified", asking_price_usd=money(price), status="for_sale",
             source_url=url, source_date=today)

with open(out, "w") as f:
    for r in recs.values():
        r.setdefault("collected_by", "parse_trustmrr")
        r.setdefault("confidence", "high")
        f.write(json.dumps(r) + "\n")
print(f"{len(recs)} records -> {out}")
