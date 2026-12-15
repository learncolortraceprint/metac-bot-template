# Top 10 Opportunities: Deep Analysis (plus one alternate)

_Compiled 2026-12-15 from project data only: `deliverables/RESEARCH_DATABASE.sqlite`, `analysis/skeptic_verdicts.json` (and skeptic_part1/2/3), `analysis/finance_summary.csv`, `analysis/finance_inputs.json`, `staging/BENCHMARKS.md`, `SCORING_RUBRIC.md`, `analysis/model_evidence.csv`. No new web research was done for this document._

## How to read this

- **Scores are out of 100, after penalties.** Eight sub-scores (profit 25, automation 25, willingness to pay 15, recurring 10, capital 10, acquisition cost 5, time to revenue 5, defensibility 5) are added, then penalties for weak evidence, platform dependence, regulation, founder dependence and AI commoditisation are subtracted (`SCORING_RUBRIC.md`).
- **The best scores are only 55-60.** No opportunity is a high-confidence winner. Every one of the top 10 was marked **weakened** by the skeptic reviewers, and all but one have "medium" confidence.
- **Differences of 1-3 points are noise.** Five opportunities tie at 55 and two at 56; treat ranks 1-10 as one group, not a league table. The alternate (54) is tied with the next-ranked opportunity (Google-Maps grid rank tracker, 54).
- **Survivorship control.** The typical indie software product earns very little: median MRR is $145, only 23.6% reach $1k MRR and 6.1% reach $10k MRR (bigideasdb analysis of TrustMRR, 2026-07) [benchmark B]; 68.6% of TrustMRR startups have under $1k all-time verified revenue [benchmark A]. The examples below are survivors and must not be read as typical outcomes.
- **Evidence tags.** Every figure carries one of: **[verified]** payment-provider-verified (TrustMRR/Stripe/RevenueCat); **[broker_listed]** seller figures on a broker listing (Flippa, Quiet Light, Empire Flippers, FE International); **[founder_reported]** the founder's own claim; **[third_party_est]** a third party's estimate; **[assumption]** our model input. Two extra tags are used: **[list price]** a public price found by a skeptic web check, and **[benchmark A/B/C]** a base rate from `BENCHMARKS.md` with its quality grade. In the evidence tables the tag is in the "Evidence type" column.
- **Finance figures are model outputs** from `FINANCIAL_MODELS.xlsx` (via `analysis/finance_summary.csv`). Their inputs are almost all assumptions; Conservative sits near survivorship base rates, Base follows the skeptics' realistic inputs, Optimistic approaches the evidence business. Not modelled: income tax (Puerto Rico Act 60 eligibility unconfirmed), the owner's own time, refunds beyond gross margin, currency effects. "Net profit in month 36" is that single month's profit. "Customers needed for $10k/mo profit" is simultaneous paying customers (for one-time products, sales per month).
- **Owner hours.** The target is under 2 h/week once stable. Most skeptic reviews say this is not credible in year 1.

## Summary list

| Rank | Opportunity | Model | Total | Confidence | Skeptic verdict |
|---|---|---|---|---|---|
| 1 | Immigration language-test prep (TCF/TEF Canada, CELPIP) | digital_product | 60 | medium | weakened |
| 2 | Exam-prep course for a certification with weak incumbents (Tree Nerd pattern) | digital_product | 59 | medium | weakened |
| 3 | Atlassian Forge app filling a Jira/Confluence gap | micro_saas | 58 | medium | weakened |
| 4 | Shopify ops app (bulk price/catalogue editing or order consolidation) | shopify_app | 56 | medium | weakened |
| 5 | Niche B2B trade directory + job board (property-preservation pattern) | niche_directory | 56 | medium | weakened |
| 6 | UK gas safety & EICR certificate app for sole-trader engineers (SEO) | vertical_saas | 55 | medium | weakened |
| 7 | AI patent-drawing generator for solo patent agents | ai_workflow | 55 | medium | weakened |
| 8 | Google Workspace add-on: niche Sheets/Docs integration | micro_saas | 55 | medium | weakened |
| 9 | Chart/image rendering API for no-code automations | api_business | 55 | medium | weakened |
| 10 | Productized WordPress/WooCommerce maintenance for US small businesses | productized_service | 55 | high | weakened |
| Alt. | Backup SaaS for a growing no-code platform (Podio pattern) | b2b_automation | 54 | medium | weakened |

---

## 1. Immigration language-test prep (TCF/TEF Canada, CELPIP)

_DB opp_id 30; model `digital_product`; niche: Immigration language-test prep (TCF/TEF/CELPIP)._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 19 | 13 | 6 | 9 | 4 | 4 | 3 | -12 | **60** | medium | weakened |

Penalty reasons (DB): needs native-language content creation -2; dependent on immigration policy -2; skeptic: Single outlier example; channel misattributed (app store, not SEO); evidence trending down; 8+ new copycat apps; AI-scoring cost/accuracy ignored.

### The opportunity in one paragraph

**Customer:** people applying to immigrate to Canada (or France) who need a TCF, TEF or CELPIP score. **Offer:** timed mock tests plus AI-scored writing and speaking practice. **Price:** the DB records $20-40/mo; the evidence business charges $19.99/mo or $49.99 per 3 months [list price, skeptic web check] and the finance model uses $15 / $20 / $25 [assumption]. **Channel:** the DB records "SEO, immigration forums/YouTube", but the skeptic found the evidence business is a mobile app sold through app stores, so the realistic first channel is App Store search and Apple Search Ads, not SEO.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| FreeTCF (id 663) | $20,000 last 30 days; $227k all-time | verified (TrustMRR category card) | 2026-12-15 | https://trustmrr.com/category/education |
| FreeTCF, skeptic re-read of profile | Peak $25.5k (Sep 2026), $23.4k (Oct), $20.2k (Nov); MRR -10.8% over 30 days; 1,042 subscriptions (~$19.5 average revenue per subscriber); founded 2025-07; Flutter mobile app billed through RevenueCat | verified (TrustMRR profile, re-scraped by skeptic) | 2026-12 | https://trustmrr.com/startup/freetcf.md |
| TCF Exam Hero | CAD 14.99/mo | list price (skeptic web check) | 2026-12 | (App Store search, no URL stored) |

**Evidence problems flagged by the skeptic:** (1) one example only; (2) the channel was mislabelled as SEO when it is an app-store app paying a 15% store fee; (3) revenue has fallen every month since the September 2026 peak; (4) 8+ copycat TCF apps (TCFgo, OuiTCF, AceTCF, TCF Exam Hero, SmartPrep and others) launched in 2025-26 at $10-20/mo; (5) the DB stores FreeTCF under model `membership`, not `digital_product`.

### Reverse engineering (Phase 4)

- **Why customers buy:** immigration is points-based, so the test score is high-stakes (DB thesis); the DB lists "few realistic mock tests for TCF/TEF" as the unsolved complaint, but this is not backed by a review sample in the data.
- **Why they stay:** mostly they do not. Lifetimes are tied to the exam date: the skeptic assumes 2-3 months [assumption]; RevenueCat reports 12-month retention of only 6.1% for AI apps on monthly plans [benchmark B]. The finance model uses 30-50% monthly churn [assumption].
- **How competitors acquire customers:** app-store search and Apple Search Ads (skeptic); the skeptic assumes $15-40 per paid subscriber through Apple Search Ads, with no niche data [assumption].
- **Needs a human:** writing and checking an original question bank with native French speakers; updating when exam formats change; replying to store reviews; tuning ads; support. **Can be automated:** scoring, billing, delivery.
- **Unsolved complaints:** "few realistic mock tests" (DB, unverified). No review mining was done for this niche.
- **How an original, better product could win:** an original question bank written by native speakers (never copied from France Education International, which the skeptic flags as an IP risk), AI speaking feedback calibrated to the published rubric (DB differentiation), and a web checkout to avoid the 15% store fee (skeptic). This is a quality and price play, not a moat.
- **Replication difficulty:** low. Eight-plus apps appeared within about a year, which is direct proof that copying is easy (defensibility 3/5).
- **Market:** the DB says growing (Canadian francophone targets), but the skeptic notes Canada trimmed its 2026/27 francophone targets (9.5% to 9%, 10% to 9.5%) and copycats are arriving. Best label: **growing demand, becoming saturated**.

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $2,500 | not in 36 mo | not in 36 mo | $22,480 | -$815 | 60 | unreachable | 4 |
| Base | $1,500 | 13 | 22 | $3,236 | $450 | 150 | 2,538 | 3 |
| Optimistic | $1,000 | 4 | 8 | $1,402 | $8,099 | 500 | 616 | 2 |


