import json, sqlite3, sys
ROOT='/home/user/metac-bot-template/income-intelligence'
con=sqlite3.connect(ROOT+'/deliverables/RESEARCH_DATABASE.sqlite')
def srcs(ids, extra):
    urls=[]
    for i in ids:
        r=con.execute("select source_url from businesses where business_id=?",(i,)).fetchone()
        if r and r[0] not in urls: urls.append(r[0])
    for u in extra:
        if u not in urls: urls.append(u)
    return "; ".join(urls)
BR="Base rates: median indie MRR $145, 23.6% reach $1k MRR, 6.1% reach $10k (bigideasdb 2026); B2B median NRR 82% (ChartMogul)."
OUT=[]
def O(name, model, niche, ids, sc, pen, reasons, conf, thesis, customer, offer, price, channel, owner, auto, compl, diff, trend, risks, notes, extra=()):
    keys=["s_profit","s_automation","s_wtp","s_recurring","s_capital","s_cac","s_time_to_rev","s_defensibility"]
    caps=[25,25,15,10,10,5,5,5]
    assert len(sc)==8 and all(0<=v<=c for v,c in zip(sc,caps)), name
    rec={"kind":"opportunity","name":name,"model_id":model,"niche":niche,"thesis":thesis,"customer":customer,"offer":offer,
         "price_point":price,"primary_channel":channel,"owner_tasks":owner,"automatable_tasks":auto,"unsolved_complaints":compl,
         "differentiation":diff,"market_trend":trend,"key_risks":risks,"evidence_business_ids":",".join(map(str,ids))}
    rec.update(dict(zip(keys,sc)))
    rec.update({"penalty":pen,"penalty_reasons":reasons,"confidence":conf,"sources":srcs(ids,extra),
                "notes":(notes+" | "+BR+" Scores are agent_scorer est.; total computed by build_db.")})
    OUT.append(rec)

# ---------------- vertical / compliance software ----------------
O("UK gas safety & EICR certificate app for sole-trader engineers (SEO)","vertical_saas","UK gas safety & EICR certificate apps for sole-trader engineers",[9],
 [13,19,13,9,9,3,3,4],8,"no revenue example in gas/EICR itself, analogue FireCert only -6; crowded UK cert-app market -2","medium",
 "FireCert proves UK trades pay ~GBP79-129/mo for compliant digital certificates found via search; gas (CP12) and electrical (EICR, mandatory for private landlords) certs are higher-volume adjacent forms.",
 "UK Gas Safe / NICEIC sole traders and 2-10 person firms; landlords' agents as secondary","Mobile+web certificate builder (CP12, EICR, minor works), PDF sent to client, renewal reminders, landlord record vault",
 "GBP15-39/mo per engineer","Google search for certificate-form keywords; trade forums","Form-spec updates when regs change; occasional support email; compliance spot-checks of templates",
 "Billing, PDF generation, renewal reminders, onboarding via self-serve trial",
 "Engineers complain about clunky desktop-era cert software and per-cert fees (est., to validate via forum review)",
 "Original offline-first mobile app with voice-to-form and auto-reminders that win landlord repeat jobs for the engineer; no copying of FireCert code/branding",
 "stable - mandatory landlord certs (gas annual; EICR 5-yearly) keep demand steady","Many incumbents (bundled with job-management suites); form accuracy liability; UK-specific knowledge needed from PR",
 "FireCert: verified $5.4k/30d, 95% margin founder-entered, ~10 months to $5.5k MRR. New entrant expected well below that. s_profit held at 13 (single example).")
O("OSHA 300/300A/301 injury-log SaaS for small US contractors (SEO)","vertical_saas","OSHA recordkeeping (300 logs) for small employers",[9],
 [11,20,11,8,9,4,3,3],6,"no direct revenue example in niche (analogue FireCert only) -6","low",
 "Annual compulsion (300A posting Feb 1-Apr 30; electronic ITA submission by Mar 2 for covered establishments) creates seasonal search intent among small employers with no safety staff.",
 "US contractors/manufacturers with 11-100 employees and no EHS manager","Guided incident entry, auto-generated 300/300A/301, ITA CSV export, deadline reminders",
 "$99-299/yr","SEO on 'OSHA 300 log' / '300A form' keywords; accountant/PEO referrals","Keep forms aligned with OSHA rule changes; answer seasonal support spike in Jan-Mar",
 "Form generation, reminders, ITA export, billing","Incumbents are dated or priced for mid-market (LogStead $39-149/mo; Epostrix $299/mo)",
 "Plain-English wizard that decides recordability, plus ITA-ready export; cheaper than mid-market EHS suites",
 "stable - federal rule; ITA electronic submission expanded 2024","Low price ceiling ($99/yr OSHA 300 Cloud); seasonal usage drives churn; recordability advice must avoid legal-advice framing",
 "Competitor pricing via WebSearch (Slashdot/SaaSworthy listings, unverified).",
 ["https://slashdot.org/software/p/OSHA-300-Cloud/","https://www.saasworthy.com/product/logstead/pricing","https://www.capterra.com/p/10045583/Epostrix/","https://www.indiehackers.com/product/basincheck"])
O("NFPA 10 fire-extinguisher inspection app for small fire-protection contractors","vertical_saas","US trade compliance records (backflow, fire extinguisher, elevator inspections)",[9],
 [12,18,12,9,9,3,3,4],8,"no direct revenue example (analogue only) -6; crowded with field-service suites -2","low",
 "Monthly/annual extinguisher inspections are mandatory and documented; small contractors still use paper tags; FireCert shows the UK analogue monetises.",
 "1-10 tech US fire-extinguisher service companies","Barcode/QR tag scanning, NFPA 10 checklists, customer-facing compliance portal, auto deficiency quotes",
 "$29-79/mo","SEO + Capterra listing; state fire-equipment associations","Checklist upkeep per NFPA edition; support for onboarding customer lists",
 "Scheduling reminders, reports, billing, customer portal","Contractors complain enterprise suites (InspectPoint, ServiceTitan) are expensive and minimum-seat",
 "Single-trade, phone-first app with free tier for <25 inspections; import from spreadsheets",
 "stable","Direct competitors already at $49/mo with free tiers (FireInspected); InspectNTrack; churn of tiny contractors",
 "Pricing from WebSearch vendor/aggregator pages (unverified). Evidence penalty aligned with OSHA (-6 analogue-only rule).",
 ["https://fireinspected.pages.dev/","https://www.getapp.com/inspection-software/a/inspectntrack"])
O("Backflow test report app with utility-form auto-fill","vertical_saas","US trade compliance records (backflow, fire extinguisher, elevator inspections)",[9],
 [11,15,12,9,8,3,3,4],7,"no direct revenue example (analogue only) -6; per-jurisdiction form/portal fragmentation -1","low",
 "Certified backflow testers file annual test reports to each water utility, often on different forms; small testers want one tool.",
 "Independent backflow testers and plumbing firms","Test entry, utility-specific PDF forms, annual retest reminders to property owners",
 "$15-49/mo","SEO; state tester associations","Adding/maintaining utility forms; handling utilities that mandate third-party tracking portals",
 "Reminders, PDF generation, billing","Many utilities force testers into vendor portals with per-test fees (2018 Lawrence KS comparison)",
 "Form library crowdsourced from testers, retest-reminder marketing for testers' own customers",
 "stable","Cheap incumbents (C3Backflow $15/mo, BackflowBoss $49/mo); utility portal lock-in removes the need",
 "Pricing from Capterra/QuoteIQ (competitor-written) via WebSearch.",
 ["https://www.capterra.com/p/165034/C3Backflow/","https://myquoteiq.com/top-8-softwares-for-backflow-testing-businesses-in-2026/","https://assets.lawrenceks.org/agendas/cc/2018/09-18-18/mso_cross.connection.program_software.comparison.pdf"])
