# Validation plan: three low-cost experiments

**Status: the owner said to start on 2026-12-18. The free phase (weeks 1–3, $0) is under way. Before any money is spent or any account is opened, the owner confirms again at the week-3 decision point.**

**Revised order (stage-gated).**
1. **Weeks 1–3:** desk research and interviews for A, B and C, all at $0.
2. **After that:** money goes only to ideas that pass their week-3 rules.
3. **Exam prep (A) runs first**, because pre-orders give the fastest signal of whether people will pay.

Expected spend: $450–600. The ceiling stays at $950.

**Progress files:** `validation/` (research outputs and the interview kit).
**Total cash ceiling: $950** (inside the $500–1,000 budget), about 10 weeks, run in parallel.
Each test produces first-party evidence and has thresholds fixed *before* it starts, so the decision is mechanical.

| Experiment | Cash | Owner time | Decision date |
|---|---|---|---|
| A. Exam-prep demand test | $450 | ~10 h total | Week 4 (pick exam), Week 8 (go/kill) |
| B. Atlassian app problem and beta test | $150 | ~12 h total (+ AI-agent build time) | Week 10 |
| C. Shopify app problem and beta test | $150 | ~12 h total (+ AI-agent build time) | Week 10 |
| Contingency (domains, a second ad test, or an alternate D) | $200 | — | owner approval each |

