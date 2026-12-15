# Opportunity scoring rubric (Phase 6)

An **opportunity** = a specific offer to a specific customer through a specific channel that a new, solo, remote
(Puerto Rico) owner could start with $500–$1,000 and run at < 2 h/week once stable. Score what a *new entrant* can
plausibly achieve, not what the best incumbent achieved. Survivorship base rates in `staging/BENCHMARKS.md` apply:
the median indie SaaS sits at ~$145 MRR and only ~6% reach $10k MRR. Big revenue examples alone are not enough.

| Criterion | Pts | Anchors |
|---|---|---|
| Net profit potential (`s_profit`) | 25 | 22–25: several examples with ≥$20k/mo **profit** (not revenue) from tiny teams, ≥70% margins, in this niche or a close analogue. 15–21: examples at $5–20k/mo profit. 8–14: typical outcomes $1–5k/mo. 0–7: typical outcomes < $1k/mo or thin margins (<30%). |
| Automation / minimum owner effort (`s_automation`) | 25 | 21–25: ≤2 h/week credible once stable (self-serve, no calls, low support, no content treadmill). 14–20: 2–5 h/week. 7–13: 5–10 h/week. 0–6: > 10 h/week, sales calls, onboarding, founder brand or continuous content required. |
| Verified willingness to pay (`s_wtp`) | 15 | 13–15: multiple payment-verified (TrustMRR) or broker-verified examples + incumbents charging + compulsion (regulation, deadline). 8–12: several founder-reported examples or clear incumbent pricing. 0–7: speculative. |
| Recurring revenue (`s_recurring`) | 10 | 9–10 subscription with low churn (B2B, compliance). 6–8 subscription with high churn (B2C). 3–5 repeat/seasonal. 0–2 one-off. |
| Startup capital (`s_capital`) | 10 | 9–10: MVP + validation ≤ $1k. 6–8: ≤ $5k. 3–5: ≤ $20k. 0–2: inventory, acquisition, or large data purchase needed. |
| Customer acquisition difficulty (`s_cac`) | 5 | 5: free intent-driven channel (marketplace search, uncontested SEO, regulatory search intent). 3: SEO competitive or partnerships. 0–2: paid ads/outbound only. |
| Time to first revenue (`s_time_to_rev`) | 5 | 5: < 30 days. 3–4: 1–3 months. 1–2: 3–6 months. 0: > 6 months. |
| Defensibility / longevity (`s_defensibility`) | 5 | 5: data moat, regulatory moat, switching costs. 3: niche too small for big players. 0–2: easily cloned, AI-commoditising, platform can absorb it. |

**Penalties** (`penalty`, subtracted; list each in `penalty_reasons`):
- Evidence: only founder-reported or snippet evidence −2 to −6; no direct examples −6 to −10.
- Regulatory exposure (HIPAA, legal-advice rules, licensing, government-data terms) −2 to −10.
- Ethical grey areas −3 to −10 (anything clearly non-halal or deceptive is **excluded**, not penalised).
- Founder dependence (personal brand, on-camera, custom service) −3 to −10.
- Platform dependence (single store, Google, YouTube, Amazon, an LLM vendor's roadmap) −2 to −8.
- Declining or AI-commoditising market −3 to −8.

`total_score = sum(subscores) − penalty` (computed by `build_db.py`). Confidence: high / medium / low by evidence depth.
Revenue figures never hide poor profitability: if margin evidence is missing, `s_profit` is capped at 14.