O("DOT driver-qualification-file SaaS for 1-20 truck fleets","vertical_saas","Trucking DOT driver qualification file compliance",[16,18,17],
 [12,15,12,9,8,2,3,4],5,"founder-reported/third-party evidence only -3; FMCSA audit liability -2","low",
 "Small carriers must keep DQ files (MVRs, medical cards, annual reviews); expiries create recurring need; FleetDrive360 prices $300/driver/yr.",
 "Owner-operators and small fleets","DQ checklist, document upload with expiry alerts, audit-ready export","$10-25/driver/mo",
 "SEO; trucking Facebook groups; insurance-agent referrals","Phone-heavy support culture in trucking; regulation updates","Expiry alerts, OCR of documents, billing",
 "ELD vendors bundle compliance but small fleets find them complex/expensive (est.)","Mobile-first, driver self-upload by text link; transparent per-driver pricing",
 "stable - ELD market saturated, DQ niche less so","Freight downturn churn; trust barrier; insurers/ELD vendors bundling free",
 "FleetDrive360 1,400 drivers x $300/yr ~$35k MRR is est. only.")
O("HACCP digital food-safety logs for independent restaurants","vertical_saas","Food safety / HACCP compliance and training",[101],
 [11,14,11,8,8,2,3,3],4,"snippet-only evidence -4","low",
 "Inspectors require temperature/cleaning logs; FoodDocs ~$40k/mo shows demand but restaurants churn and need onboarding.",
 "Independent restaurants, food trucks","Tablet temperature/cleaning logs, auto-generated HACCP plan, inspector-ready export","$29-59/mo per site",
 "SEO; local health-department-driven searches; paid ads","Onboarding calls, sensor hardware questions, high churn replacement","Reminders, plan generation, reports",
 "Paper logs get falsified/lost; existing apps priced for chains","Spanish/English bilingual UI, no-hardware mode",
 "growing - digital logs encouraged by regulators","Restaurant failure rate drives churn; VC-funded competitors (FoodDocs, Jolt)","FoodDocs figure from snippet.")
O("Self-serve mosque admin & donation pages (US/UK)","vertical_saas","Mosque admin and donations management",[6],
 [9,14,9,9,8,3,2,3],9,"no direct example; pre-2024 founder-reported analogue only -6; relationship selling/founder dependence -3","low",
 "Mosques run donations, memberships and Zakat on spreadsheets; MOHID charges $99-199/mo + hardware, leaving a cheaper self-serve gap. Mission fit for owner.",
 "Small/medium mosques and Islamic centres (committee-run)","Donation pages (Zakat/Sadaqah funds), recurring giving, member list, prayer-time website widget",
 "$29-79/mo + payment fees","Muslim community networks, imam/board referrals, SEO","Demos to volunteer boards, data migration help, trust building",
 "Donation receipts, recurring billing, website widgets","Incumbents costly; hardware upsells; volunteers rotate so tools are abandoned",
 "Shariah-conscious fund separation (Zakat vs Sadaqah), no interest-bearing features, transparent flat fee",
 "growing - Muslim population and mosque count rising in US/UK (est.)","Low WTP of volunteer-run orgs; long decision cycles; payment-processor dependence",
 "The Church Co $35k MRR (pre-2024, founder) is the analogue; MOHID pricing via WebSearch (conflicting sources).",
 ["https://www.gappsy.com/tools/mohid/","https://www.capterra.com/p/212475/MOHID/"])
O("Live khutbah/lecture translation for mosques (Glossa pattern)","ai_workflow","Church/mosque live sermon translation",[27],
 [12,18,11,8,9,3,3,2],7,"LLM/speech-vendor dependence -3; AI commoditising (built-in live translation in Meet/phones) -4","medium",
 "Glossa.live sells live sermon translation to churches at $99-499/mo (verified ~$31k/30d, 65% margin); mosques with multilingual congregations face the same problem, Arabic-English especially.",
 "Mosques/Islamic centres with immigrant or convert congregations","Live Arabic/English/Urdu/etc. captions and audio on attendees' phones via QR code","$49-199/mo",
 "Mosque networks, conference organisers, SEO","Quality checks of religious terminology, occasional setup help","Streaming, transcription, translation, billing",
 "Generic translators mangle Quranic/Islamic terms (est.)","Islamic-terminology glossary and Quran-verse detection that inserts accepted translations",
 "growing","Glossa or big tech may cover mosques directly; inference cost on long sermons; low WTP",
 "Glossa margin founder-entered 65%; data stale since Oct 2026.")
O("AI patent-drawing generator for solo patent agents","ai_workflow","Patent drawing generation with AI",[28],
 [11,19,11,7,9,3,3,2],4,"AI commoditising -2; single verified example -2","medium",
 "PatentFig reached verified ~$6k/30d within months selling USPTO-compliant figures to professionals via SEO.",
 "Patent agents, small IP firms, inventors","Text/sketch to USPTO-format line drawings with numbered callouts","$20-80/mo",
 "SEO; IP forums","Edge-case support; rule updates","Rendering, billing","Draftsmen are slow/expensive per sheet",
 "Better callout numbering and CAD import; original model pipeline",
 "growing","Incumbent already ranks; general image models may do it free; quality liability","No margin evidence (s_profit cap 14).")
O("Bank-statement PDF to QBO/Xero converter for bookkeepers","ai_workflow","Bank-statement PDF conversion for bookkeepers",[850,33,50],
 [8,20,9,7,9,2,4,1],6,"AI commoditising/crowded -4; LLM vendor -2","medium",
 "Bookkeepers convert statements constantly; small verified tools earn hundreds per month but face falling growth.",
 "Bookkeepers, tax preparers","Upload PDF -> clean CSV/QBO/OFX with reconciliation checks","$15-50/mo or credits",
 "SEO, Upwork/bookkeeper communities","Format edge cases, accuracy disputes","Parsing, billing",
 "OCR errors on scanned statements","Balance-check guarantees and bank-specific templates",
 "declining (pricing) - LLMs commoditise extraction","Many clones (BankStatementConverters.ai -23% 30d growth); bank feeds reduce need",
 "BankStatementConverters.ai: verified $824/30d, 70% margin.")
O("Trucking rate-confirmation/BOL extraction into TMS","ai_workflow","Invoice/data extraction for accountants",[33,50],
 [9,17,9,8,9,2,3,2],9,"no direct example -6; AI commoditising -3","low",
 "Verticalising generic parsers (Parseur) to one messy document type may beat horizontal tools.",
 "Small freight brokers/dispatchers","Email-in rate cons -> structured loads in TMS/Sheets","$49-149/mo",
 "Integrations listings, freight Facebook groups","Template tuning per broker, TMS integration support","Parsing, routing, billing",
 "Manual re-keying of loads","Pre-built mappings for top TMSs","growing","TMS vendors add native AI intake","Hypothesis-level.")
