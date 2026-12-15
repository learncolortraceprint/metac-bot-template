"""Author analysis/finance_inputs.json: finalist inputs (Conservative, Base, Optimistic) with sources.

Sources: skeptic reviews (analysis/skeptic_verdicts.json fin_inputs), BENCHMARKS.md, TrustMRR/Flippa evidence in the DB.
'ASSUMPTION' marks our own estimate. Conservative cases are deliberately near the base rates in BENCHMARKS.md
(median indie SaaS ~$145 MRR; only ~6% reach $10k MRR), Base follows skeptic inputs, Optimistic follows the evidence examples.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "BENCHMARKS.md"
GEN = {
    "fee_pct": "Stripe ~2.9%+$0.30 ≈ 4% of revenue on web checkout (BENCHMARKS fees table); app-store/platform shares noted per finalist.",
    "gross_margin": "Hosting/API/LLM/content costs. ASSUMPTION calibrated to TrustMRR owner-entered margins (often 85-95%, owner-entered, so discounted).",
    "churn": "Recurly B2B ~3.5%/mo; ChartMogul B2B NRR 82%, B2C 49%; AI <$50/mo GRR 23%/yr ({}). Per-finalist values from skeptic review.".format(B),
    "new_per_month": "ASSUMPTION for a brand-new entrant with no domain authority (skeptic review inputs); only ~1.74% of new pages reach Google top 10 within a year (Ahrefs via {}).".format(B),
    "new_growth": "ASSUMPTION: ramp from first-month volume toward the ceiling.",
    "new_cap": "ASSUMPTION: plausible long-run monthly new customers from the channel for a solo operator; Optimistic approaches the cited evidence business.",
    "cac": "Google Ads 2026 avg CPC $5.42 / cost per lead $66.69 ({}); marketplace search ≈ $0 cash. Skeptic inputs.".format(B),
    "fixed_opex": "Hosting, email, tools, developer accounts. ASSUMPTION from skeptic review.",
    "startup_cost": "MVP + validation spend; Conservative includes paying a contractor or subject expert. ASSUMPTION from skeptic review.",
    "launch_lag": "Months of build/validation before first sale. ASSUMPTION.",
    "owner_hours": "Recurring human tasks listed in TOP_10_DEEP_ANALYSIS.md; seller-stated hours in evidence where available.",
}
def P(v, src=None, key=None):
    return {"v": v, "src": src or GEN.get(key, "")}

def fin(sheet, name, desc, price, price_src, gm, fee, fee_src, churn, churn_src, new, growth, cap, cac, cac_src, fixed, startup, lag, hours, hours_src):
    return dict(sheet=sheet, name=name, description=desc, params=dict(
        price=P(price, price_src), gross_margin=P(gm, key="gross_margin"), fee_pct=P(fee, fee_src or GEN["fee_pct"]),
        churn=P(churn, churn_src or GEN["churn"]), new_per_month=P(new, key="new_per_month"), new_growth=P(growth, key="new_growth"),
        new_cap=P(cap, key="new_cap"), cac=P(cac, cac_src or GEN["cac"]), fixed_opex=P(fixed, key="fixed_opex"),
        startup_cost=P(startup, key="startup_cost"), launch_lag=P(lag, key="launch_lag"), owner_hours=P(hours, hours_src or GEN["owner_hours"])))

F = [
 fin("F1 Lang-test prep", "Immigration language-test prep (TCF/TEF Canada, CELPIP)",
     "Subscription web/mobile practice app; AI-scored speaking/writing. Evidence: FreeTCF (TrustMRR verified ~$20k/30d, declining; app-store sold).",
     [15, 20, 25], "FreeTCF $19.99/mo; TCF Exam Hero CAD 14.99/mo (skeptic_A web check).", [0.80, 0.85, 0.88],
     [0.15, 0.15, 0.04], "15% App Store/Play small-business rate (Cons/Base); Optimistic sells on the web via Stripe ~4%.",
     [0.50, 0.40, 0.30], "Exam-driven lifetimes of 2-3 months (skeptic_A ASSUMPTION); RevenueCat AI monthly-plan 12-mo retention 6.1%.",
     [2, 5, 8], [0.15, 0.30, 0.35], [30, 60, 150], [40, 25, 15], "Apple Search Ads ASSUMPTION $15-40/sub (skeptic_A; no niche data).",
     [200, 150, 150], [2500, 1500, 1000], [3, 2, 2], [4, 3, 2], "Content refresh when exam formats change; support; app updates."),
 fin("F2 Exam-prep course", "Exam-prep course for a compulsory certification with weak incumbents (Tree Nerd pattern)",
     "One-time web course for a licence/certification exam. Evidence: Tree Nerd Academy (verified ~$40k/30d, $307k/12mo, one outlier); Spanish food-handler course (verified, declining).",
     [99, 149, 199], "Tree Nerd $60/$199/$229 one-time (TrustMRR).", [0.90, 0.92, 0.95],
     [0.04, 0.04, 0.04], None, [1.0, 1.0, 1.0], "One-time purchase: churn = 100% (each sale is a new customer). Upsells ignored.",
     [2, 3, 5], [0.20, 0.35, 0.40], [15, 40, 120], [60, 40, 25], "Paid search CPC ~$5.42, 10-20% landing-to-sale on high-intent exam terms (skeptic_A ASSUMPTION).",
     [100, 80, 80], [4000, 2000, 1000], [3, 2, 2], [3, 2, 1.5], "Answer learner questions, refresh when exam blueprint changes, ad account checks. SME on revenue share."),
 fin("F3 Atlassian app", "Atlassian Forge app filling a Jira/Confluence gap",
     "Per-user tiered app sold and billed by Atlassian Marketplace. Evidence: Agile Docs (founder-reported $4.1k MRR, 2020), $25k-MRR Atlassian app sold via FE International (title only).",
     [30, 45, 60], "Average paying install $30-60/mo from Atlassian per-user tiers (skeptic_A ASSUMPTION).", [0.90, 0.93, 0.95],
     [0.16, 0.0, 0.0], "Atlassian: 0% revenue share on first $1M lifetime Forge revenue (2026 terms, agent_platforms); Conservative assumes the standard 16% share applies.",
     [0.03, 0.025, 0.02], "B2B 2-3%/mo (Recurly B2B 3.5%; skeptic_A).",
     [1, 1, 2], [0.05, 0.10, 0.12], [4, 8, 15], [20, 0, 0], "Marketplace search ≈ $0; Conservative adds marketplace promo spend.",
     [100, 60, 50], [1000, 600, 300], [4, 3, 2], [3, 2, 1.5], "Marketplace support tickets, Atlassian API/Forge platform changes, security questionnaires."),
 fin("F4 Shopify app", "Shopify ops app in a narrow, under-served sub-niche",
     "Utility app sold through the Shopify App Store. Evidence: Rubix Bulk Price Editor (verified ~$5k/30d), Mergify (Flippa, $12.1k/mo profit, seller says <20 h/wk support).",
     [9.99, 12, 19], "Rubix $7.99-11.99; Hyper $9.99 (skeptic_A).", [0.85, 0.88, 0.90],
     [0.0, 0.0, 0.0], "Shopify App Store: 0% revenue share on first $1M lifetime (BENCHMARKS).",
     [0.07, 0.05, 0.04], "Mergify 4%/mo churn (Flippa listing); higher for a new app (skeptic_A).",
     [2, 3, 5], [0.15, 0.25, 0.25], [15, 30, 60], [10, 5, 3], "Organic App Store search ~$0; App Store ads ~$10/install-to-paid (Mergify listing).",
     [150, 100, 80], [1500, 800, 300], [3, 2, 2], [5, 3, 2], "Support tickets and 1-3 star reviews (billing disputes), Shopify API version upgrades."),
 fin("F5 Trade directory", "Niche B2B trade directory + job board (property-preservation pattern)",
     "Paid listings and job posts in one trade. Evidence: Property Vendors (verified, ~$2.9k/mo over 12 months after 8 years).",
     [49, 59, 79], "Average revenue per paying advertiser/poster per month (skeptic_A ASSUMPTION from $49-99 posts, $29/mo featured).", [0.90, 0.90, 0.92],
     [0.04, 0.04, 0.04], None, [0.12, 0.10, 0.08], "SMB trade listing subscriptions 8-12%/mo (skeptic_A ASSUMPTION).",
     [1, 1, 2], [0.10, 0.15, 0.15], [3, 6, 12], [80, 50, 30], "Cash + outreach-time equivalent per paying customer (skeptic_A ASSUMPTION).",
     [80, 50, 50], [800, 500, 300], [4, 3, 2], [5, 3, 2], "Moderating listings, data upkeep, early outreach; cold-start content seeding."),
 fin("F6 UK gas-EICR app", "UK gas safety & EICR certificate app for sole-trader engineers",
     "Mobile/web certificate app. Evidence: FireCert (verified ~$5.5k MRR, 46 subs at ~£79-129, different trade).",
     [20, 25, 32], "Gas Engineer Software £18-32/mo, Tradecert £18, TestFast £15 (skeptic_A web check).", [0.85, 0.87, 0.90],
     [0.04, 0.04, 0.04], None, [0.05, 0.04, 0.03], "B2B sole traders 3-5%/mo (skeptic_A).",
     [1, 1, 2], [0.15, 0.20, 0.25], [6, 10, 20], [150, 100, 80], "Google Ads, CPC ~$5, 3-5% trial-to-paid (skeptic_A ASSUMPTION).",
     [150, 100, 100], [5000, 2500, 1000], [4, 3, 2], [4, 3, 2], "Regulation/form updates (BS 7671, Gas Safe), support, certificate-accuracy liability."),
 fin("F7 Patent drawings", "AI patent-drawing generator for solo patent agents",
     "AI SaaS for professional buyers. Evidence: PatentFig (verified ~$6k/30d, Stripe key stale since 2026-07).",
     [40, 40, 49], "PatentFig Pro $40/mo (TrustMRR).", [0.55, 0.65, 0.70],
     [0.04, 0.04, 0.04], None, [0.11, 0.09, 0.07], "AI-native <$50/mo GRR 23%/yr ≈ 9-11%/mo (BENCHMARKS via skeptic_B).",
     [1, 1, 2], [0.15, 0.20, 0.25], [5, 8, 15], [60, 40, 30], "Some Google Ads on 'patent drawing' terms (skeptic_B ASSUMPTION).",
     [150, 150, 120], [1500, 900, 600], [3, 2, 2], [4, 3, 2], "Model/prompt maintenance, output QA complaints, rule changes (USPTO drawing standards)."),
 fin("F8 Workspace add-on", "Google Workspace add-on: niche Sheets/Docs integration",
     "Marketplace add-on, per-user subscription. Evidence: YAMM (pre-2024 founder claim), Sync2Sheets ($9k MRR solo, founder), Superjoin/Data Bloo (verified, declining, small teams).",
     [10, 15, 25], "Sync2Sheets-style $10-30/user/mo (skeptic_A ASSUMPTION).", [0.80, 0.85, 0.88],
     [0.04, 0.04, 0.04], "Stripe ~4%; Google takes no marketplace share. Gross margin includes ~$45-60/mo amortised CASA security assessment.",
     [0.06, 0.05, 0.04], "SMB tools 4-6%/mo (skeptic_A ASSUMPTION).",
     [1, 2, 3], [0.15, 0.20, 0.20], [8, 12, 25], [20, 5, 0], "Marketplace search ~$0 organic; $30-80 with ads (skeptic_A).",
     [150, 120, 100], [1500, 1000, 700], [4, 3, 2], [4, 2, 1.5], "Google API/OAuth changes, annual security assessment, support."),
 fin("F9 Chart API", "Chart/image rendering API for no-code automations",
     "Developer API sold by subscription. Evidence: Image-Charts (verified $6k MRR, 48 subs, 9 years, lumpy annual renewals).",
     [29, 29, 39], "Below Image-Charts $89 and near QuickChart Pro $40 (skeptic_B).", [0.90, 0.90, 0.92],
     [0.04, 0.04, 0.04], None, [0.05, 0.04, 0.03], "B2B dev tool ~3.5-4%/mo (skeptic_B).",
     [0.5, 1, 1.5], [0.10, 0.20, 0.20], [2, 3, 6], [0, 0, 0], "Organic only: Zapier/Make directories + long-tail SEO (skeptic_B).",
     [80, 60, 60], [600, 400, 300], [4, 3, 2], [2, 1.5, 1], "Uptime incidents, abuse/rate-limit handling, rare support."),
 fin("F10 WP maintenance", "Productized WordPress/WooCommerce maintenance for US small businesses",
     "Monthly care plan per site. Evidence: one TrustMRR WP maintenance service (verified ~$3.2k MRR, 23 clients, owner ~3 h/wk; listed twice in sources).",
     [79, 99, 149], "Between WP Buffs $79 and agency tiers (skeptic_A ASSUMPTION).", [0.85, 0.90, 0.90],
     [0.04, 0.04, 0.04], None, [0.04, 0.03, 0.02], "Example retained 20-23 clients (skeptic_A ASSUMPTION 2-3%/mo).",
     [0.5, 1, 1], [0.05, 0.10, 0.15], [1.5, 2, 4], [300, 200, 100], "Outbound at ~3.4% cold-email reply rate; owner time valued as CAC (BENCHMARKS, skeptic_A).",
     [100, 100, 80], [500, 300, 200], [3, 2, 1], [5, 3, 2], "Hours scale with client count: updates, incident response, client emails. Founder-dependent service."),
 fin("A1 Backup SaaS", "ALTERNATE: Backup SaaS for a growing no-code platform (Podio pattern)",
     "Scheduled backup/restore for one platform, sold via its marketplace. Evidence: Cloud Backup for Podio (verified $2.3k MRR, $366k lifetime, single example).",
     [15, 25, 39], "ASSUMPTION: $10-50/mo range in opportunity record; Podio backup example pricing not captured.", [0.80, 0.85, 0.88],
     [0.04, 0.04, 0.04], "Stripe ~4%; marketplace share depends on chosen platform (ASSUMPTION).",
     [0.04, 0.03, 0.02], "Data-protection tools are sticky; B2B 2-4%/mo (ASSUMPTION, lead review).",
     [1, 2, 3], [0.10, 0.15, 0.20], [5, 10, 20], [10, 0, 0], "Marketplace listing search ~$0 (ASSUMPTION).",
     [100, 80, 80], [1200, 800, 500], [4, 3, 2], [3, 2, 1], "Monitoring failed jobs, restore requests, platform API changes, security questionnaires."),
]
out = dict(finalists=F, method_notes=[
    "Inputs and sources: analysis/finance_inputs.json (generated by scripts/finance_inputs.py).",
    "Conservative sits near survivorship-adjusted base rates; Base follows the skeptic reviewers' realistic inputs; Optimistic approaches the cited evidence businesses.",
    "Not modelled: income tax (Puerto Rico Act 60 eligibility unconfirmed), the owner's own time, refunds/chargebacks beyond gross margin, currency effects.",
])
json.dump(out, open(os.path.join(ROOT, "analysis", "finance_inputs.json"), "w"), indent=1, ensure_ascii=False)
print(len(F), "finalists")
