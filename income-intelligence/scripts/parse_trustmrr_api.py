"""Parse TrustMRR public AI endpoints (/api/ai, /api/ai/discovery) saved by Firecrawl.

Usage: python3 -I scripts/parse_trustmrr_api.py raw/<file>.json [...] staging/<out>.jsonl
These endpoints are the access route TrustMRR's llms.txt asks AI tools to use.
Revenue is payment-provider verified. profitMarginLast30Days is owner-entered on
TrustMRR's side (not provider-derived) -> tagged founder_reported.
"""
import json, re, sys, html, datetime

*srcs, out = sys.argv[1:]
today = datetime.date.today().isoformat()
recs = {}
for src in srcs:
    raw = json.load(open(src))["rawHtml"]
    if raw.lstrip().startswith("<"):
        raw = re.sub(r"^.*?<pre[^>]*>|</pre>.*$", "", raw, flags=re.S)
    data = json.loads(html.unescape(raw))
    for group, items in data.items():
        if not isinstance(items, list): continue
        for s in items:
            if s.get("stealthMode") or not s.get("description"):
                continue  # anonymous stealth entries carry no usable business info
            rev = s.get("revenue") or {}
            last30, mrr = rev.get("last30Days"), rev.get("mrr")
            margin = s.get("profitMarginLast30Days")
            profit = round(last30 * margin / 100, 2) if (last30 and margin is not None) else None
            r = dict(
                name=s["name"], url=s.get("website") or s.get("url"),
                niche=s.get("category"), problem_solved=s.get("description"),
                customer_demographic=s.get("targetAudience"),
                monthly_revenue_usd=last30, mrr_usd=mrr,
                revenue_period="last 30 days (TrustMRR API)", revenue_evidence="verified",
                monthly_profit_usd=profit,
                profit_evidence="founder_reported" if profit is not None else None,
                asking_price_usd=s.get("askingPrice"),
                status="for_sale" if s.get("onSale") else "active",
                platform_dependency=("app store" if s.get("isMobileApp") else None),
                source_url=s.get("markdownUrl") or s.get("url"), source_date=today,
                collected_by="parse_trustmrr_api", confidence="high",
                notes=(f"group={group}; provider={s.get('paymentProvider')}; country={s.get('country')}; "
                       f"founded={(s.get('foundedDate') or '')[:10]}; total_rev={rev.get('total')}; "
                       f"growth30d={s.get('growth30d')}; customers={s.get('customers')}; "
                       f"subs={s.get('activeSubscriptions')}; multiple={s.get('multiple')}; "
                       f"margin%={margin}; rank={s.get('rank')}"),
            )
            recs[r["name"]] = r
with open(out, "w") as f:
    for r in recs.values():
        f.write(json.dumps(r) + "\n")
print(f"{len(recs)} records -> {out}")