O("Atlassian Forge app filling a Jira/Confluence gap","micro_saas","Atlassian/Jira/Confluence apps for small teams",[541,542],
 [13,19,12,9,7,5,2,3],7,"platform dependence (Atlassian fees/policy) -5; founder-reported/title-only evidence -2","medium",
 "Marketplace search delivers B2B buyers, Atlassian handles billing; Connect->Forge migration leaves gaps as older apps exit; solo apps reach $4k-25k MRR.",
 "Small/medium Jira & Confluence teams","Focused app (e.g. reporting, templates, compliance export) built on Forge","$1-5/user/mo tiered via Atlassian",
 "Atlassian Marketplace search","Security/Cloud Fortified requirements, Forge API changes, low-volume B2B support","Billing, licensing, install, updates",
 "Abandoned legacy apps after Server EOL (niche 127)","Forge-native, data-residency friendly, simpler pricing than portfolio vendors",
 "growing - forced cloud migration","Atlassian ships native feature; rev-share changes; slow ramp (~$230 MRR/month)",
 "Agile Docs $4.1k MRR after 18 months (founder); FE International listing $25k MRR (title only). Needs dev skills/contractor -> capital 7.")
O("Google Workspace add-on: niche Sheets/Docs integration","micro_saas","Google Workspace Marketplace add-ons economics",[514,496,787,582],
 [13,19,12,8,7,4,3,2],6,"platform policy (restricted-scope security assessment, Gemini absorption) -4; founder-reported -2","medium",
 "Workspace Marketplace gives free distribution; YAMM, Sync2Sheets, Superjoin (verified $11k) show integration glue pays.",
 "SMB ops/marketing teams living in Sheets","One integration (e.g. a niche CRM/ERP -> Sheets sync) with scheduled refresh","$10-50/mo",
 "Workspace Marketplace search + 'X to Google Sheets' SEO","OAuth verification renewals, API breakage handling","Sync jobs, billing",
 "Native connectors cover only big apps","Pick an app with no native connector; reliable scheduling and error emails",
 "stable/growing","Annual CASA assessment cost for restricted scopes; Google/partner ships native connector","")
O("Shopify ops app (bulk price/catalogue editing or order consolidation)","shopify_app","Shopify catalogue bulk-editing / order-consolidation apps",[861,402,490,537],
 [15,15,13,8,9,4,3,2],6,"single-store platform dependence and sherlocking risk -6","medium",
 "Ops apps that save merchants time sell steadily: Rubix verified $5k/30d at 95% margin, Mergify $12k profit (86%) broker-listed.",
 "Shopify merchants with large catalogues/frequent promos","Original bulk-edit/scheduling or order-merge app","$9-49/mo",
 "Shopify App Store search","Live-chat support expectations, review management, Shopify API version upgrades yearly","Billing via Shopify, jobs, rollback",
 "1-3 star themes: support slowness, billing surprises (niche 123/128)","Undo/rollback safety and transparent flat pricing; fast async support macros",
 "stable (platform growing, per-app returns declining)","Shopify native features (sherlocking); review-gating temptation (must avoid); 5.9% app removal in a quarter",
 "0% Shopify rev share on first $1M lifetime.")
O("Port a proven Shopify app concept to Wix/BigCommerce/WooCommerce","micro_saas","Cross-platform ports of proven Shopify app concepts (Woo, BigCommerce, Wix, Squarespace)",[555,638,524],
 [9,17,9,8,9,4,3,3],7,"platform dependence -4; founder-reported small examples -3","low",
 "Less crowded marketplaces; Wheely Sales hit $600/mo in 4 months porting a widget.",
 "Wix/BigCommerce merchants","Original implementation of a common merchant feature missing on that platform","$5-29/mo",
 "Platform app markets","Per-platform API upkeep","Billing, install","Feature gaps vs Shopify ecosystem",
 "Build original code; multi-platform core","stable","Small marketplaces cap revenue; WooCommerce share flat","")
O("WooCommerce B2B feature plugin (freemium on wordpress.org)","wordpress_plugin","WordPress plugin freemium economics",[519,524,550],
 [12,11,11,6,9,4,2,2],6,"declining new-sales market -4; founder-reported evidence -2","medium",
 "Freemium plugins earn via annual licences; Barn2 shows scale but owner works 28 h/week and new sales fell 17.8%.",
 "WooCommerce shops needing B2B pricing/quotes","Free core on wordpress.org + pro add-on","$79-199/yr",
 "wordpress.org repository search","Plugin-conflict support tickets, compatibility testing every WP/Woo release","Licensing, updates",
 "Bloated plugins; conflicts","Lean, well-tested single-purpose plugin","declining (new sales) / stable (renewals)",
 "Support load rises with installs; WP market share erosion","Support-heavy -> automation 11.")
O("Contact-form backend API for static/Jamstack sites","api_business","Contact-form backend APIs for static sites",[566],
 [11,17,12,8,9,2,3,2],3,"commodity category dominated by incumbents -3","medium",
 "Web3Forms: verified ~$47k/30d, 95% margin; developers pay small recurring fees for forms that just work.",
 "Developers, agencies, no-code site builders","Form endpoint, spam filtering, email/webhook routing","Free tier + $5-20/mo",
 "Developer SEO, framework docs/templates","Spam/phishing abuse policing, deliverability issues","Routing, billing",
 "Spam and email deliverability problems","Better spam scoring + regional data residency","stable",
 "Saturated (Formspree, Getform, Basin); abuse handling is real work; single outlier example","Web3Forms is one outlier; new-entrant s_profit lowered to 11 and CAC to 2 (developer SEO is competitive).")
O("eBay/marketplace sold-price data API for resellers","api_business","Marketplace sold-price data APIs",[67,586],
 [14,15,13,8,9,3,4,2],10,"data-source/platform dependence -6; marketplace terms risk -4","medium",
 "SoldComps hit verified $31k/30d quickly; resellers and tools pay for sold-price data.",
 "Reseller tool builders, pricing apps","Sold-listing API by keyword/category","$29-299/mo usage tiers",
 "Developer SEO, reseller communities","Data collection maintenance; source changes","Serving, billing",
 "Official APIs limit sold data","Use only licensed/official data sources; add analytics layer",
 "stable","Marketplace blocks access or changes terms (ZonTracker decay); legal exposure if data obtained against ToS",
 "Only pursue with permitted data access. No margin evidence -> s_profit capped at 14.")
O("Chart/image rendering API for no-code automations","api_business","Chart/image rendering APIs for no-code automations",[567],
 [10,20,10,8,9,3,3,2],3,"single verified example, volatile revenue -3","medium",
 "Image-Charts: verified $75k/12m, 48 subs; charts in emails/PDFs via Zapier/Make.",
 "No-code builders, SaaS reporting emails","URL-based chart/image API with Zapier/Make modules","$19-89/mo",
 "Zapier/Make app directories, SEO","Uptime, rare support","Rendering, billing","Google Image Charts deprecation left gap",
 "Modern styles, PDF/HTML-to-image bundle","stable","Low volume, lumpy revenue","")
O("WHOIS/domain availability API","api_business","WHOIS/domain monitoring APIs",[76],
 [6,18,8,8,8,3,3,2],3,"GDPR-constrained data supply, crowded -3","medium",
 "Small but verified recurring revenue ($1.1k/30d).","Developers, domain investors","Bulk WHOIS/RDAP JSON API","$10-50/mo",
 "Developer SEO","Data-source upkeep","Serving, billing","Redacted WHOIS data","RDAP-native, clean schema","stable","WhoisXML etc. dominate","")
