# Experiment C: Shopify niche desk research

_Date: 2026-12-18. Cost: $0 cash, 12 of 12 allowed Firecrawl scrapes used, plus free web searches. Full data with every source URL: `C_shopify_niches.csv`._

## Bottom line

1. **Almost no compliance niche still has fewer than 5 apps.** In nearly every niche checked (GPSR, Prop 65, e-invoicing, resale certificates, lot tracking, proof approval, digital product passports, EPR), the App Store now shows 8–20+ listings. Most are recent and have 0–3 reviews. Low-cost AI-built apps have flooded the obvious "compliance label" ideas.
2. **Few of those apps are serious.** Under the validation plan's kill rule (≥5 apps with >100 reviews at ≥4.5★), only generic e-invoicing dies, plus B2B net terms because Shopify now offers it natively. Everything else passes the rule, which makes it a weak filter. The real competitive question is no longer how many apps exist. It is whether you can win App Store ranking against 10+ zero-review clones, which depends on reviews, the Built for Shopify badge and support.
3. **Pick niches where demand comes from an operational workflow rather than a label.** A label can be copied in a weekend and is usually given away free. A workflow touches payments, order edits or approvals, so it is harder to clone and merchants already pay for it.

**Top 3**
1. **Catch-weight orders** (charge the actual weight after packing) for butchers, seafood, cheese and farm meat. Score 19/25.
2. **Professional-license gate for restricted B2B products** (cosmetology, medical and dental supplies). Score 18/25.
3. **FFL dealer selection at checkout** (firearms). Score 18/25, but it carries a Shopify platform-policy flag. **Alternate #3:** COA lab-report lookup by batch (18/25), which has a weaker demand signal but no policy risk.

## Method

1. Generated 21 candidates from the brief: B2B/wholesale, compliance labels, market-specific tax and documents, regulated products, Puerto Rico and Latin America, and niche verticals.
2. **Demand:** Shopify Community threads (two scraped for dates), vendor and press pages, and regulation deadlines. Direct fetches of apps.shopify.com and community.shopify.com are blocked by this session's network, so those pages were reached only through search snippets or Firecrawl.
3. **Competition:** 10 Firecrawl scrapes of App Store search pages (sell by weight, catch weight, prop 65, ffl, resale certificate, gpsr, certificate of analysis, proof approval, cfdi, e-invoice). Each gave about 24 ranked listings with their rating, review count and price note. Other niches rely on search snippets.
4. **Kill rule** from `deliverables/VALIDATION_PLAN.md` §C: drop a niche if ≥5 apps have >100 reviews at ≥4.5★, or if Shopify has native support.
5. **"Serious app" (my working definition):** ≥20 reviews and ≥4.0★.
6. **Scoring:** 1–5 on each of pain, willingness to pay (WTP), competition weakness, build simplicity for a solo AI-assisted developer, and native-build risk (inverse: 5 = Shopify is unlikely to build it). The maximum is 25. Scores are my judgement from the cited evidence.

## Scored table (survivors of the kill rule)