**What has to be true for Base:** For Base to hold, a new app must win 5 paying subscribers in its first selling month, ramping toward 60 new a month, at $20/mo with 40% monthly churn, $25 acquisition cost and a 15% store fee [all assumption]; even then month-36 profit is only about $450, and $10k/mo would need about 2,538 paying customers at once.

### Skeptic's main failure modes

- Single, shrinking outlier as the only evidence; copycat saturation already under way.
- Very short customer lifetimes (people leave after the exam), so the business must keep buying new customers.
- Costs left out of the original thesis: LLM and speech-scoring API costs, native-French content, rubric calibration, exam-format changes, store refunds, question-bank IP risk.
- Policy risk: immigration targets can be cut.
- **Better alternative named:** "Same compulsory-exam pattern in a language test with fewer apps (e.g., TEF Canada-only or a Spanish/German citizenship test), or a one-time-purchase web course to avoid store fees; or buy a small existing TCF app on TrustMRR/Flippa." 

### Realistic owner hours and recurring tasks

Finance model: 4 / 3 / 2 h/week (Conservative / Base / Optimistic) [assumption]. The skeptic says under 2 h/week is "not credible in year 1". Recurring tasks: content QA and new questions, exam-format updates, store review replies, ad-bid tuning, support emails, app releases.

---

## 2. Exam-prep course for a certification with weak incumbents (Tree Nerd pattern)

_DB opp_id 29; model `digital_product`; niche: Trade certification exam prep._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | 19 | 14 | 3 | 9 | 4 | 4 | 3 | -12 | **59** | medium | weakened |

Penalty reasons (DB): specific certification not yet validated; Tree Nerd may be an outlier -3; needs paid subject-matter expert content -2; skeptic: Unspecified niche; 1 of 4 evidence IDs irrelevant, 1 a different model; best example is a <12-month outlier with unknown (likely paid) acquisition; profit founder-entered.

### The opportunity in one paragraph

**Customer:** candidates for a compulsory professional or trade certification (the DB does not yet name which one). **Offer:** a video and question-bank course, optionally with a pass guarantee. **Price:** $60-229 one-time (DB), anchored on Tree Nerd's $60 / $199 / $229 tiers [verified price on TrustMRR profile]; the model uses $99 / $149 / $199 [assumption]. **Channel:** the DB says SEO on exam keywords and YouTube clips, but the skeptic found neither verified example actually relies on SEO (one uses Google Ads + Instagram; the other's channel is unknown).

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Tree Nerd Academy (id 561), arborist (ISA) exam prep | $40,250 last 30 days; $307,296 last 12 months; months Jun-Nov 2026: $33,229 / $38,886 / $33,224 / $34,236 / $34,940 / $43,625; 753 users; domain rating 6 | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/startup/tree-nerd-academy.md |
| Tree Nerd Academy, profit | $38,238/mo, derived from a 95% margin | founder_reported (owner-entered margin) | 2026-12-15 | same |
| Spanish food-handler course (id 98) | $22,000 last 30 days; ~$224k lifetime; skeptic re-read: $39.6k (Sep) down to $26.2k (Nov), -28.5% over 30 days | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/education ; profile https://trustmrr.com/startup/startup-a66a92db7a72 |
| FreeTCF (id 663) | see opportunity #1 | verified | 2026-12-15 | https://trustmrr.com/category/education |
| Unnamed LinkedIn SaaS (id 107) | was ~$30-35k/mo, killed by a LinkedIn notice | founder_reported | 2025-10-24 | https://indiehackers.com/post/how-one-email-killed-our-30k-mrr-business-in-an-instant-5e71224595 |
| IIBA business-analyst cert prep (niche 107) | $295k/yr, listed at 3.0x | broker_listed (Empire Flippers) | 2026-12-15 | https://empireflippers.com/marketplace/digital-product-businesses-for-sale/ |
| Exam/certification study guides on KDP (id 231) | $2,450/mo revenue, $1,540/mo profit, 1.6x annual profit | broker_listed (Flippa) | 2026-12-15 | https://flippa.com/13391244-highly-profitable-amazon-kdp-business-premium-portfolio-of-evergreen-educational-and-certification-guides-scalability-in-a-recession-proof-test-prep-market |

**Evidence problems flagged by the skeptic:** Tree Nerd was founded 2025-12 (a sub-12-month outlier); its 95% margin is owner-entered; with domain rating 6 and ~10.6k visitors/month its traffic is not SEO, so the channel is unknown (likely ads, social or community) and the founder appears to be an arborist (a subject-matter expert). The food-handler course uses paid ads and is falling. Of the four cited IDs, 663 is a different model (subscription app) and 107 is an irrelevant failed LinkedIn SaaS that "should not be evidence". No specific certification has been chosen, so nothing is validated yet.

### Reverse engineering (Phase 4)

- **Why customers buy:** the exam is compulsory for the job, so candidates pay to pass (DB thesis). The DB complaint "official materials dry; incumbents expensive or outdated" is not backed by a review sample.
- **Why they stay:** they do not need to. It is a one-time purchase with lifetime access; the model treats churn as 100% (every sale is a new customer) [assumption]. Revenue depends on a steady flow of new candidates.
- **How competitors acquire customers:** the food-handler course uses Google Ads and Instagram (skeptic); Tree Nerd's channel is unknown. The skeptic assumes $25-60 per sale using Google's $5.42 average CPC [benchmark B] and a 10-20% landing-to-sale rate [assumption].
- **Needs a human:** subject-matter-expert content, the annual refresh when the exam blueprint changes, refund/guarantee handling, support emails. **Can be automated:** delivery, quizzes, billing.
- **Unsolved complaints:** not measured in the data.
- **How an original, better product could win:** an adaptive question bank, mobile-first design and a clear pass guarantee (DB differentiation), written with a certified practitioner on revenue share (skeptic) and sold as a one-time web purchase. All questions must be original; exam-body content is copyright-protected (niche 47 regulatory note).
- **Replication difficulty:** moderate. Content requires real expertise; once built, competitors can copy the format. In arborist prep the skeptic already counts ISA's own practice exam, Mometrix, Udemy and 4+ apps.
- **Market:** the DB says stable/growing; niche 47 says growing; niche 107 says stable. Demand is tied to licensing rules, so **stable** is the safer label.

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $4,000 | 8 | 28 | $4,430 | $277 | 15 | 402 | 3 |
| Base | $2,000 | 3 | 7 | $2,160 | $3,565 | 40 | 111 | 2 |
| Optimistic | $1,000 | 3 | 4 | $1,160 | $18,651 | 120 | 65 | 1.5 |


**What has to be true for Base:** For Base to hold, a new site must sell 3 courses in its first selling month at $149, ramping toward 40 sales a month, at a $40 acquisition cost and 92% gross margin [all assumption]; it then makes about $3,565 in month 36, and $10k/mo would need about 111 sales every month (for a one-time product, "customers needed" means monthly sales).

### Skeptic's main failure modes

- No niche chosen, so the opportunity is a pattern, not a validated business.
- The best example is a young outlier whose real channel is unknown; one-time revenue needs constant paid acquisition.
- Costs left out: buying expert content, pass-guarantee refunds and chargebacks, exam-blueprint updates, ad spend.
- **Better alternative named:** "Partner with a certified practitioner on rev-share for a mandatory exam with no app/course leader, sold as one-time web purchase; validate with a $300 search-ads test before building." 

### Realistic owner hours and recurring tasks

Finance model: 3 / 2 / 1.5 h/week [assumption]. Recurring tasks: annual content refresh, refund and guarantee requests, support emails, ad monitoring. This is one of the more plausible sub-2 h/week options once content is finished, but only if ads run on autopilot.

---

## 3. Atlassian Forge app filling a Jira/Confluence gap

_DB opp_id 12; model `micro_saas`; niche: Atlassian/Jira/Confluence apps for small teams._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 19 | 12 | 9 | 7 | 5 | 2 | 3 | -12 | **58** | medium | weakened |

Penalty reasons (DB): platform dependence (Atlassian fees/policy) -5; founder-reported/title-only evidence -2; skeptic: Only evidence is a 6-year-old founder post (misdated) and a title; native-feature/AI absorption risk. Partly offset by verified 0% rev-share on first $1M.

### The opportunity in one paragraph