O("Trade-specific government bid alerts (e.g. janitorial/roofing, one region)","data_monitoring","Government tender/RFP alerts - US local agencies",[2],
 [8,12,9,8,8,3,2,3],4,"only a $99 founder-reported example -4","low",
 "Bid aggregation is crowded horizontally; a single-trade feed may convert better.",
 "Small trade contractors bidding public work","Daily filtered bid email + document links","$29-79/mo",
 "SEO; trade associations","Portal scraper maintenance (hundreds of agency portals), relevance tuning","Alert delivery, billing",
 "Generic feeds noisy","Trade-classified, deduplicated bids","growing","Scraper upkeep breaks the 2h/week target; portals block bots","")
O("Website uptime/SSL/cron monitoring for agencies","data_monitoring","Website uptime, SSL and cron monitoring",[102,158],
 [9,18,10,9,9,1,2,2],4,"crowded/commoditised with free tiers; failure examples -4","medium",
 "Oh Dear ($83k/mo founder, 2 people) shows slow compounding; Verelo shut down.",
 "Web agencies, freelancers","Uptime, SSL, broken-link, cron heartbeat monitoring with client reports","$10-50/mo",
 "Developer community content","Alert false-positive tuning","Checks, reports, billing","Noisy alerts",
 "Agency white-label reports","stable","UptimeRobot/Better Stack free tiers","")
O("Vertical regulation-change alerts (e.g. state pesticide rules)","data_monitoring","Regulation change alerts for SMBs",[103],
 [7,12,7,8,9,3,2,3],10,"no direct examples -8; regulatory interpretation risk -2","low",
 "Survey interest in alerts exists but no revenue examples found.","Licensed trades","Weekly digest of rule changes","$15-49/mo",
 "SEO, associations","Reading/curating sources weekly","Fetching, diffing","Rules scattered across agencies",
 "AI-summarised, cited diffs","growing","Human curation needed; low WTP","Visualping (horizontal, VC) used as context only.")
O("Building-permit data feeds for contractors","data_monitoring","Building permit data feeds for contractors/investors",[26],
 [7,8,7,8,8,2,2,3],8,"no revenue examples -8","low",
 "Permit leads are valuable but each city portal differs.","Roofers, solar, pool contractors","Weekly filtered permit CSV/alerts","$29-99/mo",
 "Cold email, SEO","Per-city scraper upkeep","Delivery, billing","Data latency","Few-cities depth","growing","Maintenance heavy; data vendors (BuildZoom etc.)","")
O("Competitor price monitoring for small e-commerce stores","data_monitoring","Competitor price monitoring for SMB e-commerce",[21],
 [4,12,4,7,8,1,2,1],8,"failure examples only -8","low",
 "Survivorship control: Price Sentinel at $0 after interviews.","SMB stores","Price tracking alerts","$19-49/mo",
 "Ads","Scraper maintenance","Alerts","Weak WTP","-","stable","Weak WTP, blocking","")
O("SaaS review monitoring to Slack","data_monitoring","Review monitoring and response for local SMBs",[41],
 [5,17,6,8,9,2,3,1],5,"pre-2024 founder-reported tiny example -5","low",
 "reviewflowz ~$710/mo (pre-2024).","SaaS marketing teams","G2/Capterra review alerts","$29-99/mo","SEO",
 "Source changes","Alerts","-","-","stable","Review sites' terms; easy to clone","")

# ---------------- directories / databases ----------------
O("Niche B2B trade directory + job board (property-preservation pattern)","niche_directory","Niche trade directories/job boards (property preservation etc.)",[64,81,443,760],
 [12,19,12,6,9,3,2,4],3,"Google/SEO dependence -3","medium",
 "Tiny trade verticals pay for listings and job posts: Property Vendors verified $159k lifetime; country job board $12k/30d; a 13-yr directory earns $47k/mo SDE (55%).",
 "Companies and workers in an under-served trade (e.g. inspection, field services)","Paid company listings, featured placement, job posts","$29-99/mo listing; $49-149 per job post",
 "SEO + seeded outreach to first vendors","Moderating listings, occasional sales emails","Listing billing, expiry, job-post flow",
 "Trade members rely on Facebook groups and word of mouth","Verified-company badges and trade-specific filters",
 "stable","Cold start (two-sided), Google traffic dependence, slow ramp","SDE margin 55% for the large directory (broker).")
O("Muslim-professional / halal-workplace job board","niche_directory","Faith-community job boards",[766,81],
 [7,18,8,5,9,3,2,3],6,"no direct examples -6","low",
 "Community job boards monetise job posts; mission fit.","Employers seeking Muslim talent; Islamic orgs","Paid job posts + featured employer pages","$49-199 per post",
 "Community networks, SEO","Moderation, employer sales","Posting, billing","General boards lack prayer-friendly employer info",
 "Halal-workplace attributes (prayer space, no interest-based roles filter)","unknown","Small market; employers may see it as discriminatory framing (legal care needed)",
 "Christian Tech Jobs entry is actually a blockchain job board - analogue only.")
O("Startup launch directory with paid fast-track listings","niche_directory","Startup launch directories with paid submissions",[605,857,472],
 [8,19,10,3,10,3,5,1],8,"Google link-scheme risk (selling dofollow links) -4; saturated category -4","medium",
 "Founders pay one-off fees for listings/backlinks; Saaspa.ge verified $147k lifetime but MRR ~$1.5k.",
 "Indie founders","Directory listing, paid fast-track/featured","$29-199 one-off",
 "X/Indie communities","Review submissions","Payments, listing","Directory spam",
 "Curated quality, real traffic stats","declining","Hundreds of clones; Google devalues paid links","")
O("Vertical software directory (e.g. construction tech) with paid placements","niche_directory","Meta-directories / software directories for verticals",[809,605],
 [8,18,8,5,9,3,2,3],4,"analogue examples only -4","low",
 "Buyers in a vertical search 'best X software'; vendors pay for featured placement.","Vertical SaaS vendors","Featured listings, comparison pages","$99-499/mo per vendor",
 "SEO","Vendor sales emails, data upkeep","Listings","G2/Capterra pay-to-play noise","Hands-on structured comparisons",
 "growing","Capterra/G2 dominate SEO; AI answers reduce clicks","")
O("Programmatic local service directory (city pages, display ads)","niche_directory","Advertiser-funded niche directories",[186,190],
 [4,18,4,2,10,2,1,1],10,"Google dependence -6; declining/AI overviews -4","medium",
 "Flippa examples earn $265-531/mo from hundreds of city pages.","Local searchers","Programmatic pages + ads","ads RPM",
 "Google","Content refresh","Page generation","Thin pages","-","declining","HCU/scaled-content policy","")
O("Country-specific SMB cold-calling lead database","paid_database","B2B cold-calling lead databases by country",[564,782],
 [15,15,13,7,8,3,3,3],8,"regulatory (GDPR/TCPA/DNC) -5; data-source terms -3","medium",
 "coldcaller.pro: verified $19.6k/30d, 93% margin, EUR19-99/mo, word of mouth; Angel Match $22k/mo shows paid databases work.",
 "Solopreneurs/agencies prospecting SMBs in one country","Enriched, filterable SMB lists with phone numbers","$19-99/mo",
 "SEO in local language, word of mouth","Data refresh, complaint/opt-out handling","Exports, billing",
 "Stale data in big databases","Freshness guarantees and opt-out compliance","growing",
 "Privacy-law exposure, source-data terms; data upkeep labour","Only legally sourced business (not personal) data.")