| # | Niche | Serious apps (≥20 rev, ≥4.0★) | Native support | Pain | WTP | Comp. weak | Build | Native inv. | **Total** |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Catch-weight orders (butchers, seafood, cheese, farms) | 0 online (3 POS-only) | No (Shopify staff) | 5 | 3 | 4 | 3 | 4 | **19** |
| 2 | Professional-license gate for B2B restricted products | 1 generic form app | Partial (B2B catalogs) | 4 | 4 | 4 | 3 | 3 | **18** |
| 4 | FFL dealer selection at checkout | 0 (3 apps, all 0 reviews) | No; **AUP risk** | 4 | 5 | 4 | 3 | 2 | **18** |
| 5 | COA lab-report lookup by batch/QR | 0 | No | 2 | 3 | 3 | 5 | 5 | **18** |
| 3 | Resale / tax-exempt certificate collection | 0 dedicated (12 apps, 0 reviews) | Partial | 4 | 4 | 2 | 4 | 3 | 17 |
| 6 | Mexico CFDI 4.0 e-invoicing | 1 (CFDI Express 28 rev 4.9) | No | 5 | 3 | 3 | 2 | 4 | 17 |
| 7 | Proof approval (print/custom) | 0 (~20 listings) | No | 4 | 3 | 2 | 4 | 4 | 17 |
| 8 | Lot/batch/expiry FEFO + recall | 1 (Freshly 46 rev 4.8) | No | 4 | 3 | 3 | 3 | 4 | 17 |
| 9 | Rx upload + order hold | not found | No | 4 | 4 | 3 | 2 | 4 | 17 |
| 10 | Hazmat air-shipping block / ORM-D | not found | Help page only | 2 | 2 | 4 | 4 | 4 | 16 |
| 11 | State/ZIP restrictions for regulated goods | ≥1 (Easy Shipping Restrictions 1,153 rev) | Partial | 4 | 3 | 2 | 4 | 2 | 15 |
| 12 | Puerto Rico shipping/customs/IVU | 1 courier app | not found | 3 | 2 | 4 | 3 | 3 | 15 |
| 13 | EU packaging EPR reporting | 0 at ≥4.0 found | No | 3 | 3 | 2 | 3 | 4 | 15 |
| 14 | Florist operations / wire orders | not found | No | 3 | 3 | 3 | 2 | 4 | 15 |
| 15 | Nutrition / allergen labels | 1 (527 rev 4.9) | No | 2 | 2 | 2 | 5 | 4 | 15 |
| 16 | Prop 65 warnings | 1 (Warnify 345 rev, rating not found) | No | 2 | 1 | 1 | 5 | 4 | 13 |
| 17 | EU GPSR safety info | 2 (Complimus 85, Omnibus Owl 21) | Help article only | 3 | 1 | 1 | 5 | 3 | 13 |
| 18 | EU Digital Product Passport | 0 | No | 1 | 2 | 2 | 3 | 4 | 12 |

**Killed or dropped**
- **#19 country B2B e-invoicing (Peppol, KSeF, XRechnung, Verifactu):** the e-invoice search shows 6 invoice apps with >100 reviews at ≥4.5★, and Sufio (478 reviews, 4.8★) already covers the Belgian and Polish mandates.
- **#20 B2B wholesale basics:** Shopify's "B2B for all" brings companies, net terms and up to 3 catalogs to Basic, Grow and Advanced plans.
- **#21 rentals:** dropped on judgement. Booqable claims 4.8★ from 1,127 reviews across platforms. App Store counts were not checked.
- **Bulk price editing:** excluded at the outset, per the brief.

## Top 3

1. **Catch-weight orders.**
   - **Evidence:** the longest-running demand evidence found. Community thread 10274 runs from 24 Mar 2020 to 19 Nov 2025 with 72+ posts, and Shopify staff say there is no native sell-by-weight.
   - **Competition:** every online catch-weight app has 0–5 reviews. The one with reviews (Filljoy, 5 reviews, from $19/mo) says it does not work with Local Delivery, which is a gap a new app could fill.
   - **Risk:** merchants resent paying $19 for a third-party app (posts of 17 Jan 2024). Willingness to pay is real but price-sensitive.
2. **Professional-license gate for B2B restricted products.**
   - **Evidence:** Community thread 654132 (23 Jul to 5 Oct 2026). Replies there say no app cross-checks licenses, and its consensus is manual checks with automated expiry reminders.
   - **Competition:** only BuyerClear (0 reviews) targets it directly.
   - **Risk:** the 12 resale-certificate clones could add license uploads quickly, and the demand evidence is a single thread.
3. **FFL dealer selection.**
   - **Strengths:** this has the highest listed prices of any niche ($29, $40 and $99 a month), only 3 apps, and all have 0 reviews. One of them buys App Store ads, which signals revenue.
   - **Risks:** Shopify's Acceptable Use Policy restricts firearms, parts and ammunition (third-party summary). The firearms merchant base on Shopify is unknown, and no Community demand thread was found. Treat it as a high-risk option.
   - **If FFL is rejected,** use COA batch lookup as #3. It is simple to build and Shopify is unlikely to build it, but demand evidence was not found.

## #1 spec: catch-weight orders ("weigh, adjust, capture")

**Target:** online butchers, seafood and cheese shops, and farm-direct meat sellers that take orders online and weigh at packing.