Accounts needed (free, in the owner's name, owner approval required): Google Ads, Stripe, domain registrar, Atlassian developer account, Shopify Partner account. No subscriptions.

---

## A. Exam-prep course for a compulsory certification

**Hypothesis.** A specific mandatory licence/certification exam exists with ≥10k candidates a year, weak or dated prep products,
and candidates who will pay $99–199 one-time for an original, better course.

**Week 1–2: choose the exam (desk research, $0).**
1. Build a shortlist of 15 candidate exams from the niches table (`NICHES.csv`) and public licensing-board data:
   trade, food-safety, pesticide, arborist, HVAC, real-estate, notary, CDL endorsements, language tests for immigration/citizenship.
2. Score each:
   - legal compulsion
   - annual candidates (official statistics)
   - pass rate (a lower rate means higher demand for prep)
   - number and quality of existing prep products (app-store and course-platform review counts and ratings)
   - price ceiling
   - whether exam content is public (outlines/blueprints) so original material can be written legally
3. **Exclude:** exams where a free official course exists (the skeptics found that for EPA 608 via SkillCat), TCF Canada (8+ apps already), and anything requiring accreditation that costs more than the budget (e.g. ANAB food-handler).
4. Recruit one certified practitioner as subject expert on revenue share (no upfront fee). Post in the exam's professional community.

**Week 3–6: smoke test ($450).** $50 for a domain plus a landing page (static, free hosting). $400 for Google Search ads on high-intent exam terms.
- The landing page shows the course outline, a sample of 10 original practice questions, and a price.
- The call to action is **"Pre-order at launch price, fully refundable"** via Stripe Checkout. If pre-orders are rejected as too aggressive, use an email waitlist with a stated price.
- No claims of guaranteed passes. No use of real exam questions.

**Thresholds (fixed now):**
| Metric | Kill | Continue |
|---|---|---|
| Search ad CTR | < 2% | ≥ 3% |
| Cost per landing-page visit | > $3 | ≤ $1.50 |
| Visit → email or pre-order | < 3% | ≥ 8% |
| **Paid pre-orders** at full price in 3 weeks | **0–1** | **≥ 5** |
| Implied CAC (ad spend ÷ pre-orders) | > 50% of price | ≤ 30% of price |

**If it continues:** the subject expert writes the course (revenue share). It launches as a one-time web course (Stripe) with an upsell for retake access. Run the Base model in `FINANCIAL_MODELS.xlsx` with the measured CAC and conversion before any further spend.

---

## B. Atlassian Forge app

**Hypothesis.** A Jira/Confluence gap exists that admins at small and mid-size teams will pay $1–5 per user per month to fill. Marketplace search delivers installs without paid acquisition.

**Week 1–3: find the gap ($0).**
1. Mine public Atlassian sources:
   - the Atlassian Community
   - long-open, highly-voted feature requests (JRACLOUD/CONFCLOUD issue trackers)
   - Marketplace search results for the candidate problem: count apps, ratings and install counts, and check 1–3★ reviews for unsolved complaints
2. Prefer gaps left by Server/Data Center apps that were retired or never moved to Cloud (skeptic suggestion), and compliance/export needs where buyers pay more.
3. Run 8–10 problem interviews with Jira admins (Community, LinkedIn, Reddit r/jira). Script: current workaround, cost of the problem, what they would pay. No pitching.

**Kill at week 3** if fewer than 5 of 10 admins describe the problem unprompted as recurring and costly, or if 4 or more maintained apps already solve it well (≥ 3.5★).

**Week 4–10: build and beta ($150).**
- AI coding agents build a minimal Forge app under owner supervision. Forge hosting is free at this scale; the $150 covers a domain, privacy-policy and terms templates, and a support inbox.
- List it as a free beta with paid tiers announced. Ask beta users for reviews.

| Metric (by week 10) | Kill | Continue |
|---|---|---|
| Beta installs from organic marketplace search | < 10 | ≥ 30 |
| Active after 30 days | < 30% | ≥ 50% |
| Admins who agree to a paid plan or sign a letter of intent | 0 | ≥ 3 |
| Support time | > 3 h/wk | ≤ 1.5 h/wk |

---

## C. Shopify app for an under-served operational niche

**Hypothesis.** A Shopify operational niche with **fewer than 5 serious apps** and higher willingness to pay than bulk price editing exists. Candidates are B2B/wholesale workflows, compliance labels, and market-specific tax or shipping documents. Merchants will pay $15–49 a month, and App Store search delivers installs.

**Week 1–3: find the gap ($0).**
1. Map the App Store category:
   - count apps
   - review counts and ratings for each
   - pricing
   - 1–3★ review themes (support, billing, missing features)
2. Mine the Shopify Community for unanswered requests in the candidate niche.
3. Run 8–10 merchant interviews (Shopify Community, r/shopify, merchant Facebook groups).

**Kill at week 3** if the niche has 5 or more apps with more than 100 reviews at ≥ 4.5★, if Shopify has announced native support, or if fewer than half of interviewees pay for any workaround today.

**Week 4–10: build and beta ($150).**
- AI coding agents build a Shopify Partner development app. Shopify billing API, 7-day free trial.
- Only the features that reach the "Built for Shopify" quality bar.

| Metric (by week 10) | Kill | Continue |
|---|---|---|
| Installs from App Store search | < 15 | ≥ 40 |
| Trial → paid | < 5% | ≥ 15% |
| Paying merchants | 0–1 | ≥ 5 |
| Support time | > 3 h/wk | ≤ 1.5 h/wk |

---

## Alternate D (only if A, B or C is killed early)

**Backup SaaS for a growing no-code platform.**
- **Hypothesis:** a growing platform with an app marketplace and weak native restore has no strong backup app, and its users will pay $15–39 a month.
- **Test:** count backup apps in that platform's marketplace, interview 8 admins, and launch a waitlist page ($100 contingency).
- **Security bar before any customer data is stored:** encryption at rest, least-privilege API scopes, and a written incident plan.

## After validation

1. Re-score every tested opportunity using **your** measured CAC, conversion and support hours. The rubric and scripts are in this repository.
2. Update the Base case in `FINANCIAL_MODELS.xlsx` (blue input cells).
3. Present a go/no-go for each: build scope, monthly cost cap, and the owner hours expected in months 1–12 versus once stable.
4. Owner approves before any further spend.