O("Grant-funder database for small nonprofits and mosques","paid_database","Investor/contact databases",[782],
 [12,15,10,7,8,3,2,3],6,"no direct example in niche (Angel Match analogue) -6","low",
 "Angel Match sells a database of funders to founders ($22k/30d verified); small nonprofits have the same 'who funds us' problem.",
 "Small nonprofits, Islamic schools, mosques","Searchable foundation/grant-maker database with deadlines","$29-79/mo",
 "SEO 'grants for X'","Data refresh each cycle","Search, alerts, billing","Incumbents priced for professional grant writers (est.)",
 "Faith/community-focused funder tagging","stable","Data from public 990 filings is free elsewhere; refresh labour","")

# ---------------- digital products / exam prep ----------------
O("Exam-prep course for a certification with weak incumbents (Tree Nerd pattern)","digital_product","Trade certification exam prep",[561,98,663,107],
 [15,19,14,3,9,4,4,3],5,"specific certification not yet validated; Tree Nerd may be an outlier -3; needs paid subject-matter expert content -2","medium",
 "Mandatory exams create paying, search-driven demand: Tree Nerd verified ~$40k/30d at 95% margin with one-time pricing; Spanish food-handler course $22k/30d verified.",
 "Candidates for a professional/trade certification","Video+question-bank course with pass guarantee","$60-229 one-time",
 "SEO on exam keywords, YouTube clips","Annual content refresh, refund/guarantee handling, support emails","Delivery, quizzes, billing",
 "Official materials dry; incumbents expensive or outdated","Adaptive question bank, mobile-first, pass guarantee",
 "stable/growing","Content quality liability; free competitors; one-off revenue needs constant new candidates",
 "Non-recurring -> s_recurring 3.")
O("Immigration language-test prep (TCF/TEF Canada, CELPIP)","digital_product","Immigration language-test prep (TCF/TEF/CELPIP)",[663],
 [14,19,13,6,9,4,4,3],4,"needs native-language content creation -2; dependent on immigration policy -2","medium",
 "FreeTCF: verified $20k/30d MRR ($227k lifetime) selling TCF Canada practice tests; points-based immigration makes scores high-stakes.",
 "Canada/France immigration applicants","Timed mock tests, AI-scored writing/speaking practice","$20-40/mo",
 "SEO, immigration forums/YouTube","Question-bank creation with native experts; exam-format updates","Scoring, billing",
 "Few realistic mock tests for TCF/TEF","AI speaking feedback calibrated to official rubric",
 "growing - Canada francophone immigration targets","Policy shifts cut demand; official prep providers","Subscription with short lifetimes -> recurring 6.")
O("EPA 608 HVAC technician certification prep","digital_product","EPA 608 HVAC technician certification prep",[561],
 [11,20,12,2,10,3,4,2],9,"no direct revenue example (analogue Tree Nerd) -6; free/cheap competition (ACCA $84, Kaplan $29, free practice sites) -3","low",
 "Federal requirement for refrigerant handling; steady trade-school pipeline.","HVAC apprentices","Question bank + bundled proctored exam via partner","$29-79",
 "SEO, trade schools","Partner proctor relations","Quizzes, billing","-","Bundled proctoring and Spanish version",
 "stable","Crowded, low price","Pricing via WebSearch.",["https://www.acca.org/certification/608prep35","https://certprep.kaptest.com/epa-608-technician-exam-prep","https://www.cheers.org/?p=5970"])
O("Multi-state commercial pesticide applicator exam prep","digital_product","State pesticide applicator licence exam prep",[561],
 [12,18,12,4,9,4,3,3],8,"no direct revenue example (analogue Tree Nerd) -6; state-specific content accuracy liability -2","low",
 "Every state licenses commercial applicators by category; prep is mostly cheap university extension courses ($25-119) with dated UX.",
 "Pest-control/lawn-care technicians","Core + category question banks per state, CEU reminders","$49-99 + optional renewal plan",
 "SEO per state/category","State manual updates","Quizzes, reminders, billing","Extension courses dated, limited practice exams",
 "Mobile-first practice by state category, Spanish","stable","Many state variants = content upkeep; employers buy cheapest",
 "Pricing via WebSearch.",["https://extension.psu.edu/national-pesticide-applicator-core-study-course","https://www.canr.msu.edu:443/courses/pesticide-applicator-training"])
O("ANAB-accredited Spanish food-handler card course (US)","digital_product","Food safety / HACCP compliance and training",[98],
 [14,20,14,3,4,2,1,4],4,"regulatory accreditation and state approval -4","medium",
 "Spanish food-handler course earns verified $22k/30d in Spain; US cards in CA/TX/IL etc. are mandatory.",
 "Spanish-speaking food workers and employers","Accredited online course + certificate","$8-15 per learner",
 "Paid search, employer accounts","Accreditation audits, state approvals","Delivery, certificates",
 "Poor Spanish UX in incumbents","Native-Spanish mobile course","stable","Accreditation cost/time (months); price war (ServSafe, 360training)","")
O("CDL permit test prep mobile app","mobile_app","CDL permit/knowledge test prep apps",[],
 [6,19,9,6,9,2,3,1],6,"app-store dependence -3; saturated category -3","low",
 "Third-party estimates put most CDL prep apps under $1k/mo; one outlier ~$40k.","CDL candidates","State question banks, audio mode","$15-25/mo",
 "App Store search","Question updates","IAP billing","-","-","stable","Saturated ASO","Adapty estimates only.",
 ["https://adapty.io/paywall-library/cdl-prep-test-2024-drivers-ed/","https://adapty.io/paywall-library/cdl-prep-test-genie/"])
O("AI study platform for nursing students (TikTok-led)","membership","Language-learning & exam-prep platforms",[384],
 [10,10,12,7,8,1,3,2],7,"content/founder-led TikTok acquisition -4; AI commoditising -3","medium",
 "Flippa listing: $17.6k/mo revenue but 34% net margin with TikTok acquisition.","Nursing students","AI tutor + question bank","$20-60/mo",
 "TikTok","Daily short-form content","Tutoring","-","-","growing","Ad/content treadmill","")
O("KDP certification study guides","amazon_kdp","KDP study guides / certification prep books",[231,250],
 [5,15,8,2,9,4,3,1],10,"Amazon dependence -6; AI-book flood -4","medium",
 "Broker examples ~$1.5k/mo profit; failed 6-book portfolio $45/mo.","Exam candidates","Paperback/ebook study guides","$15-30",
 "Amazon search","Writing/updating books","Printing","-","-","stable","Amazon policy on AI content","")
O("OSHA written-safety-program template packs (SEO)","business_templates","B2B business templates (SOPs, financial models, compliance packs)",[811,681],
 [9,20,9,2,10,3,4,2],8,"no direct example -6; regulatory accuracy -2","low",
 "Small contractors need written programs (hazcom, LOTO); templates sell one-off.","Small contractors","Editable Word/Docs safety programs","$49-199 one-off",
 "SEO","Annual updates","Delivery","Free OSHA samples generic","Trade-specific packs","stable","AI generates templates free; one-off","")
O("Etsy budget/finance spreadsheet templates","business_templates","Budget / finance spreadsheet templates on Etsy",[276,277],
 [4,16,7,1,10,3,4,0],11,"Etsy platform dependence -5; saturated/price compression -6","medium",
 "Pre-2024 winners; bestsellers now $1-2.50.","Etsy shoppers","Sheets templates","$1-25","Etsy search","New listings","Delivery","-","-","declining","Price compression","")
O("Notion templates via personal audience","business_templates","Notion / productivity templates",[274,153],
 [3,15,5,1,10,2,3,0],12,"founder audience required -6; declining -6","medium",
 "Easlo-style results depended on 350k followers; newcomers at $0.","Notion users","Templates","$19-79","X/Gumroad","Content creation","Delivery","-","-","declining","AI templates free","")