**Customer:** small and medium teams on Jira and Confluence Cloud. **Offer:** one focused app built on Atlassian's Forge platform (for example reporting, templates or a compliance export). **Price:** $1-5 per user per month in tiers, billed by Atlassian (DB); the model assumes $30 / $45 / $60 average per paying install [assumption]. **Channel:** Atlassian Marketplace search.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Agile Docs (id 541) | $4,149 MRR after 18 months ($1,285 at 6 months); ~$230 MRR growth per month | founder_reported | 2020-11-07 (redated by skeptic; DB had 2026) | https://www.indiehackers.com/post/reaching-4149-mrr-in-the-atlassian-marketplace-a3cc93a067 |
| Atlassian agile-workflow app sold via FE International (id 542) | $25k MRR (listing title only; sale price not seen) | broker_listed | 2026-12-15 | https://feinternational.com/buy-a-website/46951-atlassian-app-recurring-agile-workflow-visualization-25k-mrr |
| Atlassian Marketplace (niche 114/127) | >$7B cumulative marketplace sales; Forge partner share 84% from Apr 2026, 83% from Oct 2026; Connect 80% then 75%; 0% revenue share on first $1M lifetime Forge revenue; 5,000+ apps | official platform pages (collected by agent_platforms) | 2026 | https://www.atlassian.com/blog/developer/updates-to-marketplace-revenue-share-2026 ; https://www.atlassian.com/blog/teamwork/atlassian-marketplace-7-billion |

**Evidence problems flagged by the skeptic:** no verified revenue record at all; the only founder report is six years old and was misdated in the DB; the $25k MRR figure is a search-result title. On the positive side the skeptic confirmed the 0% revenue share on the first $1M of lifetime Forge revenue.

### Reverse engineering (Phase 4)

- **Why customers buy:** teams need features Jira/Confluence lack (workflow, reporting, documentation, compliance) and can buy them in one click through their existing Atlassian bill (niche 127).
- **Why they stay:** the app is embedded in team workflow, priced per seat and billed with the Atlassian subscription; the model assumes 2-3% monthly churn using the Recurly B2B average of 3.5% [benchmark C] and ChartMogul B2B median NRR of 82% [benchmark B].
- **How competitors acquire customers:** Marketplace search; the skeptic notes discoverability is tilted towards apps that already have installs and reviews. Large portfolio vendors (Appfire, Tempo) dominate (niche 114).
- **Needs a human:** Cloud Fortified/security requirements, Forge API changes and deprecations, low-volume B2B support, required EULA, privacy policy and service desk. **Can be automated:** billing, licensing, installs, updates.
- **Unsolved complaints:** legacy apps abandoned after Server end-of-life (niche 127); no review sample in the data.
- **How an original, better product could win:** Forge-native (data-residency friendly), simpler pricing than portfolio vendors (DB), aimed at a compliance/export gap left by retiring Server/Connect apps (skeptic). Build from Atlassian's public APIs only.
- **Replication difficulty:** medium. It needs real development skills (or a $5-15k contractor [assumption]) and passing Atlassian's security requirements, which also keeps casual copycats out.
- **Market:** DB says **growing** (forced migration to cloud); niche 114 calls it stable; the 2029 Data Center end-of-life date is marked "verify".

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $1,000 | 10 | 21 | $1,668 | $1,016 | 54 | 468 | 3 |
| Base | $600 | 5 | 10 | $798 | $5,113 | 124 | 241 | 2 |
| Optimistic | $300 | 3 | 5 | $400 | $15,880 | 279 | 177 | 1.5 |


**What has to be true for Base:** For Base to hold, the app needs about 1 new paying install a month at first, growing 10% a month to 8 a month, at about $45/mo per install, 2.5% monthly churn and no paid acquisition [all assumption]; that gives about $5,113 profit in month 36 and needs about 241 paying installs for $10k/mo.

### Skeptic's main failure modes

- Atlassian (including Rovo AI) ships the feature natively; revenue-share terms change (Connect is already moving to 75%).
- Slow ramp: the only data point is ~18 months to $4k MRR.
- Security and compliance obligations (EULA, privacy policy, service desk, security SLAs), Forge limits and deprecations.
- Small teams only pay $10-50/mo.
- **Better alternative named:** "Among the list this is one of the better fits; prefer a Forge app for a compliance/export gap left by retiring Server/Connect apps, priced to hit $500+/mo per customer bands." 

### Realistic owner hours and recurring tasks

Finance model: 3 / 2 / 1.5 h/week [assumption]. Skeptic: under 2 h/week is "plausible only after maturity". Recurring tasks: security patching, Forge API updates, B2B tickets, marketplace listing upkeep.

---

## 4. Shopify ops app (bulk price/catalogue editing or order consolidation)

_DB opp_id 14; model `shopify_app`; niche: Shopify catalogue bulk-editing / order-consolidation apps._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | 15 | 13 | 8 | 9 | 4 | 3 | 2 | -13 | **56** | medium | weakened |

Penalty reasons (DB): single-store platform dependence and sherlocking risk -6; skeptic: Low ARPU in a saturated category; the best example needs ~20 h/wk support and paid ads; growth figure seasonal.

### The opportunity in one paragraph

**Customer:** Shopify merchants with large catalogues or frequent promotions. **Offer:** an original bulk price/catalogue editing app or an order-consolidation app. **Price:** $9-49/mo (DB); the skeptic says the realistic anchor is about $9.99/mo (Rubix $7.99-11.99, Hyper $9.99) [list price]. **Channel:** Shopify App Store search. Note that the finance model was run on the skeptic's narrower variant, "Shopify ops app in a narrow, under-served sub-niche", at $9.99 / $12 / $19 [assumption].

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Rubix Bulk Price Editor (id 861) | $5,066 last 30 days; MRR $3,832; ~589-592 subscriptions at $7.99-11.99 (~$6.5 ARPU); founded 2020; listed for sale at $180k (skeptic: as part of a 3-app portfolio) | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/startup/rubix-bulk-price-editor.md |
| Rubix, profit | $4,813/mo from a 95% margin | founder_reported | 2026-12-15 | same |
| Mergify (id 402), order-merging app | $14,000/mo revenue, $12,100/mo profit (86%), asking $645k (4.4x); 2,243 subscriptions, 4% churn; seller says support takes "less than 20 hours weekly"; growth via App Store ads + Google Ads at ~$10 CAC | broker_listed (Flippa; DB notes no "Data Verified" badge) | 2026-12-15 | https://flippa.com/12766656-mergify-is-a-shopify-app-that-combines-multiple-customer-orders-into-one-shipment-helping-stores-save-on-shipping-costs |
| Rush (id 490), order tracking | $20,000 MRR (year not stated) | founder_reported | 2026-05 | https://www.starterstory.com/stories/this-dropshipper-built-a-20k-month-shopify-order-tracking-app |
| Zigpoll (id 537), post-purchase surveys | $125k MRR (other sources say $68k-142k) | founder_reported | 2026-12-15 | https://www.indiehackers.com/post/hitting-125k-mrr-as-a-solo-founder-by-doubling-down-on-the-right-segment-c4o2Tfs6mjdpip5yZhaO |
| Barn2 Bulk Quantity Discounts (id 525), a new app from an established team | $291 total revenue in 2025 from 709 installs | founder_reported | 2026-10-19 | https://barn2.com/blog/shopify-app-store-saturation/ |

**Evidence problems flagged by the skeptic:** Rubix's +47.7% 30-day growth is Black Friday seasonality; it took 6 years to reach ~$3.9k MRR. Mergify contradicts the low-hours claim (under 20 h/week of support, paid ads). Rush and Zigpoll are founder-reported and in different niches, and Zigpoll's figures conflict.

### Reverse engineering (Phase 4)

- **Why customers buy:** the app saves merchants hours on repetitive catalogue work or cuts shipping cost by merging orders (DB thesis).
- **Why they stay:** the tool is used every promotion cycle; Mergify reports 4% monthly churn [broker_listed]. But niche 111 reports a typical app loses ~4 shops for every 10 gained per year (Store Leads) [third_party_est].
- **How competitors acquire customers:** App Store search, Shopify App Store ads and Google Ads (Mergify); reviews drive ranking. 55.3% of apps have zero reviews and 80% of 2026-launched apps have none (niche 111) [third_party_est]; Barn2 needed ~6 months and 1,000 free users to earn the Built for Shopify badge.
- **Needs a human:** fast support (merchants expect live chat), review management, yearly/quarterly Shopify API upgrades, Built for Shopify requirements, refunds after bad bulk edits. **Can be automated:** billing through Shopify, background jobs, rollback.
- **Unsolved complaints:** from 1-3 star reviews in niche 123: continued billing for non-working apps, surprise usage charges, unanswered tickets, features silently breaking (SuperLemon: 29% one-star of 343 reviews).
- **How an original, better product could win:** undo/rollback safety, transparent flat pricing and fast support macros (DB), aimed at a sub-niche with fewer than 5 serious listings and higher ARPU (skeptic). Never buy or incentivise reviews (niche 123 note).
- **Replication difficulty:** low. Bulk price editing has 15-19 listings, many with free tiers (Easy Bulk Price Edit ~1,950 reviews), plus AI bulk editors and Shopify's native bulk editor.
- **Market:** **platform growing, per-app returns declining**: app count growing >28%/yr vs shops 10-14%/yr; apps per 1,000 shops rose from 5.5 (Jul 2023) to 8.8 (2026) (niche 111).

