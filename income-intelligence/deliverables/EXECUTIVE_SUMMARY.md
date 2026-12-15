# Executive summary: Autonomous Income Intelligence Engine

*Research completed 2026-12-15. Evidence-first, halal-screened. Nothing has been built, bought, launched or advertised.*

## Bottom line

1. **No opportunity is a high-confidence route to $10k–$100k a month at under 2 h/week.**
   - Every one of the 33 top candidates was weakened or eliminated by independent skeptic review: 16 eliminated, 17 weakened.
   - The best final scores are 55–60 out of 100.
   - Base rates: the median indie SaaS earns about **$145 a month** in recurring revenue, and only **6.1% reach $10k**.
2. **What survives scrutiny** is small, boring, self-serve software and education products sold where buyers already search:
   - inside platform marketplaces (Atlassian, Shopify, Google Workspace)
   - through high-intent searches for compulsory exams and certificates
3. **The three strongest opportunities**, each with a test for under $500 (details in `FINAL_RECOMMENDATION.md` and `VALIDATION_PLAN.md`):

| # | Opportunity | Score | Base case, month 36 | Owner h/wk (stable) | Key evidence |
|---|---|---|---|---|---|
| 1 | **Exam-prep course for a compulsory certification**: one-time web course, subject expert on revenue share | 59 | ~$3.6k/mo net | ~2 | Tree Nerd Academy $40k/30d, $307k/12mo (payment-verified, outlier) |
| 2 | **Atlassian Marketplace (Forge) app** filling a Jira/Confluence gap | 58 | ~$5.1k/mo net | ~2 | 0% revenue share to $1M; Agile Docs $4.1k MRR solo (founder-reported, 2020) |
| 3 | **Shopify app for an under-served operational niche** | 56 | ~$4.5k/mo net | ~3 | Mergify $12.1k/mo profit (broker P&L); Rubix ~$5k/30d (verified) |
| alt | Backup SaaS for a growing no-code platform | 54 | ~$3.7k/mo net | ~2 | Cloud Backup for Podio $2.3k MRR, $366k lifetime (verified) |

   - *Note:* the top-scored item (60) is immigration language-test prep (TCF/CELPIP). Its finances fail: in the base case it makes ~$450/mo by month 36 and only pays back in month 22, because the assumed monthly churn is 40%. That is why pick #1 is a *specific* exam without an established leader (59).
   - The base-case build cost for exam prep is about $2,000, which is above the validation budget. The $450 test only checks demand; building would be a separate decision.
4. **Recommended next step:** approve the validation plan, **$950 cash ceiling and about 10 weeks**, with kill/continue thresholds fixed in advance. Don't build or buy anything beyond those tests yet.

## What it takes to hit the profit targets

Active paying customers needed (base-case unit economics, steady state, with churned customers replaced at the base acquisition cost). From `FINANCIAL_MODELS.xlsx`:

| Monthly net profit | Exam prep (sales/month at $149) | Atlassian app (installs at $45/mo) | Shopify app (subs at $12/mo) | Backup SaaS (subs at $25/mo) |
|---|---|---|---|---|
| $1,000 | 12 | 26 | 107 | 54 |
| $5,000 | 56 | 121 | 495 | 251 |
| $10,000 | 111 | 241 | 980 | 498 |
| $25,000 | 276 | 599 | 2,435 | 1,239 |
| $50,000 | 550 | 1,197 | 4,860 | 2,474 |

**Read:**
- $1k–5k a month from one product is a realistic base-case goal by year 2–3.
- $10k a month needs either a product that beats the base case (top-decile outcomes) or a **portfolio of 3–5 products**.
- $25k–50k from a single low-touch product sits in the tail, and the data shows only a handful of solo examples there.

## What the evidence says about business models

From 844 halal-eligible, deduplicated businesses. Medians are skewed upward because the sources over-sample winners (`analysis/model_evidence.csv`).

- **Highest margins with low touch:** developer APIs, Chrome extensions, niche directories, platform apps (Shopify, Atlassian, Workspace) and digital products (median owner-entered margins 83–96%).
  - Their weak spots: platform dependency, and support load that often exceeds the stated hours.
- **Faceless YouTube, affiliate sites, KDP:** high listed margins (60–89%), but documented decline in 2024–2026:
  - AI Overviews cut position-1 click-through by 58% (Ahrefs, Feb 2026)
  - YouTube terminated "inauthentic content" channels
  - KDP introduced caps and AI rules
  - Buyers price this in at only about 1.5–2.6x annual profit.
- **E-commerce:** highest revenues but a **22% median margin**, capital tied up in inventory, ad dependency. Poor fit.
- **AI wrappers and agents:** fast to revenue, then commoditised. Many failures are on record (businesses killed by platform-native features, API price changes).
- **Productized services:** proven and profitable, but founder-dependent. They fail the low-involvement test.
- **Acquiring a profitable business:** the fastest real profit, but $150k–700k at 2.5–3.9x profit is far beyond budget, and typical seller financing carries interest.
- **Buyers' multiples** (Flippa, Empire Flippers, FE International) rank durability. Recurring B2B software sells highest (3–4x+ annual profit). Content and services sell lowest (1.2–2.6x).

