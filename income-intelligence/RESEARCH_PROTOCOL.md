# Research protocol (read before collecting anything)

Project root: `/home/user/metac-bot-template/income-intelligence/`
Database: `deliverables/RESEARCH_DATABASE.sqlite`, rebuilt from scratch by `python3 -I scripts/build_db.py`
from `seeds/*.jsonl` and `staging/*.jsonl`. **Never edit the DB directly**: write JSONL to `staging/`.

## Owner constraints (filter everything through these)
- Max sustainable net profit, < 2 h/week owner time once stable, high automation.
- Validation budget $500–$1,000; low startup capital; fastest realistic path to revenue; recurring preferred.
- Operated remotely from Puerto Rico (US territory: USD, Stripe available, US LLC possible), sells globally.
- Ethical and halal: **exclude** gambling/betting/prediction markets, interest-based lending/BNPL/credit arbitrage,
  alcohol, pork, adult content, crypto speculation/trading signals, fake reviews, deceptive marketing, prohibited products.
  Record such examples with `"halal_ok": 0` if you encounter them; don't research them further.

## Access rules
- This session's proxy blocks direct HTTP to almost every site. Use **WebSearch** (free) for discovery and
  **Firecrawl `firecrawl_scrape`** (≈1 prepaid credit per page) for reading pages.
- Firecrawl budget: **max 25 scrapes per research agent**. Prefer one high-yield page (a list, a leaderboard,
  a category page) over many single pages. Never use firecrawl_agent, firecrawl_search lane "ultra",
  people/company enrichment, Alexandria paid capabilities, Manifold, or any other tool that spends credits.
- Respect site terms: no login, no CAPTCHA bypass, no paywall bypass, no mass pagination.
  TrustMRR: use only `https://trustmrr.com/startup/{slug}.md`, `/category/{slug}` pages and its public API, as its llms.txt asks.
- If a source is inaccessible, record it as a `source` record with status `inaccessible`. Never fabricate.

## Evidence rules
- **Never invent a number.** Unknown = omit the field (null).
- `revenue_evidence` / `profit_evidence` ∈ `verified` (payment-provider verified, e.g. TrustMRR; broker-audited P&L),
  `broker_listed` (marketplace listing figure), `founder_reported` (founder's own public claim),
  `third_party_est` (Sensor Tower, journalists, analytics tools).
- `confidence` ∈ high / medium / low. A founder tweet with no proof = low. Old (pre-2024) figures = at most medium, and note the year.
- `source_url` must be the page where the figure appears; `source_date` = date the source states (YYYY-MM or YYYY-MM-DD), else today.
- Your own estimates (opex, owner hours, automation potential) are allowed **only** in those estimate fields and must be
  labelled in `notes` as "est." — they never go in revenue/profit fields.
- Include failures (shut down, sold at a loss, revenue collapsed) with `status` = failed/shut_down and `failure_reason`.

## Output format — one JSON object per line, file `staging/<your_agent_name>.jsonl`
Business example (kind omitted = business):
```json
{"name":"...","url":"https://...","model_id":"micro_saas","niche":"...","customer_demographic":"...",
 "problem_solved":"...","product_pricing":"$29/mo","monthly_revenue_usd":12000,"mrr_usd":12000,
 "monthly_profit_usd":null,"revenue_period":"MRR claimed Oct 2026","revenue_evidence":"founder_reported",
 "profit_evidence":null,"est_opex_usd_month":null,"acquisition_channels":"SEO; cold email",
 "cac_usd":null,"retention_churn":"~4%/mo churn (founder)","startup_capital_usd":null,
 "tech_requirements":"...","maintenance_workload":"...","owner_hours_week":null,
 "automation_potential":"high","competitor_density":"medium","customer_complaints":"...",
 "market_demand":"...","regulatory_risk":"...","platform_dependency":"...","geo_restrictions":"...",
 "asking_price_usd":null,"status":"active","failure_reason":null,
 "source_url":"https://...","source_date":"2026-10","collected_by":"<agent>","confidence":"medium","notes":"..."}
```
Niche: `{"kind":"niche","name":"...","model_id":"...","customer_segment":"...","problem":"...","demand_signals":"...","competitor_density":"...","market_trend":"growing|stable|declining|unknown","regulatory_risk":"...","halal_ok":1,"sources":"url; url","notes":"..."}`
Source access: `{"kind":"source","name":"...","url":"...","access_method":"firecrawl|websearch","status":"accessible|partial|inaccessible","notes":"..."}`

Valid `model_id`s: see `seeds/models.jsonl` (micro_saas, vertical_saas, shopify_app, wordpress_plugin, chrome_extension,
mobile_app, api_business, ai_agent, ai_workflow, b2b_automation, paid_database, niche_directory, data_monitoring,
digital_product, business_templates, pro_calculator, membership, paid_newsletter, affiliate_site, programmatic_seo,
lead_gen, faceless_youtube, asset_licensing, stock_media, print_on_demand, amazon_kdp, ecommerce, b2b_supply,
marketplace, acquisition, emerging, productized_service).

Append to your file as you go (resumable). Validate it parses: `python3 -I -c "import json;[json.loads(l) for l in open('staging/X.jsonl')]"`.