### Financial snapshot

_Modelled as the skeptic's narrower variant: "Shopify ops app in a narrow, under-served sub-niche"._

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $1,500 | 12 | 22 | $2,658 | $1,190 | 175 | 1,303 | 5 |
| Base | $800 | 6 | 11 | $1,140 | $4,498 | 450 | 980 | 3 |
| Optimistic | $300 | 4 | 6 | $470 | $16,616 | 987 | 594 | 2 |


**What has to be true for Base:** For Base to hold, the app needs 3 new paying merchants in its first selling month, growing 25% a month to 30 a month, at $12/mo, 5% monthly churn and $5 acquisition cost [all assumption]; it then makes about $4,498 in month 36, and $10k/mo would need about 980 paying merchants because the price is so low.

### Skeptic's main failure modes

- Low ARPU in a saturated category; the best example needs ~20 h/week of support and paid ads.
- Shopify ships the feature natively ("sherlocking", niche 112); 5.9% of the App Store removed in one quarter [benchmark C].
- Data-loss liability if a bulk edit goes wrong.
- **Better alternative named:** "Pick a Shopify ops niche with fewer than 5 serious listings and higher ARPU (B2B/wholesale, compliance labels, market-specific tax/shipping), not bulk price editing." 

### Realistic owner hours and recurring tasks

Finance model: 5 / 3 / 2 h/week [assumption]; Mergify's seller reports under 20 h/week [broker_listed]. Recurring tasks: merchant support, review replies, Shopify API version upgrades, Built for Shopify compliance, refunds.

---

## 5. Niche B2B trade directory + job board (property-preservation pattern)

_DB opp_id 23; model `niche_directory`; niche: Niche trade directories/job boards (property preservation etc.)._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 19 | 12 | 6 | 9 | 3 | 2 | 4 | -11 | **56** | medium | weakened |

Penalty reasons (DB): Google/SEO dependence -3; skeptic: Evidence is 8-15-year-old survivors; revenue mostly one-off posts; time-to-revenue and cold-start badly understated.

### The opportunity in one paragraph

**Customer:** companies and workers in one under-served trade (the DB uses property preservation as the pattern). **Offer:** paid company listings, featured placement and job posts. **Price:** $29-99/mo per listing and $49-149 per job post (DB); the model uses $49 / $59 / $79 [assumption]. **Channel:** SEO plus manual outreach to seed the first vendors.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Property Vendors (id 64) | $3,800 last 30 days; MRR $404; $159k all-time; skeptic re-read: founded 2018, $35k over 12 months (~$2.9k/mo), 26 subscriptions | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/real-estate |
| Country-specific job board (id 81) | $12,000 last 30 days; MRR $4,000; $105k all-time; skeptic: founded 2011, 304k visitors/mo, $0.04 per visitor, 70% margin, 12-month average $7.8k/mo | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/recruiting |
| Fitness directory via Quiet Light (id 443) | $86,057/mo revenue; $47,391/mo SDE (55%, includes owner pay); asking $1.9M; 13 years old | broker_listed | 2026-12-15 | https://quietlight.com/listings/ |
| JobBoardSearch (id 760) | $3,300 last 30 days; MRR $499 (1 subscription); $108k all-time; founder has 10.9k X followers | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/recruiting |
| Local classifieds site (id 49), not cited by the DB but relevant | >$25k MRR after 5 years; cold outreach to local service businesses "converted well", paid social gave vanity traffic | founder_reported | 2026 | https://www.indiehackers.com/post/five-years-in-how-a-boring-local-classifieds-site-quietly-crossed-25k-mrr-4d2395fb81 |
| AI-run food-service directory (id 186) | $561/mo revenue, $531/mo profit, ~1 h/week, 8 years old | broker_listed (Flippa) | 2026-12-15 | https://flippa.com/13753868-a-directory-business-on-ai-autopilot-8-years-old-700-city-pages-in-the-us-uk-australia-and-canada-run-day-to-day-by-a-trained-ai-agent-earns-625-mo |

**Evidence problems flagged by the skeptic:** the examples are 8-15-year-old survivors, not new-entrant outcomes; the DB used Property Vendors' peak 30 days ($3.8k) rather than its 12-month average (~$2.9k); the fitness directory is an irrelevant scale and its SDE includes owner pay; JobBoardSearch runs on the founder's personal audience.

### Reverse engineering (Phase 4)

- **Why customers buy:** vendors want to be found by the few large buyers in a small trade, and employers want trade-specific candidates (DB thesis).
- **Why they stay:** listing subscriptions renew while they bring work; the model assumes 8-12% monthly churn on listings [assumption]. Most revenue in the examples is one-off job posts, not subscriptions (skeptic).
- **How competitors acquire customers:** long-running SEO (the job board has 15 years of it), the founder's social audience (JobBoardSearch), cold outreach (local classifieds site). The trade itself relies on Facebook groups and word of mouth (DB).
- **Needs a human:** seeding and moderating listings, spam/scam moderation, payment disputes on job posts, occasional sales emails; first 100 paying listers need manual outreach or calls (skeptic). **Can be automated:** listing billing, expiry, the job-post flow.
- **Unsolved complaints:** trade members rely on Facebook groups and word of mouth (DB); no complaint data collected.
- **How an original, better product could win:** verified-company badges and trade-specific filters (DB), in a trade with no existing board. Do not scrape or copy listings from existing boards.
- **Replication difficulty:** technically easy (off-the-shelf job-board software); the hard part is the two-sided cold start, which is also the only moat.
- **Market:** DB says **stable**. Risk signals: Google AI Overviews cutting directory clicks (skeptic) and Remote OK/Nomad List's founder-reported decline as chatbots replace search (id 145) [founder_reported].

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $800 | 9 | 18 | $1,396 | $695 | 24 | 310 | 5 |
| Base | $500 | 6 | 10 | $703 | $2,470 | 56 | 220 | 3 |
| Optimistic | $300 | 3 | 5 | $400 | $8,818 | 133 | 150 | 2 |


**What has to be true for Base:** For Base to hold, the owner must sign about 1 paying lister a month at first, growing to 6 a month, at $59/mo with 10% monthly churn and $50 acquisition cost (mostly outreach time) [all assumption]; that gives about $2,470 in month 36 and needs about 220 paying listers for $10k/mo.

### Skeptic's main failure modes

- Two-sided cold start; time to revenue badly understated; examples are decade-long ramps.
- Revenue mostly one-off posts; Google traffic dependence; AI Overviews.
- Spam/scam moderation and payment disputes.
- The proposed trade (property preservation) is already served by Property Vendors, Craigslist and servicers' own vendor-management departments.
- **Better alternative named:** "Acquire an existing small niche job board with traffic (Flippa/TrustMRR, often ~1.5-2.5x profit) instead of building from zero, or skip directories." 

### Realistic owner hours and recurring tasks

Finance model: 5 / 3 / 2 h/week [assumption]. The AI-run directory claims ~1 h/week [broker_listed] but earns only $531/mo. Recurring tasks: moderation, outreach to new listers, renewals, dispute handling, SEO content.

---

## 6. UK gas safety & EICR certificate app for sole-trader engineers (SEO)

_DB opp_id 1; model `vertical_saas`; niche: UK gas safety & EICR certificate apps for sole-trader engineers._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 19 | 13 | 9 | 9 | 3 | 3 | 4 | -18 | **55** | medium | weakened |

Penalty reasons (DB): no revenue example in gas/EICR itself, analogue FireCert only -6; crowded UK cert-app market -2; skeptic: No direct evidence; analogue's price point does not transfer (commodity GBP12-32 market with 6+ tools); offline mobile build exceeds budget.

### The opportunity in one paragraph

**Customer:** UK Gas Safe and electrical (NICEIC) sole traders and small firms; landlords' agents second. **Offer:** a mobile and web certificate builder (CP12 gas safety, EICR, minor works) that emails a PDF to the client, sends renewal reminders and keeps a landlord record vault. **Price:** GBP 15-39/mo per engineer (DB); the skeptic says GBP 15-20 is needed to compete and the model uses $20 / $25 / $32 [assumption]. **Channel:** Google search for certificate-form keywords and trade forums.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| FireCert (id 9), UK fire-alarm and emergency-lighting certificates (an analogue, not gas/EICR) | $5,403 last 30 days; MRR $5,510; 46 subscriptions at GBP 79 / 129 (~$118 ARPU); $234 (Mar) to $5,515 (Nov 2026); $28.6k all-time; 85k Google impressions and 882 visitors per 30 days ($6.13 revenue per visitor); domain rating 26 | verified (TrustMRR, Stripe) | 2026-12-15 | https://trustmrr.com/startup/firecert.md |
| FireCert, profit | $5,133/mo from a 95% margin | founder_reported | 2026-12-15 | same |
| Gas/EICR incumbents (skeptic web check) | Gas Engineer Software GBP 18-32/mo; Tradecert GBP 18; TestFast GBP 15; SparkCerts GBP 12; RhinoCert GBP 14.99; iCertifi ~GBP 80/yr; free cert apps | list price | 2026-12 | (no URLs stored) |