O("Etsy printables / digital wall art","digital_product","Etsy printables & digital wall art",[277],
 [2,16,4,1,10,2,3,0],12,"platform -6; declining/AI-saturated -6","low",
 "Extreme saturation per niche 74.","Etsy shoppers","Printables","$2-10","Etsy","Listing volume","Delivery","-","-","declining","AI flood","")
O("Canva template kits for coaches/creators","business_templates","Notion / productivity templates",[811],
 [8,16,9,2,10,2,4,0],7,"Canva/AI commoditising -4; audience dependence -3","medium",
 "Coaching Marketing Kit verified $10k/30d.","Coaches","Canva template bundles","$27-97","Audience/Etsy","New designs","Delivery","-","-","stable","Canva AI","")
O("SaaS boilerplate / developer starter kit","asset_licensing","Code templates & SaaS boilerplates",[270,821,631],
 [5,15,8,1,10,1,3,0],12,"founder audience -6; AI coding commoditising -6","medium",
 "ShipFast down to $548/30d; boilerplates commoditised by AI coding.","Indie devs","Starter kit","$99-299","X audience","Updates","Delivery","-","-","declining","AI","")
O("Retail font licensing","asset_licensing","Retail fonts",[278],
 [6,16,8,2,9,3,2,2],6,"marketplace concentration (Monotype) -3; pre-2024 founder figure -3","low",
 "Fonts are durable licences; Set Sail ~$7k/mo (pre-2024).","Designers","Font families","$20-200","MyFonts/Creative Market","Design new families","Distribution","-","-","stable","Skill-intensive design","")

# ---------------- content ----------------
O("Faceless AI documentary YouTube channel","faceless_youtube","Faceless long-form YouTube (documentary/history/explainer)",[141,198,201],
 [9,5,5,4,8,3,1,1],13,"YouTube dependence -8; inauthentic/AI-content policy terminations -5","medium",
 "Broker listings show $10-40k/mo channels, but YouTube terminated templated AI channels and new channels take months.",
 "Viewers","Videos","AdSense","YouTube","Weekly scripts/QA","Voice, editing","-","-","declining","Demonetisation","")
O("Evergreen DIY how-to YouTube + digital products","faceless_youtube","Evergreen how-to YouTube + digital products (DIY, plumbing, frugal living)",[205,216],
 [11,6,7,4,8,3,1,2],6,"YouTube dependence -6","medium",
 "DIY plumbing channels $8.7k/mo profit (broker) mixing ads and products.","DIYers","Videos + guides","AdSense + $10-30 products","YouTube",
 "Filming/editing treadmill","Editing outsourcing","-","-","stable","Content treadmill","")
O("Amazon-affiliate product review site (new build)","affiliate_site","Amazon-Associates product review sites",[142,143,284,136],
 [8,7,5,3,7,1,0,0],16,"Google dependence -8; declining category -8","medium",
 "Many failures after Google updates; HouseFresh-style independents crushed.","Shoppers","Reviews","Commissions","Google","Writing","-","-","-","declining","HCU","")
O("Buy an aged content/affiliate site on Flippa","acquisition","Market evidence: sale multiples by model type (2026)",[155,363,191,166],
 [10,12,6,3,1,4,5,1],16,"Google dependence -8; declining -5; due-diligence fraud risk (bot traffic) -3","medium",
 "Sites sell ~2-2.6x profit, but traffic can be fake or decay after updates.","-","Existing site","-","Existing traffic","Content upkeep","-","-","-","declining","Traffic decay","")
O("Sponsor-funded niche B2B newsletter (beehiiv)","paid_newsletter","Sponsor-funded curation newsletters (beehiiv Ad Network/Boosts)",[260,253],
 [9,6,8,6,9,2,1,3],5,"founder voice/brand dependence -5","medium",
 "B2B niche newsletters earn $8-17k/mo (founder) but need weekly writing and sponsor sales.","Industry readers","Weekly newsletter","Sponsorships","Social/referrals",
 "Writing, sponsor sales","Sending","-","-","stable","Treadmill","")
O("Paid data digest newsletter (deal/tender data sheet)","paid_newsletter","Premium data/deal sheets delivered by email",[255],
 [10,12,9,8,9,2,2,3],7,"founder-reported only -4; founder curation dependence -3","low",
 "Last Money In ~$41k/mo (founder) sells data in newsletter form.","Professionals","Weekly data sheet","$20-50/mo","SEO/social",
 "Curation","Data collection","-","-","growing","Curation hours","")
O("AI programmatic SEO page farm","programmatic_seo","Programmatic SEO page farms (city/date/astrology pages)",[190,721],
 [2,18,2,1,10,1,1,0],19,"Google -8; declining -8; scaled-content spam grey area -3","medium",
 "Examples earn $156-265/mo.","-","Pages","Ads","Google","-","-","-","-","declining","Spam policy","")
O("Free calculator site with display ads","programmatic_seo","Online calculators & free-tool sites",[180],
 [3,21,3,1,10,2,1,1],12,"Google -6; AI-overview cannibalisation -6","medium",
 "243 calculators, 930k visitors -> $289/mo.","-","Calculators","Ads","Google","-","-","-","-","stable","Low RPM","")
O("Professional calculator SaaS for one trade (e.g. low-voltage quoting)","pro_calculator","Construction takeoff/estimating tools",[25,11,683],
 [7,19,8,8,9,3,3,2],4,"small founder-reported/verified examples -4","low",
 "NexVolt $1k (founder), IK-Generator $653 MRR verified: small but real.","Trade estimators","Quoting/calculation web app","$13-49/mo",
 "SEO","Rule/price updates","Calc, billing","-","-","growing","Small TAM","")
O("Evergreen software-tutorial membership (e.g. QuickBooks/Excel for SMBs)","membership","Evergreen tutorial membership sites",[188],
 [9,12,10,8,8,3,2,2],7,"founder voice -3; AI tutorials commoditising -4","medium",
 "17-yr Apple tutorial site: $4k/mo profit, 79% annual renewal.","SMB staff","Video library","$10-20/mo","SEO",
 "Re-recording on UI changes","Hosting, billing","-","-","stable","YouTube free content","")
O("Paid Skool community","membership","Paid Skool communities (courses + community)",[294,595],
 [8,3,9,7,10,1,3,1],14,"founder dependence -10; make-money-online hype grey area -4","low",
 "Top communities are personality-driven.","-","Community","$49-99/mo","Founder audience","Live calls","-","-","-","growing","Founder-led","")

# ---------------- commerce ----------------
O("General Shopify dropshipping store","ecommerce","Dropshipping/general store",[131,132,129],
 [2,4,3,1,5,0,3,0],11,"paid-ads/platform dependence -6; deceptive-practice risk (shipping times, fake scarcity) -5","high",
 "Survivorship control: losses common.","-","-","-","Paid ads","CS, chargebacks","-","-","-","declining","Ads costs","")
O("High-ticket B2B drop-ship store (industrial attachments)","ecommerce","Drop-ship high-ticket / B2B ecommerce (no inventory)",[454,417,411],
 [7,10,10,3,5,1,3,2],4,"Google Ads dependence -4","medium",
 "Skid-steer attachments: $98k/mo revenue but $10.6k profit (11% margin), 2 h/week claimed by broker.","Contractors/farmers","Drop-shipped equipment","$1k-10k AOV",
 "Google Shopping ads","Freight claims, supplier coordination, chargebacks","Order routing","-","-","growing","Thin margins (<30% => s_profit <=7)","")