## Coverage achieved (targets: 30 models / 150 niches / 500 businesses)

| Item | Achieved |
|---|---|
| Business models covered | **31** of 32 in the taxonomy |
| Niches | **161** |
| Business examples | **894 unique** (947 records), 844 halal-eligible |
| Revenue evidence | **421 payment-verified** (TrustMRR), 271 broker-listed, 120 founder-reported, 26 third-party estimates, 56 without revenue figures |
| Profit figures | 306 businesses (owner-entered or broker-listed; *not* independently verified) |
| Failures and shut-downs (survivorship control) | 67 |
| Halal/ethics exclusions | 50, kept in the database for transparency (gambling, prediction markets, trading signals, interest-based, adult, astrology, deceptive tools) |
| Opportunities scored | 77. The 33 top candidates were reviewed by 3 independent skeptics. The other 44 got a provisional penalty equal to the median skeptic penalty (10 points). |
| Benchmarks | Churn, CAC, conversion, fees, sale multiples, Puerto Rico (`staging/BENCHMARKS.md`, every figure graded A/B/C) |

## Method

1. **Capability audit.** Direct web access was blocked by the session network, and a request to allow the research sites was rejected. Data was gathered through web search and Firecrawl page reads (about 141 prepaid credits; no purchases, no accounts).
2. **Data collection.** Six parallel research agents gathered data:
   - TrustMRR verified revenue
   - marketplace listings (Empire Flippers, Flippa, Quiet Light, Microns)
   - platform ecosystems
   - unglamorous B2B niches
   - content and creator models
   - failures and benchmarks

   TrustMRR was accessed through its sanctioned AI endpoints and `.md` pages, as its `llms.txt` asks.
3. **Cleaning.** Deduplication, type validation, and halal screening. Every figure is labelled verified, broker-listed, founder-reported or a third-party estimate, and missing figures are left blank.
4. **Scoring.** 77 opportunities were scored on the owner's 100-point rubric with penalties (`SCORING_RUBRIC.md`). Profit scores are capped when margin evidence is missing.
5. **Skeptic review.** Three skeptics re-checked load-bearing evidence against the live sources (35 page re-reads). They found outliers, stale payment connections, wrong-niche evidence, misdated records and duplicate citations, and penalised or eliminated accordingly.
6. **Financial models.** Formula-driven models for 10 finalists plus 1 alternate (Conservative / Base / Optimistic, 36 months, unit economics, profit targets, 7 stress tests).

## Limitations (read before relying on any number)

- **Access gaps.** Login-gated listing detail, Reddit, G2/Capterra, Google Trends, the Meta Ad Library and Apify were not accessible. The shared web-search allowance ran out late in collection, so some figures rest on search snippets and are marked low confidence.
- **Survivorship.** Public revenue sources favour winners. This is offset with base rates and 67 failure records, but not removed.
- **Unverified profit.** TrustMRR revenue is payment-verified, but margins are owner-entered. Broker profit figures (SDE) often add back the owner's pay.
- **Model assignment.** 159 TrustMRR records had their business model assigned by keyword rules (flagged in their notes).
- **Projections are illustrative.** They exclude tax and the owner's time, and the Conservative case can lose money.
- **Puerto Rico.** Act 60 eligibility for SaaS or digital products is unconfirmed and needs a PR tax professional.

## Deliverables

| File | Contents |
|---|---|
| `EXECUTIVE_SUMMARY.md` | This summary |
| `FINAL_RECOMMENDATION.md` | Top three, alternate, what to approve |
| `VALIDATION_PLAN.md` | Three experiments, $950 ceiling, kill/continue thresholds |
| `TOP_10_DEEP_ANALYSIS.md` | Reverse engineering, evidence, finances and skeptic findings for the 10 finalists plus alternate; eliminated list |
| `COMPETITOR_INTELLIGENCE.md` | Incumbents, prices, channels, platform risk, AI commoditisation |
| `AUTOMATION_ARCHITECTURE.md` | How each top-3 business runs at about 2 h/week; what stays human |
| `FINANCIAL_MODELS.xlsx` | Live-formula models, editable blue inputs with sources |
| `MASTER_OPPORTUNITIES.csv` / `TOP_50_OPPORTUNITIES.csv` | All 77 scored opportunities / top 50 excluding eliminated |
| `MASTER_BUSINESS_EVIDENCE.csv`, `NICHES.csv` | All businesses with evidence labels and source URLs; 161 niches |
| `RESEARCH_DATABASE.sqlite` | Everything above in one database (`v_businesses` = deduplicated view) |
| `../dashboard/index.html` | Interactive offline dashboard: filter opportunities, evidence and models |

Rebuild everything from the saved research: `bash scripts/rebuild_all.sh && python3 -I scripts/export.py && python3 -I scripts/build_dashboard.py`.