**Evidence problems flagged by the skeptic:** there is **no revenue example in gas or EICR at all**; FireCert is a different trade in a higher price tier, and its growth is flattening (Sep $4.7k, Oct $4.6k, Nov $5.5k). At GBP 15-39 a new entrant needs roughly 4x FireCert's customer count for the same revenue.

### Reverse engineering (Phase 4)

- **Why customers buy:** landlord gas certificates are annual and EICRs five-yearly and mandatory (DB), so engineers must produce compliant paperwork for every job.
- **Why they stay:** certificates and client records live in the app, and renewal reminders bring repeat jobs; the model assumes 3-5% monthly churn (Recurly B2B 3.5% [benchmark C], sole traders churn more [assumption]).
- **How competitors acquire customers:** Google search; incumbents already rank for "CP12 app" and "EICR software", and many tools are bundled into job-management suites (skeptic).
- **Needs a human:** form-spec updates when BS 7671 or Gas Safe forms change, onboarding support, template compliance checks, app-store releases. **Can be automated:** billing, PDF generation, reminders, self-serve trial.
- **Unsolved complaints:** "clunky desktop-era cert software and per-cert fees" is marked in the DB as an estimate still to be validated.
- **How an original, better product could win:** an original offline-first mobile app with voice-to-form input and automatic reminders that win landlord repeat jobs for the engineer, with no copying of FireCert code or branding (DB).
- **Replication difficulty:** high for this owner: an offline mobile app costs more than the $1k budget (skeptic: $1,500-5,000 unless the owner builds it [assumption]), and the owner in Puerto Rico has no UK trade network.
- **Market:** **stable** (mandatory certificates), but **crowded** at the low price tier (niche 141 competitor density high).

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $5,000 | 27 | not in 36 mo | $12,654 | $333 | 85 | 1,167 | 4 |
| Base | $2,500 | 18 | 25 | $4,826 | $2,181 | 158 | 603 | 3 |
| Optimistic | $1,000 | 9 | 14 | $1,897 | $8,607 | 375 | 403 | 2 |


**What has to be true for Base:** For Base to hold, the owner must spend about $2,500 to build (above the budget) and win about 1 paying engineer a month at first, growing to 10 a month, at $25/mo with 4% churn and $100 acquisition cost [all assumption]; first profit only comes in month 18, month-36 profit is about $2,181, and $10k/mo needs about 603 subscribers.

### Skeptic's main failure modes

- No direct evidence; the analogue's price does not transfer to a commodity GBP 12-32 market with 6+ tools.
- Build cost above budget; accuracy liability; UK GDPR; regulation updates.
- New site (domain rating 0) faces incumbents in search.
- **Better alternative named:** "Copy FireCert's actual higher-priced niche shape (low-competition, multi-system compliance records at GBP79+) in a US/UK trade where no cheap cert app exists, rather than the crowded gas/EICR tier." 

### Realistic owner hours and recurring tasks

Finance model: 4 / 3 / 2 h/week [assumption]. Skeptic: under 2 h/week unlikely. Recurring tasks: regulation and form updates, onboarding support, app-store releases, template checks.

---

## 7. AI patent-drawing generator for solo patent agents

_DB opp_id 9; model `ai_workflow`; niche: Patent drawing generation with AI._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 19 | 11 | 7 | 9 | 3 | 3 | 2 | -10 | **55** | medium | weakened |

Penalty reasons (DB): AI commoditising -2; single verified example -2; skeptic: evidence stale since Jul-2026 key expiry; funded competitor (Solve Intelligence) already bundles feature; AI-commoditisation and inference costs

### The opportunity in one paragraph

**Customer:** patent agents, small IP firms and inventors. **Offer:** text or sketch to USPTO-format line drawings with numbered callouts. **Price:** $20-80/mo (DB), matching PatentFig's Free / $20 / $40 / $80 tiers [list price on TrustMRR profile]; the model uses $40 / $40 / $49 [assumption]. **Channel:** SEO and IP forums.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| PatentFig (id 28) | $6,030 last 30 days and MRR $2,790 as of the last sync; $1,010 (Mar) to $4,830 (Jun); skeptic: $4,410 in July, already below June; $17,130 all-time; 66 subscriptions; 6,240 visitors per 30 days ($0.97 revenue per visitor); founded Feb 2026 | verified (TrustMRR, Stripe) but **stale: Stripe key expired 2026-07-18** | 2026-07-18 | https://trustmrr.com/startup/patentfig.md |

**Evidence problems flagged by the skeptic:** single young example; the figure is 5 months stale because the payment key expired; no margin or churn data (so profit score is capped at 14 by the rubric).

### Reverse engineering (Phase 4)

- **Why customers buy:** human draftsmen are slow and expensive per sheet (DB complaint, not review-verified).
- **Why they stay:** weak evidence. AI products under $50/mo show only 23% gross revenue retention per year (ChartMogul) [benchmark B]; the model uses 7-11% monthly churn [assumption].
- **How competitors acquire customers:** SEO (PatentFig); the skeptic says "patent drawing" search terms are already held by incumbents and draftsman services.
- **Needs a human:** fixing edge-case figures, keeping up with drawing rules (37 CFR 1.84), handling refunds when figures fail, support for demanding attorneys. **Can be automated:** rendering, billing.
- **Unsolved complaints:** slow, costly draftsmen (DB).
- **How an original, better product could win:** better callout numbering and CAD import using an original model pipeline (DB).
- **Replication difficulty:** low and falling: a VC-funded patent suite (Solve Intelligence) already generates figures that propagate reference numerals, PatentDrawingAI exists, and "frontier image models improve monthly" (skeptic).
- **Market:** DB says **growing**, but it is **AI-commoditising** (penalty -2).

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $1,500 | 16 | 30 | $3,351 | $432 | 43 | 736 | 4 |
| Base | $900 | 10 | 17 | $1,874 | $1,517 | 81 | 488 | 3 |
| Optimistic | $600 | 5 | 9 | $1,009 | $5,458 | 186 | 335 | 2 |


**What has to be true for Base:** For Base to hold, the product must win 1 paying subscriber in its first selling month, growing to 8 a month, at $40/mo with 9% monthly churn, a $40 acquisition cost and only 65% gross margin because of inference costs [all assumption]; that gives about $1,517 in month 36 and needs about 488 subscribers for $10k/mo.

### Skeptic's main failure modes

- Evidence stale since the July 2026 key expiry; one young example.
- A funded competitor already bundles the feature; general image models may do it for free.
- Inference cost per figure (gross margin perhaps 50-70%), refunds, professional-liability exposure.
- **Better alternative named:** "Exam-prep course (#2) or a compliance-records SaaS has similar professional buyers without per-use inference cost or AI commoditisation." 

### Realistic owner hours and recurring tasks

Finance model: 4 / 3 / 2 h/week [assumption]. Skeptic: under 2 h/week "doubtful early". Recurring tasks: edge-case figure fixes, rule updates, model/API upgrades, support.

---

## 8. Google Workspace add-on: niche Sheets/Docs integration

_DB opp_id 13; model `micro_saas`; niche: Google Workspace Marketplace add-ons economics._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 19 | 12 | 8 | 7 | 4 | 3 | 2 | -13 | **55** | medium | weakened |

Penalty reasons (DB): platform policy (restricted-scope security assessment, Gemini absorption) -4; founder-reported -2; skeptic: Both verified examples are multi-person, one VC-backed, both declining; YAMM data is old; security assessment and API-maintenance costs omitted.

### The opportunity in one paragraph

**Customer:** small-business operations and marketing teams that live in Google Sheets. **Offer:** one integration (for example a niche CRM or ERP synced into Sheets) with scheduled refresh. **Price:** $10-50/mo (DB); the model uses $10 / $15 / $25 per month [assumption]. **Channel:** Google Workspace Marketplace search plus "X to Google Sheets" SEO.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Yet Another Mail Merge (id 514) | ~$70k/mo; 860,000+ users; Free / $25 per year / $50 per year | founder_reported (undated, pre-2024) | pre-2024 (DB date 2026-12-15 is the read date) | https://www.indiehackers.com/interview/yet-another-mail-merge-3d1d726b51 |
| Sync2Sheets (id 496), Notion to Sheets | $9,000 MRR; 400+ paying customers; solo | founder_reported (Starter Story) | 2026-05 | https://www.starterstory.com/stories/sync2sheets-give-notion-the-superpowers-of-google-sheets |
| Superjoin (id 787), CRM to Sheets | $11,000 last 30 days; $291k all-time; skeptic: VC-backed, 2-5 people, SOC 2 Type II, 116 accounts, fell from $16.6k (Jan 2026) to $10.5k (Nov); listed for sale at 2.3x | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/sales |
| Data Bloo (id 582), Looker Studio connectors | $7,600 last 30 days; MRR $6,200; $672k all-time; skeptic: 2-5 people, fell from $18.4k (Mar) to $7.6k (Nov) | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/analytics |