O("Amazon FBA private-label consumables","ecommerce","Amazon FBA repeat-purchase consumables (health/medical)",[139,140,303,301],
 [7,7,11,5,0,2,1,1],8,"Amazon dependence -8","high",
 "Brokers show profitable brands but inventory capital and aggregator failures.","-","-","-","Amazon","Inventory, PPC","-","-","-","stable","Inventory risk","")
O("Print-on-demand on Etsy","print_on_demand","Print-on-demand apparel/gifts (Etsy, Merch by Amazon, Redbubble)",[156,281],
 [4,10,5,1,10,2,3,0],12,"platform -6; declining -6","medium","Etsy policy tightening; low margins.","-","-","-","Etsy","Designs","-","-","-","declining","-","")
O("Low-content KDP books (journals/puzzles)","amazon_kdp","Amazon KDP low-content (journals, coloring, puzzles)",[249,283],
 [2,14,3,2,10,2,3,0],15,"Amazon -7; AI flood -8","medium","100-book portfolio earns $102/mo.","-","-","-","Amazon","-","-","-","-","declining","-","")
O("KDP Islamic/values children's books","amazon_kdp","KDP religious & values-based books (incl. Islamic)",[239],
 [7,13,7,2,9,3,2,2],8,"Amazon dependence -6; single broker example -2","low",
 "Catholic+Islamic KDP account $7.3k/mo profit (broker).","Muslim parents","Illustrated books","$8-20","Amazon search",
 "Writing/illustration commissioning","Printing","-","Authentic scholarly review","stable","Amazon AI policy","")
O("AI microstock images","stock_media","Microstock photos & footage",[279,77],
 [1,14,2,2,10,2,2,0],12,"declining -8; platform -4","medium","Microstock income collapsing.","-","-","-","Agencies","-","-","-","-","declining","-","")

# ---------------- services ----------------
O("Productized WordPress/WooCommerce maintenance for US small businesses","productized_service","Productized WordPress maintenance",[75,562],
 [12,14,13,9,10,2,4,3],4,"service/owner-on-call dependence -4","high",
 "Two verified listings: ~$3.2-5.3k/mo, 96% margin, ~3 h/week, 23 recurring clients.","US small businesses on WordPress","Updates, backups, security, small fixes",
 "$99-299/mo per site","Word of mouth, outreach","Emergency fixes, client emails","Updates, backups, monitoring","Agencies unresponsive",
 "SLA-backed response with contractor bench","stable","Client acquisition is outbound; key-person risk","")
O("Online certified-mail/letter sending for US small businesses","productized_service","Online letter & certified-mail sending",[675],
 [9,18,11,4,9,3,4,2],3,"single verified example; print margins unknown -3","medium",
 "Send Letters Online UK verified $5.2k/30d; print-mail APIs make fulfilment automated.","Landlords, small firms, individuals","Upload letter -> printed, mailed, tracked",
 "$5-15 per letter","SEO 'send certified mail online'","Exception handling (returns)","Print/mail API, tracking","Post-office trips",
 "Proof-of-mailing archive","stable","Low margins per letter; USPS-related competitors","")
O("Moving/street-use permit filing service","productized_service","Moving/street-use permit filing service",[676],
 [5,8,9,3,10,4,4,3],3,"tiny verified example -3","medium","Easy Moving Permits $922/30d.","Movers","Permit filing","per permit","SEO",
 "Manual filings","Payments","-","-","stable","Manual work","")
O("AI receptionist for home-service trades","ai_agent","AI receptionist for home-service trades",[7,8,94],
 [4,10,8,8,9,1,3,0],9,"AI commoditising -6; LLM/telephony vendor -3","medium",
 "Verified examples tiny ($218-775); saturated.","Plumbers/HVAC","AI phone answering","$149-449/mo","Outbound","Onboarding, script tuning","Calls","-","-","growing","Saturated","")
O("Accessibility (VPAT/WCAG) documentation service","productized_service","Accessibility (WCAG/ADA/508) documentation",[688],
 [6,6,9,4,10,3,3,2],8,"legal/regulatory exposure -4; custom service -4","low","ADAWCAG $1.2k/30d.","SaaS vendors","VPAT, audits","$500-2k","SEO",
 "Manual audits","Scans","-","-","growing","Liability","")
O("Outsourced customer support for e-commerce sellers","productized_service","Outsourced customer support for e-commerce sellers",[592],
 [9,5,12,9,9,2,3,2],6,"staff management/founder dependence -6","medium","Evergreen Support verified $23k/30d.","Online sellers","Managed support agents","$500-3k/mo",
 "Outbound","Hiring, QA","Ticket routing","-","-","stable","People business","")
O("Done-for-you resume writing","productized_service","Resume writing & career services (productized)",[428,465],
 [9,5,10,1,10,2,4,1],12,"AI commoditising -6; custom service -6","medium","Listings show 38-96% margins but owner/writers do work.","Job seekers","Resumes","$150-500","SEO",
 "Writing","-","-","-","declining","AI","")
O("Non-resident US company formation & compliance","productized_service","Non-resident US company formation & compliance",[669],
 [12,8,13,7,8,1,3,2],5,"regulatory (tax/registered-agent) exposure -5","medium",
 "Hidden venture verified $55k/30d, $4.4M lifetime; crowded (Doola, Firstbase).","Foreign founders","LLC formation, EIN, filings","$300-1,500/yr",
 "Paid/affiliate","Compliance work","Filings","-","-","growing","Regulatory, CAC","")
O("Digital-nomad visa application assistance","productized_service","Visa/residency application assistance services",[678],
 [8,9,10,1,10,4,4,2],7,"regulatory (immigration advice) -4; policy changes -3","medium","Get Brazil Visa verified $4.8k/30d.","Remote workers","Document checklist + review","$99-399",
 "SEO","Case review","Checklists","-","-","growing","Policy risk","")

# ---------------- acquisition ----------------
O("Acquire a Microns-tier micro-SaaS within $1k budget","acquisition","Micro-startup flips under $50k (Microns)",[474,473,475,155],
 [6,14,9,8,2,4,5,2],4,"due-diligence/fake-revenue risk -4","medium",
 "Budget only buys businesses earning <$100/mo; multiples 2-3x.","-","Existing SaaS","-","Existing","Ops","-","-","-","stable","Tiny revenue","")
O("Acquire a profitable micro-SaaS ($5-15k/mo profit) with cash or interest-free earn-out","acquisition","Buying existing platform apps vs building",[861,402,383,837],
 [16,14,13,9,0,4,5,2],7,"due-diligence risk -4; halal financing constraint (no interest-bearing SBA/seller notes) -3","medium",
 "Verified listings (Rubix ~3x, local-SEO tracker 2.6x, Mergify 4.4x) offer immediate profit; capital far beyond budget.","-","Existing SaaS","$150k-500k price",
 "Existing","Ops, support","Existing automation","-","Improve support/pricing","stable","Capital; overstated SDE","")

# ---------------- AI wrappers / consumer ----------------
O("Generic ChatGPT-wrapper consumer app","mobile_app","Subscription mobile app economics (RevenueCat SOSA)",[125,126,113],
 [3,15,4,5,7,0,3,0],13,"AI commoditising -8; LLM vendor -5","high","Big wrappers failed as ChatGPT app improved.","-","-","-","Paid UA","-","-","-","-","declining","-","")