**MVP features (v1 only)**
1. **Product setup.** Mark a product or variant as catch-weight, with a price per kg or lb, an estimated weight per unit and an allowed variance (for example ±15%). A theme app block shows "Estimated $X. Final price based on actual weight."
2. **Checkout.**
   - The estimated total is authorised but not captured, using the store's manual-capture setting. The app checks that setting and warns if it is off.
   - The estimate can optionally include a configurable buffer.
   - Whether manual capture and the capture limits work on every payment gateway still needs checking (not found).
3. **Packing screen** (admin app page and Shopify POS UI extension, mobile-first).
   - A queue of unfulfilled catch-weight orders, where staff type the actual weight per line.
   - Optional scan of price-embedded scale barcodes is a v1.1 item.
4. **Automatic settlement.**
   - The app edits the order lines to the actual price through the Order Editing API.
   - It captures the final amount, up to the authorised amount.
   - If the actual amount is higher, merchant policy decides: cap at the authorised amount, or send a payment link for the difference.
   - If it is lower, the app captures less, and the remainder of the hold is not charged.
5. **Customer notification.** An email or order-status note listing estimated vs. actual weight and price per line.
6. **Fulfilment coverage.** Works with shipping, pickup **and local delivery**, which is the stated gap in the Filljoy listing.
7. **Report.** Estimated vs. actual variance per product, so merchants can tune their estimates.

**Out of v1:** scale hardware integration, subscriptions, multi-currency, wholesale/B2B.

**Suggested pricing:** 7-day free trial. Prices are set against competitors' "from $19/mo" and the price resistance seen in thread 10274:
- **$15/mo Starter:** 150 weighed orders a month.
- **$29/mo Growth:** unlimited orders, plus the POS extension.
- **$49/mo Pro:** multi-location, payment links for overages, variance reports.

**Kill/continue checks specific to this niche (to answer in interviews):**
- Do they pay today for Filljoy, Weighwise or IzyUnit, or use a manual workaround such as a 10% buffer and refunds?
- How many weighed orders do they handle a week?
- Do they use local delivery?

**Where these merchants talk (for 8–10 interviews; observe only, no contact made):**
- Shopify Community thread 10274 and the "Retail & Point of Sale" and "Payments + Shipping & Fulfillment" boards. Users heavenhillfarm, bullishfarmers and diana_birsan posted in 2024–2025: https://community.shopify.com/t/how-to-sell-products-by-weight-and-adjust-pricing-accordingly/10274
- Thread 40653, "Charge customers based on weight that is calculated after items have been purchased": https://community.shopify.com/t/charge-customers-based-on-weight-that-is-calculated-after-items-have-been-purchased/40653
- Thread 636851, "Shopify POS vs Square – fruit and veg": https://community.shopify.com/t/shopify-pos-vs-square-fruit-and-veg/636851
- Public App Store reviewers of the POS sell-by-weight apps (Filljoy POS 42 reviews, Measura 40) are merchants with the same problem. Read their reviews to find store names.
- r/shopify: no relevant Reddit thread was found through search. Subreddits for butchers or farmers and Facebook groups for direct-to-consumer meat farms were not verified.

## Data gaps (not found or not checked)

- **Blocked pages:** apps.shopify.com and community.shopify.com cannot be fetched directly in this session. Only 12 scrapes were allowed, so niches #8–18 rely on search snippets.
- **Missing ratings:** Warnify Pro (345 reviews), Easy Shipping Restrictions (1,153 reviews) and Exemptify. These could change the kill-rule result for Prop 65 and shipping restrictions.
- **No installs or revenue figures** for any app in any niche.
- **No market size** for any niche, such as how many butchers or FFL dealers run Shopify stores. A store-count tool (e.g., StoreLeads) was not used.
- **Thread dates missing** for these Community threads: Prop 65 #261080, GPSR #391307, CFDI #94916/#216558, Rx #328140/#377254, PR #396610.
- **Recurring 1–3★ complaints** were not collected per niche. Review pages were not scraped, and most niche apps have too few reviews to show a pattern. Seen: FiscalPOP (1.7★) has an unanswered XML error; Unitpricer (1.8★, 6 reviews); Click & Drop (1.7★, 90 reviews).
- **Payment mechanics for #1:** whether Shopify Payments and third-party gateways allow manual capture on all plans, and whether a captured amount can exceed the authorisation, was not verified. Check this in a dev store before the build.
- **Shopify's native GPSR help-article content** and the current firearms wording in the Acceptable Use Policy were not read first-hand.