**Evidence problems flagged by the skeptic:** both verified examples are multi-person teams (one VC-backed) and both are shrinking; YAMM's figure is old; Sync2Sheets is founder-reported.

### Reverse engineering (Phase 4)

- **Why customers buy:** native connectors only cover big apps (DB), so teams pay for "glue" to get their data into Sheets.
- **Why they stay:** scheduled syncs feed reports people use every week; the model assumes 4-6% monthly churn [assumption].
- **How competitors acquire customers:** Marketplace search and in-product "Get add-ons" (niche 120); Mailmeteor reached 500k users in a year with the marketplace as its main channel (niche 120, Starter Story interview); Sync2Sheets also used the Notion community.
- **Needs a human:** OAuth verification renewals, the annual CASA security assessment for restricted scopes (~$540-720/yr per skeptic; self-scan no longer accepted), handling upstream API breakage, sync-error support. **Can be automated:** sync jobs, billing.
- **Unsolved complaints:** "native connectors cover only big apps" (DB).
- **How an original, better product could win:** pick an app with no native connector, use only non-restricted scopes, and offer reliable scheduling with clear error emails (DB + skeptic).
- **Replication difficulty:** medium: easy to build, but two APIs must be monitored and Google's compliance process adds friction for everyone.
- **Market:** DB says **stable/growing**; Gemini in Workspace may absorb simple features (niche 120).

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $1,500 | 20 | 35 | $3,664 | $447 | 100 | 1,586 | 4 |
| Base | $1,000 | 8 | 15 | $1,610 | $2,007 | 180 | 851 | 2 |
| Optimistic | $700 | 4 | 8 | $937 | $8,566 | 413 | 481 | 1.5 |


**What has to be true for Base:** For Base to hold, the add-on needs 2 new paying users in its first selling month, growing to 12 a month, at $15/mo with 5% monthly churn and about $5 acquisition cost [all assumption]; that gives about $2,007 in month 36 and needs about 851 paying users for $10k/mo.

### Skeptic's main failure modes

- Verified examples are teams and declining; Google or the partner app ships a native connector; Coefficient/Supermetrics-type competitors.
- Restricted-scope security assessment, OAuth verification and API maintenance costs were left out of the thesis.
- **Better alternative named:** "Use non-restricted scopes only and target an app whose vendor has no native Sheets export; or prefer the Atlassian Forge route with 0% rev share." 

### Realistic owner hours and recurring tasks

Finance model: 4 / 2 / 1.5 h/week [assumption]. Skeptic: under 2 h/week "optimistic" because sync failures generate tickets. Recurring tasks: API breakage fixes, sync-error support, annual security assessment, OAuth renewals.

---

## 9. Chart/image rendering API for no-code automations

_DB opp_id 19; model `api_business`; niche: Chart/image rendering APIs for no-code automations._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 20 | 10 | 8 | 9 | 3 | 3 | 2 | -10 | **55** | medium | weakened |

Penalty reasons (DB): single verified example, volatile revenue -3; skeptic: single 9-yr-old incumbent at only $6k MRR; open-source free competitor (QuickChart); 12m figure inflated by annual prepayments

### The opportunity in one paragraph

**Customer:** no-code builders and SaaS products that need charts inside emails and PDFs. **Offer:** a URL-based chart/image API with Zapier and Make modules. **Price:** $19-89/mo (DB); the model uses $29 / $29 / $39 [assumption]. **Channel:** Zapier/Make app directories and SEO.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Image-Charts (id 567) | $3,979 last 30 days; MRR $6,009; $75,297 last 12 months; $548,636 all-time; months Jun-Nov 2026: $3,055 / $9,141 / $2,311 / $2,460 / $2,316 / $4,587; skeptic: Jan $18.7k and Apr $17k (annual renewals), Dec month-to-date $829; 48 subscriptions; domain rating 50; founded 2017; Free / $89/mo (yearly) / $224/mo (yearly) | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/startup/image-charts.md |
| QuickChart (competitor) | AGPL open source, free tier, $40/mo Pro, self-hostable | list price (skeptic web check) | 2026-12 | (no URL stored) |

**Evidence problems flagged by the skeptic:** one 9-year-old incumbent at only ~$6k MRR; the $75k/12-month figure is inflated by annual prepayments; no margin evidence; the "Google Image Charts gap" closed years ago.

### Reverse engineering (Phase 4)

- **Why customers buy:** charts in emails and PDFs need server-side rendering, and no-code tools cannot do it natively (niche 136).
- **Why they stay:** once a URL is embedded in an automation it keeps running; the skeptic calls it "B2B sticky"; the model assumes 3-5% monthly churn [assumption].
- **How competitors acquire customers:** SEO (Image-Charts has domain rating 50 built over 9 years) and integration directories.
- **Needs a human:** uptime and renderer upgrades, Zapier/Make integration maintenance, free-tier abuse (hot-linking, bandwidth), occasional support. **Can be automated:** rendering, billing.
- **Unsolved complaints:** the DB's "Google Image Charts deprecation left a gap" is out of date per the skeptic.
- **How an original, better product could win:** modern chart styles plus a bundled PDF/HTML-to-image service sold as a Make/Zapier-native add-on (DB + skeptic).
- **Replication difficulty:** low: a free, self-hostable open-source competitor already exists.
- **Market:** DB says **stable**; small and lumpy.

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $600 | 10 | 20 | $1,119 | $630 | 28 | 405 | 2 |
| Base | $400 | 6 | 11 | $621 | $1,265 | 53 | 404 | 1.5 |
| Optimistic | $300 | 4 | 7 | $429 | $4,051 | 120 | 294 | 1 |


**What has to be true for Base:** For Base to hold, the API must win about 1 paying customer a month, rising to only 3 a month, at $29/mo with 4% churn and no paid acquisition [all assumption]; that gives about $1,265 in month 36 and needs about 404 customers for $10k/mo, which the evidence business has not reached in 9 years (48 subscriptions).

### Skeptic's main failure modes

- Single small incumbent; open-source free competitor; lumpy annual revenue.
- New entrant needs Zapier/Make app approval and years of SEO; skeptic's realistic year-1 outcome is $200-1,000 MRR [assumption].
- **Better alternative named:** "Sell the renderer as a Make/Zapier-native add-on bundled with PDF/HTML-to-image, or skip; the Backup-SaaS-for-a-platform pattern (rank 25) has similar low-touch economics with clearer verified demand." 

### Realistic owner hours and recurring tasks

Finance model: 2 / 1.5 / 1 h/week [assumption] — the lowest of the eleven. The skeptic agrees it is "genuinely low-touch (uptime, rare support)". Recurring tasks: uptime monitoring, renderer and integration updates, abuse control.

---

## 10. Productized WordPress/WooCommerce maintenance for US small businesses

_DB opp_id 57; model `productized_service`; niche: Productized WordPress maintenance._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 14 | 13 | 9 | 10 | 2 | 4 | 3 | -12 | **55** | high | weakened |

Penalty reasons (DB): service/owner-on-call dependence -4; skeptic: Single example counted twice; owner time 3 h/wk in the only example; acquisition requires sales.

### The opportunity in one paragraph

**Customer:** US small businesses running WordPress or WooCommerce sites. **Offer:** a monthly care plan covering updates, backups, security and small fixes. **Price:** $99-299/mo per site (DB); the skeptic places the market's low end at $29-39/mo and WP Buffs at $79+, and the model uses $79 / $99 / $149 [assumption]. **Channel:** word of mouth and outreach.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| WordPress/WooCommerce maintenance business, anonymous (ids 75 and 562 are the **same** profile) | $5,351-5,400 last 30 days; MRR $3,200-3,247; $50,039 last 12 months; ~$130k all-time; months Jun-Nov 2026: $3,993 / $3,982 / $3,882 / $5,872 / $3,505 / $5,351; 20-23 clients; word of mouth; one person | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/security ; https://trustmrr.com/startup/anonymous-startup-28.md |
| Same business, margin and hours | 96% margin; ~12 h/month (~3 h/week) | founder_reported | 2026-12-15 | same |

**Evidence problems flagged by the skeptic:** the single example was counted twice (ids 75 and 562); its owner already works ~3 h/week, above the 2 h target; it was established in 2021 and only billed on Stripe since June 2024; the 12-month revenue includes one-off projects.

### Reverse engineering (Phase 4)