O("AI headshot/photo generator","ai_workflow","AI headshot and photo generators",[144,862],
 [5,17,7,3,8,1,4,0],11,"AI commoditising -8; vendor -3","high","Photo AI revenue roughly halved as foundation models added image gen.","-","-","-","-","-","-","-","-","declining","-","")
O("AI virtual staging for realtors","ai_workflow","Virtual staging",[743,752,753,755],
 [4,17,7,6,9,1,4,0],7,"saturated/AI commoditising -7","medium","Verified examples $90-2.5k.","Agents","Staged photos","$10-30/photo","-","-","-","-","-","stable","-","")
O("AI SEO blog-autopilot SaaS","ai_workflow","AI micro-SaaS for creators & marketers (low owner hours)",[980,930,588],
 [8,15,10,6,8,1,3,0],12,"AI commoditising -6; Google dependence -3; mass AI-content grey area -3","medium",
 "SEOBOT/RankAI verified $26-56k but crowded.","SMBs","AI articles","$49-199/mo","Paid/affiliates","-","-","-","-","growing","-","")
O("ChatGPT/Claude organiser Chrome extension","chrome_extension","AI-wrapper browser extensions (ChatGPT/Claude/YouTube summarisers)",[547],
 [5,17,7,6,10,4,4,0],11,"platform (Chrome store + host native features) -6; AI -5","medium","Easy Folders fell from $3.7k to ~$0.7k after native features.","-","-","-","Chrome store","-","-","-","-","declining","-","")

# ---------------- mobile / niche B2B ----------------
O("Hardware-companion / tool utility app (ASO intent)","mobile_app","Hardware-companion and niche utility mobile apps",[697,803,805],
 [11,17,11,6,9,4,3,1],7,"app-store dependence -5; top example is an outlier -2","medium",
 "LED controller app verified $168k/30d; stud-finder $4.5k; intent keywords give free installs.","Device owners","Utility app with paywall","$3-10/wk or $20-40/yr",
 "App Store search","Device compatibility updates, reviews","IAP billing","-","-","stable","Apple/Google policy; review churn","No margin evidence -> cap.")
O("Mobile B2B app for independent car dealers (inventory/profit tracker)","vertical_saas","Car dealer inventory & profit tracking apps",[837],
 [9,18,10,8,9,4,3,2],5,"app-store dependence -3; single example -2","medium",
 "Car Dealer Tracker verified $3.4k/30d, 85% margin, organic, 92 subs within 5 months.","Independent used-car dealers","Inventory, cost, profit tracking","$20-50/mo",
 "App Store search, dealer groups","Light support","Billing","DMS suites expensive","-","stable","Clone risk","")
O("Paid Islamic utility app (prayer/Quran)","mobile_app","Faith/Islamic utility apps (halal-aligned)",[509],
 [2,17,3,6,9,2,3,0],6,"free incumbents dominate -3; app store -3","medium","Sunnah Helper failed; Muslim Pro etc. free.","-","-","-","-","-","-","-","-","stable","-","")
O("Self-serve booking SaaS for therapists/psychologists","vertical_saas","Booking and appointment software",[51],
 [11,15,12,8,9,1,3,2],6,"HIPAA/privacy exposure -3; crowded with free incumbents -3","medium","Calendesk verified $30k/30d.","Therapists","Bookings, payments","$19-49/mo","SEO/ads","Support","Billing","-","-","stable","Crowded","")
O("Dental membership-plan software","vertical_saas","Dental membership plans software",[20],
 [13,9,12,9,7,1,2,4],7,"sales-call/founder dependence -4; state insurance-like plan rules -3","low","BoomCloud ~$250k/mo (founder).","Dental practices","Membership plan admin","$99-299/mo","Sales","Demos, onboarding","Billing","-","-","growing","Sales-led","")
O("Short-term-rental compliance/permit tracker for hosts","vertical_saas","Short-term-rental host SaaS",[448,450],
 [13,16,12,7,9,2,3,3],8,"no direct example (analogue STR SaaS listings only) -6; regulatory volatility -2","low",
 "Two broker STR SaaS listings at ~80% margins show host WTP; city permit rules create compliance needs.","STR hosts/managers","Permit/tax deadline tracker per city","$10-30/listing/mo",
 "SEO per city","Rule updates per city","Reminders","-","-","stable","Rule upkeep per city","")
O("Google-Maps grid rank tracker for local-SEO agencies","micro_saas","SEO / local-SEO tools for agencies (micro-SaaS)",[383,578],
 [14,17,13,8,8,2,3,1],6,"Google/data-vendor dependence -4; crowded -2","medium",
 "Flippa: $14.4k/mo profit (78%) with 522 subs; LocalRank verified $15k/30d.","Local SEO agencies","Grid rank scans + reports","$29-99/mo","SEO/agency communities",
 "Support","Scans","-","-","growing","Local Falcon etc.","")
O("Real-estate agent promotional flyer subscription","micro_saas","Promotional flyer/marketing subscriptions for real-estate agents",[462],
 [10,17,10,8,9,2,3,2],6,"AI design tools commoditising -4; single example -2","low","15-yr flyer business: $4.7k/mo SDE, 73%, minimal workload.","Realtors","Branded flyers","$20-50/mo","SEO","Template refresh","Generation","-","-","declining","Canva","")
O("Backup SaaS for a growing no-code platform (Podio pattern)","b2b_automation","SaaS backup for vertical platforms (Podio etc.)",[74],
 [7,19,10,9,9,4,3,3],7,"host-platform dependence -5; custody of customer data/security -2","medium",
 "Cloud Backup for Podio verified $1.9-2.3k/mo, $366k lifetime.","Teams on Airtable/monday-type platforms","Scheduled backups + restore","$10-50/mo",
 "Platform marketplace","API changes","Backups","-","-","stable","Native backups","")
O("German landlord utility-statement (Nebenkosten) generator","vertical_saas","German landlord utility cost statements (Nebenkostenabrechnung)",[14],
 [5,17,9,4,9,3,2,3],5,"legal accuracy -3; locale/language -2","medium","Vermieter1 seasonal, small.","German landlords","Statement generator","EUR50-200/yr","SEO","Legal updates","Calc","-","-","stable","Seasonal","")
O("Slack/Teams async standup bot","micro_saas","Slack/Teams async standup & recognition bots",[511,513,557],
 [9,18,10,8,9,4,3,1],8,"Slack platform/API restrictions -5; AI/Workflow Builder absorption -3","medium","Geekbot ~$83k/mo (founder) but Slack restricts non-Marketplace apps.","Remote teams","Standups","$2-3/user/mo","Slack directory","-","-","-","-","stable","Platform","")
O("Amateur sports tournament live-scoring SaaS","micro_saas","Amateur sports tournament live scoring",[104,40],
 [6,15,8,4,9,3,2,2],4,"small founder-reported examples -4","low","Live Tourney ~$3k/mo seasonal.","Tournament organisers","Live scoring","per event","SEO","Event-day support","Scoring","-","-","stable","Seasonal","")

DROP=["WHOIS/domain","SaaS review monitoring","Competitor price monitoring","Building-permit data","Programmatic local service","Notion templates","Etsy printables","Canva template","Retail font","Free calculator","Moving/street-use","Accessibility (VPAT","Done-for-you resume","Digital-nomad visa","Amateur sports","German landlord","Slack/Teams async"]
OUT=[r for r in OUT if not any(r['name'].startswith(d) for d in DROP)]
exec(open('/tmp/claude-0/s/723286500071/scratchpad/gen/niches.py').read())
with open(ROOT+'/staging/opportunities.jsonl','w') as f:
    for r in OUT: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(OUT))
