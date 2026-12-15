# Automation architecture

How the three recommended businesses could run at **under about 2 h/week once stable**, which tasks stay human, and what that costs.
Design only. Nothing is built, and no tools or subscriptions are purchased without approval.

## Principles

1. **Let the platform do billing and distribution.** Atlassian and Shopify handle billing, tax collection on platform sales, discovery and trials. The exam course uses Stripe Checkout, plus a merchant-of-record such as Paddle or Lemon Squeezy if international VAT becomes a burden (fee 5% + $0.50, per BENCHMARKS).
2. **Self-serve only.** No sales calls, no onboarding calls, no custom work. Anything that needs a call is redesigned or declined.
3. **Every recurring human task has a trigger, a template and a time box.** Anything without a trigger is a sign the business needs the owner too much.
4. **Fail loudly, not silently.** Monitoring pages the owner only when a customer-facing function is broken.
5. **AI handles first-line work. A human signs off anything with legal, financial or reputational risk.**

## Shared operating stack (one for the whole portfolio)

| Layer | Choice (examples, not purchased) | Est. monthly cost | Notes |
|---|---|---|---|
| Code and deploys | GitHub repository plus CI. AI coding agents make changes; the owner approves pull requests. | $0 | One repository per product |
| Hosting | Atlassian Forge (free tier), Shopify app on a small serverless host (e.g. Cloudflare Workers / Fly.io), static course site | $0–30 | Forge apps run on Atlassian infrastructure |
| Payments | Platform billing (Atlassian, Shopify); Stripe Checkout (course) | % of revenue | Stripe supports PR-based US businesses (BENCHMARKS, grade A) |
| Support inbox | One shared help desk with AI-drafted replies and saved answers | $0–20 | Owner reviews drafts in one weekly batch |
| Monitoring | Uptime checks, error tracking, failed-job alerts | $0–15 | Free tiers at this scale |
| Docs/FAQ | Static help centre generated from support tickets | $0 | Each repeated question gets one FAQ page |
| Analytics | Platform partner dashboards plus privacy-friendly site analytics | $0–10 | |
| Bookkeeping | Bank and Stripe feeds into accounting software, monthly export to a PR CPA | $0–30 | Required for Act 60 / IRS |

## Business 1: exam-prep course

```
Search ad / organic page → landing page → Stripe Checkout → email with course access (LMS or static site with login)
        ↑                                                     ↓
 monthly ads check (owner, 15 min)                   automated drip: study plan, practice tests, reminders
                                                              ↓
                                          learner questions → AI draft from course content → subject expert answers edge cases
```

| Task | Automated? | Who / how often |
|---|---|---|
| Checkout, access, receipts, refunds within policy | Yes | Stripe plus the LMS |
| Study reminders, practice-test scoring, progress emails | Yes | Drip automation |
| Learner content questions | Partly | AI draft from the course text; subject expert reviews unusual ones, about 30 min/wk |
| Updates when the exam blueprint changes | **No** | Subject expert, about 1–2 days a year when the licensing body publishes changes |
| Ad bids, search terms, budget caps | Partly | Automated rules with a hard daily cap; owner reviews 15 min/wk |
| Content-accuracy disputes, chargebacks | **No** | Owner, rare |
| **Owner total, steady state** | | **~1–2 h/wk** (subject-expert time is paid from revenue share) |

## Business 2: Atlassian Forge app

```
Marketplace listing (search) → free trial (Atlassian billing) → Forge app on Atlassian infrastructure
              ↓                                             ↓
   reviews/ratings → AI-drafted replies (owner approves)    errors → alerting → AI agent opens a PR → owner approves
                                                            ↓
                          support portal (required by Marketplace) → AI first response + FAQ
```

| Task | Automated? | Who / how often |
|---|---|---|
| Billing, licensing, trials, invoices, tax on Marketplace sales | Yes | Atlassian |
| Discovery | Yes | Marketplace search and listing optimisation (one-off work, then quarterly) |
| Support tickets | Partly | AI first response; owner batch-reviews about 30–45 min/wk |
| Forge/API deprecations, security patches | Partly | Dependency bots and an AI agent draft the fix; owner approves, about 1 h/month |
| Marketplace security/privacy requirements (EULA, privacy, SLAs) | **No** (one-off), then yearly review | Owner |
| Enterprise security questionnaires | **No** | Owner, rare; answered from a reusable security document |
| **Owner total, steady state** | | **~1.5–2 h/wk** |

## Business 3: Shopify operational app

```
App Store search → install → Shopify billing (trial → paid) → app backend (serverless) + Shopify webhooks/APIs
        ↓                                ↓
 reviews → AI-drafted reply      quarterly Shopify API version → AI agent upgrade PR → owner approves
                                         ↓
                    in-app help + FAQ → help desk (AI first response) → owner batch review
```

| Task | Automated? | Who / how often |
|---|---|---|
| Billing, trials, plan changes | Yes | Shopify Billing API |
| Onboarding | Yes | In-app setup wizard; no calls offered |
| Support | Partly | AI first response from docs. **Biggest risk:** Mergify's seller reports up to 20 h/wk. Mitigations: narrow scope, previews and undo for every bulk action, a strict FAQ-first policy. |
| Billing disputes and 1–3★ reviews | **No** | Owner, about 15 min/wk |
| Quarterly API version upgrades, "Built for Shopify" requirements | Partly | AI agent drafts, owner approves, about 2 h/quarter |
| **Owner total, steady state** | | **~2–3 h/wk** (above target unless support stays narrow) |

## What cannot be automated (all three)

- Choosing what to build, and the go/kill decisions.
- Legal and financial sign-off: terms, privacy policies, refunds outside policy, tax filings.
- Replies to angry customers and public reviews, where reputation is at stake.
- Responding to platform policy changes.
- **Building and the first 6–12 months**, which need far more than 2 h/week: plausibly 5–10 h/week per active product, mostly supervising AI coding agents.

## Risk controls

- **Spend caps:** hard daily caps in the ad accounts, a monthly cloud budget alert, no auto-renewing paid tools without approval.
- **Data:** least-privilege API scopes, no storage of merchant/Jira content unless the feature needs it, encryption at rest, deletion when a customer uninstalls.
- **Single-platform risk:** each product depends on one platform owner. A portfolio across Atlassian, Shopify and direct web sales reduces any single point of failure.