- **Why customers buy:** owners do not want to handle updates, backups and security themselves, and "agencies are unresponsive" (DB complaint, not review-verified).
- **Why they stay:** switching costs and trust; the example kept 20-23 clients [verified count]; the model assumes 2-4% monthly churn [assumption].
- **How competitors acquire customers:** word of mouth and referrals (example); outbound cold email, where the average reply rate is 3.43% [benchmark B].
- **Needs a human:** emergency fixes (hacked sites, broken updates), client emails, sales; this is the most human-dependent of the eleven. **Can be automated:** updates, backups, uptime monitoring (with tools like ManageWP/MainWP per skeptic).
- **Unsolved complaints:** unresponsive agencies (DB).
- **How an original, better product could win:** an SLA-backed response time with a contractor bench (DB), but a contractor cuts margin to 40-60% [assumption].
- **Replication difficulty:** very low; the market is crowded (niche 45 density high).
- **Market:** DB says **stable**. A UK SEO agency with 11 staff closed in 2026 as AI search shrank client budgets (id 146), a warning sign for web services generally.

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $500 | 13 | 24 | $1,861 | $888 | 22 | 195 | 5 |
| Base | $300 | 6 | 10 | $927 | $3,008 | 41 | 128 | 3 |
| Optimistic | $200 | 3 | 5 | $332 | $11,151 | 91 | 80 | 2 |


**What has to be true for Base:** For Base to hold, the owner must sign about 1 new client a month, growing to 2 a month, at $99/mo with 3% churn and a $200 acquisition cost in outreach time [all assumption]; that gives about $3,008 in month 36 and needs about 128 clients for $10k/mo — far more than the owner could service in under 2 h/week.

### Skeptic's main failure modes

- One example counted twice; owner time already 3 h/week; acquisition needs sales from Puerto Rico with no local network.
- On-call emergencies, liability for downtime/data loss, plugin licences, contractor costs, key-person risk.
- "Service work scales with clients; not low-involvement."
- **Better alternative named:** "Buy an existing WP maintenance client book (services sell ~1.2-1.5x profit) with a contractor attached, or avoid services given the 2 h/wk constraint." 

### Realistic owner hours and recurring tasks

Finance model: 5 / 3 / 2 h/week [assumption]; the real example runs at ~3 h/week for ~$3.2k MRR [founder_reported]. Hours grow with client count. Recurring tasks: emergencies, client emails, update failures, monthly reports, sales.

---

## Alternate. Backup SaaS for a growing no-code platform (Podio pattern)

_DB opp_id 77; model `b2b_automation`; niche: SaaS backup for vertical platforms (Podio etc.)._

### Score

| Profit /25 | Automation /25 | Willingness to pay /15 | Recurring /10 | Capital /10 | CAC /5 | Time to revenue /5 | Defensibility /5 | Penalty | **Total /100** | Confidence | Skeptic verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 19 | 10 | 9 | 9 | 4 | 3 | 3 | -10 | **54** | medium | weakened |

Penalty reasons (DB): host-platform dependence -5; custody of customer data/security -2; skeptic: single example; data-custody security burden

### The opportunity in one paragraph

**Customer:** teams on a growing no-code/work platform (the DB suggests Airtable/monday-type platforms). **Offer:** scheduled backups and restore for that one platform. **Price:** $10-50/mo (DB); the model uses $15 / $25 / $39 [assumption]. **Channel:** the host platform's marketplace or integration directory. This is the **alternate**: it scores 54, tied for 11th, and was promoted by a skeptic reviewer because it has direct verified evidence.

### Evidence

| Business | Figures | Evidence type | Date | Source |
|---|---|---|---|---|
| Cloud Backup for Podio (id 74) | $1,900 last 30 days; MRR $2,300; $366k all-time | verified (TrustMRR) | 2026-12-15 | https://trustmrr.com/category/security |

**Evidence problems flagged by the skeptic:** a single example with modest MRR, sitting on a declining host platform (niche 44 trend: declining).

### Reverse engineering (Phase 4)

- **Why customers buy:** fear of data loss on a platform with weak native restore; the skeptic describes a "data-insurance churn profile".
- **Why they stay:** insurance-style products are rarely cancelled once set up; the model assumes 2-4% monthly churn [assumption]. $366k lifetime revenue from a small MRR suggests many years of retained customers [inference from verified figures].
- **How competitors acquire customers:** marketplace intent traffic (people searching for "backup" inside the platform's directory).
- **Needs a human:** host API changes; security obligations (encryption, breach liability, SOC 2 questions from larger buyers). **Can be automated:** the backups themselves, billing, onboarding.
- **Unsolved complaints:** none recorded in the DB ("-").
- **How an original, better product could win:** choose a growing platform that has weak native restore and no strong backup app yet (skeptic). Not recorded: a specific platform.
- **Replication difficulty:** medium; simple to build per platform, but larger platforms are already covered by Rewind/BackHub-type vendors.
- **Market:** niche 44 says **declining** (for Podio); the opportunity record says **stable**; the target must be a growing platform.

### Financial snapshot

| Scenario | Startup cost | First profitable month | Cash payback month | Max cash needed | Net profit in month 36 | Customers at month 36 | Customers needed for $10k/mo profit | Owner h/wk |
|---|---|---|---|---|---|---|---|---|
| Conservative | $1,200 | 13 | 25 | $2,035 | $704 | 75 | 919 | 3 |
| Base | $800 | 5 | 11 | $1,080 | $3,662 | 185 | 498 | 2 |
| Optimistic | $500 | 3 | 6 | $660 | $13,956 | 428 | 308 | 1 |


**What has to be true for Base:** For Base to hold, the app must win 2 paying teams in its first selling month, growing to 10 a month, at $25/mo with 3% churn and no paid acquisition [all assumption]; that gives about $3,662 in month 36 and needs about 498 customers for $10k/mo.

### Skeptic's main failure modes

- Single example; holding customers' data creates security and breach liability.
- Host platform may ship native backup or change API limits/terms.
- **Better alternative named:** none (the skeptic's `better_alternative` field is empty); this pattern was itself named as the better alternative to the chart API.

### Realistic owner hours and recurring tasks

Finance model: 3 / 2 / 1 h/week [assumption]. Recurring tasks: monitoring backup jobs, adapting to host API changes, security updates, occasional restore requests.

---

## Comparison of all 11

| Rank | Opportunity | Total | Penalty | Best evidence | Base: first profitable month | Base: cash payback month | Base: month-36 profit | Base: customers for $10k/mo | Base startup cost | Base owner h/wk | Main risk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Immigration language-test prep | 60 | -12 | 1 verified (falling) | 13 | 22 | $450 | 2,538 | $1,500 | 3 | Copycat apps + short lifetimes |
| 2 | Certification exam-prep course | 59 | -12 | 2 verified + 1 outlier | 3 | 7 | $3,565 | 111 | $2,000 | 2 | No niche chosen; paid acquisition |
| 3 | Atlassian Forge app | 58 | -12 | founder (2020) + broker title | 5 | 10 | $5,113 | 241 | $600 | 2 | Atlassian ships it; slow ramp |
| 4 | Shopify ops app | 56 | -13 | 1 verified + 1 broker | 6 | 11 | $4,498 | 980 | $800 | 3 | Saturation; Shopify sherlocking |
| 5 | Niche trade directory + job board | 56 | -11 | 3 verified (old survivors) | 6 | 10 | $2,470 | 220 | $500 | 3 | Two-sided cold start |
| 6 | UK gas/EICR certificate app | 55 | -18 | analogue only (verified) | 18 | 25 | $2,181 | 603 | $2,500 | 3 | Crowded cheap incumbents; build cost |
| 7 | AI patent-drawing generator | 55 | -10 | 1 verified (stale key) | 10 | 17 | $1,517 | 488 | $900 | 3 | AI commoditisation; funded rival |
| 8 | Google Workspace add-on | 55 | -13 | 2 verified (teams, falling) | 8 | 15 | $2,007 | 851 | $1,000 | 2 | Google compliance; native connectors |
| 9 | Chart/image rendering API | 55 | -10 | 1 verified (tiny, lumpy) | 6 | 11 | $1,265 | 404 | $400 | 1.5 | Free open-source rival; tiny market |
| 10 | WordPress maintenance service | 55 | -12 | 1 verified (double-counted) | 6 | 10 | $3,008 | 128 | $300 | 3 | Hours grow with clients; sales |
| Alt. | Backup SaaS for a no-code platform (alternate) | 54 | -10 | 1 verified (declining host) | 5 | 11 | $3,662 | 498 | $800 | 2 | Data-custody liability; host risk |

**What the comparison shows (from the figures above, not new data):**
- In the Base case **none of the 11 reaches $10k/mo net profit by month 36**; the highest Base month-36 profit is the Atlassian app (~$5,113), then the Shopify sub-niche app (~$4,498) and the backup SaaS (~$3,662). The language-test app, despite the top score, earns only ~$450 in month 36 in Base because of 40% monthly churn.
- Only the exam-prep course (month 3) and the Atlassian app and backup SaaS (month 5) turn profitable within five months in Base (four more reach it in month 6); the UK gas/EICR app needs 18 months.
- Base startup costs above the $1,000 validation budget: language-test prep ($1,500), exam-prep ($2,000), UK gas/EICR ($2,500).
- Base owner hours of 2 h/week or less: exam-prep, Atlassian, Workspace add-on, chart API (1.5) and backup SaaS. All are assumptions.
- Model-type medians in `analysis/model_evidence.csv` (collected records, survivorship-biased, mixed evidence types) for context: digital_product median $12,129/mo across 24 records; micro_saas $11,100 (124); shopify_app $20,000 (20, only 3 verified); niche_directory $3,300 (20); api_business $28,000 (17); productized_service $12,164 (56); b2b_automation $4,532 (7). These describe businesses that got listed, not new entrants.

## Eliminated opportunities and why

All opportunities with `skeptic_verdict = 'eliminated'` (16). Reason = the skeptic's one-line `extra_penalty_reason`.

| Score | Opportunity | Why it was eliminated |
|---|---|---|
| 51 | OSHA 300/300A/301 injury-log SaaS for small US contractors (SEO) | No direct revenue evidence, free government alternative, low seasonal price ceiling, authority-dominated SEO, deregulation risk. |
| 51 | Contact-form backend API for static/Jamstack sites | single outlier with distribution moat; 15+ cheap competitors; abuse/deliverability workload incompatible with <2h/week |
| 48 | Backflow test report app with utility-form auto-fill | analogue-only evidence; utility portal mandates erode the need; per-jurisdiction maintenance; cheap incumbents |
| 48 | DOT driver-qualification-file SaaS for 1-20 truck fleets | no direct evidence (cited records are wrong niche/old); incumbents priced 50-80% below proposed price; phone-support culture |
| 48 | ANAB-accredited Spanish food-handler card course (US) | evidence from a different regulatory market and declining; accreditation cost exceeds budget; $7.49 incumbents in Spanish |
| 47 | Live khutbah/lecture translation for mosques (Glossa pattern) | small TAM; free competitors already ship the differentiator; stale evidence; AI commoditisation |
| 47 | Country-specific SMB cold-calling lead database | mostly non-recurring revenue; personal-data and telemarketing-law exposure; data-licensing/ethics; analogue declining |
| 46 | Website uptime/SSL/cron monitoring for agencies | Only evidence is a founder-reported 8-year outlier with distribution advantages plus a shutdown; free/open-source tiers saturate the market; no realistic path to first 100 customers. |
| 46 | Online certified-mail/letter sending for US small businesses | Evidence is a UK business with no margin data; US unit economics ~$1-3/letter after API+USPS fees; crowded SEO; non-recurring; deadline liability. |
| 45 | HACCP digital food-safety logs for independent restaurants | Stale (2022) snippet evidence of a funded 22-person team; revenue not profit; crowded at $0-29; onboarding/churn make <2h/wk non-credible. |
| 45 | Self-serve booking SaaS for therapists/psychologists | Sole example is a 6-year-old generalist tool with flat revenue; HIPAA/BAA obligations; crowded by EHRs bundling booking; no free channel. |
| 45 | Short-term-rental compliance/permit tracker for hosts | No direct evidence (analogues are SDE-based STR PMS listings); PMS-integrated competitors and government portals cover reminders; per-city rule upkeep is manual and liability-bearing. |
| 44 | EPA 608 HVAC technician certification prep | No direct evidence; a certifying body gives course+proctored exam free; 12+ apps and free guides; one-off low price; differentiator not achievable without EPA approval. |
| 43 | eBay/marketplace sold-price data API for resellers | no permitted data access path; depends on violating marketplace terms; demonstrated platform-cutoff failure (ZonTracker) |
| 43 | Hardware-companion / tool utility app (ASO intent) | Top example is a paid-ads outlier at 33% margin; second is declining; third is a different niche; Apple 4.3(b) crackdown; deceptive-paywall ethics risk. |
| 41 | Acquire a profitable micro-SaaS ($5-15k/mo profit) with cash or interest-free earn-out | Capital required is 150-700x the validation budget; interest-free financing for small deals is rare; cited targets have high support loads or owner-entered profit. |

Several eliminated ideas scored close to the survivors (51 vs 54-60). They were removed because a specific fatal flaw was found (no permitted data access, free government alternative, accreditation cost, HIPAA, capital 150-700x the budget), not because of their score.

## Bottom 10 by score (survivorship control)

These lost because the evidence shows the typical operator does poorly, the channel is controlled by a platform that has already cut people off, or AI has flooded the category. None was individually skeptic-reviewed; each carries a provisional -10 (the median skeptic penalty).

| Score | Opportunity | Why it loses (DB thesis and penalty reasons) |
|---|---|---|
| -3 | General Shopify dropshipping store | Losses are common (survivorship control); paid-ads and platform dependence; deceptive-practice risk (shipping times, fake scarcity). Failure records: $800 lost over five months of ads, $1,500 of ads with no sales. |
| 5 | Amazon-affiliate product review site (new build) | Many failures after Google updates (HouseFresh-style independents crushed); Google dependence and a declining category. |
| 6 | AI programmatic SEO page farm | Examples earn only $156-265/mo; Google dependence, declining, and a scaled-content spam grey area. |
| 11 | Low-content KDP books (journals/puzzles) | A 100-book portfolio earns $102/mo; Amazon dependence and an AI-generated content flood. |
| 11 | AI microstock images | Microstock income collapsing; declining market and platform dependence. |
| 13 | Faceless AI documentary YouTube channel | Broker listings show $10-40k/mo channels, but YouTube terminated templated AI channels and new channels take months; YouTube dependence and inauthentic-content policy. |
| 13 | Print-on-demand on Etsy | Etsy policy tightening and low margins; platform dependence and decline. |
| 14 | Generic ChatGPT-wrapper consumer app | Big ChatGPT wrappers failed as the official ChatGPT app improved; AI commoditisation and LLM-vendor dependence. |
| 16 | Buy an aged content/affiliate site on Flippa | Sites sell ~2-2.6x profit but traffic can be fake or decay after Google updates; due-diligence fraud risk (bot traffic). |
| 16 | Amazon FBA private-label consumables | Brokers show profitable brands, but inventory capital is needed and aggregators failed; Amazon dependence. |

Failure records behind these (from `v_businesses`, status failed/shut_down): Thrasio (Chapter 11, Feb 2024) and Benitago (bankruptcy, Aug 2023) for FBA aggregation (https://www.cnbc.com/2024/02/28/top-amazon-aggregator-thrasio-files-for-bankruptcy.html); Retro Dodo (~85% revenue cut by Google updates [founder_reported], https://retrododo.com/google-is-killing-retro-dodo/), GGRecon (https://medium.com/@thelloydcoombes/how-google-took-my-job-and-how-yours-could-be-next-23f2c47d611a), FinMasters (https://finmasters.com/an-update-on-our-newest-media-brand-18-months-and-289000-later/) and Giant Freakin' Robot (https://hellopartner.com/news-outlet-giant-freakin-robot-shuts-down-amidst-google-troubles/) for affiliate/content sites; a Flippa-bought site with ~80% bot traffic (https://www.indiehackers.com/post/avoid-costly-domain-purchases-by-checking-bot-traffic-first-15660b2b74); 16 AI "faceless" YouTube channels terminated in Jan 2026 (https://www.ibtimes.co.uk/youtube-cracks-down-ai-generated-content-1800213); Etsy POD sellers hit by handmade-policy tightening (https://mywifequitherjob.com/?p=91150); Genie and Ask AI ChatGPT-wrapper apps losing revenue after the official ChatGPT app [third_party_est] (https://appfigures.com/resources/insights/20231020?f=2); dropshipping losses of $800 and $1,500 (https://community.shopify.com/t/why-am-i-not-getting-sales-despite-spending-1500-on-ads/286690).

## Data gaps

- No opportunity has more than one verified, same-niche, new-entrant-like example; most rest on one survivor.
- Margins are owner-entered on TrustMRR for every verified example that shows a margin; no verified profit figure exists for any of the 11.
- Customer-complaint data (review mining) exists only for Shopify apps (niche 123); for the other ten the "unsolved complaints" are DB hypotheses.
- Acquisition channels of the best examples are unknown (Tree Nerd) or contradict the DB (FreeTCF).
- Competitor prices quoted by skeptics from web checks have no stored URLs.
- Finance inputs (new customers per month, churn, CAC) are assumptions; none is measured for a new entrant in these niches.
