_existing={r[0].lower() for r in con.execute("select name from niches where coalesce(notes,'') not like '%collected_by=agent_scorer%'")}
def N(name, model, seg, prob, demand, dens, trend, reg, ids, extra=(), notes=""):
    assert name.lower() not in _existing, name
    OUT.append({"kind":"niche","name":name,"model_id":model,"customer_segment":seg,"problem":prob,"demand_signals":demand,
        "competitor_density":dens,"market_trend":trend,"regulatory_risk":reg,"halal_ok":1,"sources":srcs(ids,extra),
        "notes":(notes+" evidence_business_ids="+",".join(map(str,ids))+"; collected_by=agent_scorer").strip()})
N("Contact-form backend APIs for static sites","api_business","Developers/agencies building static or Jamstack sites","Forms need a backend, spam filtering and email delivery",
  "Web3Forms verified ~$47.5k/30d, 95% margin (owner-entered), $365k trailing 12m","high (Formspree, Getform, Basin)","stable","low (spam/abuse policing)",[566])
N("Chart/image rendering APIs for no-code automations","api_business","No-code builders, SaaS reporting emails","Charts inside emails/PDFs need server-side image rendering",
  "Image-Charts verified $75k trailing 12m, $549k lifetime, 48 active subs","low-medium","stable","low",[567])
N("Immigration language-test prep (TCF/TEF/CELPIP)","digital_product","Immigration applicants needing French/English test scores","Realistic mock tests for high-stakes immigration language exams",
  "FreeTCF verified $20k/30d, $227k lifetime","medium","growing","low (exam format/policy changes)",[663])
N("EPA 608 HVAC technician certification prep","digital_product","HVAC apprentices and technicians","Federally required refrigerant-handling certification exam",
  "ACCA prep course $84; Kaplan question bank $29; Cheers.org bundle $150 incl. proctored exam; many Udemy practice-test courses","high (cheap and free options)","stable","low",[],
  ["https://www.acca.org/certification/608prep35","https://certprep.kaptest.com/epa-608-technician-exam-prep","https://www.cheers.org/?p=5970","https://practicetestgeeks.com/epa-608/epa-608-certification-cost"],"Pricing from vendor pages via WebSearch 2026-12-15.")
N("State pesticide applicator licence exam prep","digital_product","Commercial/private pesticide applicators (pest control, lawn care, agriculture)","State licensing exams by category; prep scattered across university extension programs",
  "Penn State core course $119; MSU $75; Illinois $25/category; Ohio State $30 series - mostly public extension offerings","low (few private providers)","stable","medium (state-specific accuracy)",[],
  ["https://extension.psu.edu/national-pesticide-applicator-core-study-course","https://www.canr.msu.edu:443/courses/pesticide-applicator-training","https://extension.illinois.edu/psep/online-commercial-training-courses"],"Pricing via WebSearch; no private-provider revenue found.")
N("CDL permit/knowledge test prep apps","mobile_app","Commercial driver licence candidates","Passing state CDL knowledge tests",
  "Adapty paywall library: most CDL apps est. <$1k/mo revenue, one est. ~$40k/mo; pricing $15-25/mo, $50-100/yr","very high","stable","low",[],
  ["https://adapty.io/paywall-library/cdl-prep-test-2024-drivers-ed/","https://adapty.io/paywall-library/cdl-prep-test-genie/"],"Third-party estimates only.")
N("UK gas safety & EICR certificate apps for sole-trader engineers","vertical_saas","UK Gas Safe and electrical contractors","Producing compliant CP12/EICR certificates and renewal reminders",
  "FireCert (fire-alarm certs, same buyer shape) verified ~$5.5k MRR in ~10 months via SEO; landlord gas (annual) and EICR (5-yearly) certificates are mandatory","high","stable","medium (form accuracy)",[9],
  notes="Analogue evidence only; validate incumbents' pricing before building.")
N("Online letter & certified-mail sending","productized_service","Small firms, landlords, individuals","Sending tracked physical letters without a post-office trip",
  "Send Letters Online UK verified $5.2k/30d, $31k lifetime","medium","stable","low",[675])
N("Visa/residency application assistance services","productized_service","Remote workers and migrants","Navigating government visa paperwork",
  "Get Brazil Visa verified $4.8k/30d, $26k lifetime","medium","growing","medium-high (immigration advice rules)",[678])
N("Non-resident US company formation & compliance","productized_service","Foreign founders","Forming and maintaining a US LLC/C-corp remotely",
  "Hidden venture verified $55k/30d, $4.4M lifetime","high (Doola, Firstbase, Stripe Atlas)","growing","high (tax/registered agent)",[669])
N("Outsourced customer support for e-commerce sellers","productized_service","Online sellers","Staffing customer support affordably",
  "Evergreen Support verified $23k/30d, $865k lifetime","high","stable","low",[592])
N("Bank-statement PDF conversion for bookkeepers","ai_workflow","Bookkeepers and tax preparers","Converting PDF statements to CSV/QBO/Xero",
  "BankStatementConverters.ai verified $824/30d, 70% margin, -23% 30d growth; Tailride $19/mo invoice capture","high","declining (pricing)","low",[850,50])
N("Car dealer inventory & profit tracking apps","vertical_saas","Independent used-car dealers","Tracking vehicle costs and profit per unit",
  "Car Dealer Tracker verified $3.4k/30d, 85% margin, 92 subscriptions, organic","low-medium","stable","low",[837])
N("Shopify catalogue bulk-editing / order-consolidation apps","shopify_app","Shopify merchants with large catalogues","Bulk price edits/scheduling and merging orders to cut shipping",
  "Rubix verified $5.1k/30d, 95% margin, 589 subs; Mergify $14k/mo, 86% margin (broker)","high","stable","low",[861,402])
N("Website uptime, SSL and cron monitoring","data_monitoring","Developers and agencies","Knowing when sites, certificates or scheduled jobs fail",
  "Oh Dear ~$83k/mo (founder, 2 people); Verelo shut down","very high (free tiers)","stable","low",[102,158])
N("B2B cold-calling lead databases by country","paid_database","Solopreneurs/agencies prospecting SMBs","Finding current phone-contactable SMB leads",
  "coldcaller.pro verified $19.6k/30d, 93% margin, EUR19-99/mo","medium","growing","high (GDPR, TCPA/DNC, data-source terms)",[564])
N("Startup launch directories with paid submissions","niche_directory","Indie founders","Getting launch visibility and backlinks",
  "Saaspa.ge verified $147k lifetime (MRR ~$1.5k); SubmitSaaS $3.2k/30d; Microns directory $19/mo","very high","declining","medium (Google paid-link policy)",[605,857,472])
N("Promotional flyer/marketing subscriptions for real-estate agents","micro_saas","Realtors","Producing branded listing flyers regularly",
  "15-year flyer subscription business $77k/yr revenue, $57k SDE (73%), 'minimal workload' (Quiet Light)","medium","declining","low",[462])
N("Statutory mileage/expense report generators","pro_calculator","Employees/freelancers claiming mileage (France)","Applying official mileage scales and exporting reports",
  "IK-Generator verified $653 MRR, $13k lifetime","low","stable","low",[683])
N("Amateur sports tournament live scoring","micro_saas","Tournament organisers (golf, wrestling)","Live scores and leaderboards for events",
  "Live Tourney ~$3k/mo (founder, snippet); WrestlingIQ $200 MRR (pre-2024)","medium","stable","low",[104,40])
N("Slack/Teams async standup & recognition bots","micro_saas","Remote teams","Running standups and recognition without meetings",
  "Geekbot ~$83k/mo (founder); Karma verified $38k/30d; Standuply $6k (founder)","medium","stable","medium (Slack API/data-access restrictions)",[511,577,513])
N("AI headshot and photo generators","ai_workflow","Professionals and consumers","Professional-looking photos without a shoot",
  "Photo AI revenue roughly halved as foundation models added image generation; Facecam AI verified $8.4k/30d","very high","declining","low",[144,862])
N("Class-action settlement claim finders","mobile_app","US consumers","Discovering and filing claims in open settlements",
  "ClassyAction verified $488 MRR, $9.1k lifetime (for sale)","low-medium","unknown","medium (claims accuracy)",[686])
N("Headless browser / browser-automation APIs","api_business","Developers running scraping/testing/automation","Running Chrome at scale without infrastructure",
  "Browserless ~$28k/mo (founder)","high","growing","medium (customers' scraping use)",[506])
N("Personalised nostalgia gift books","digital_product","Gift buyers (Germany)","Personalised birth-year books/posters",
  "Nostalgiebuch verified ~$6.6k/30d","medium","stable","low",[272])
N("Country-specific driving utility apps (toll/speed sections)","mobile_app","Drivers in one country","Avoiding average-speed camera fines/tracking tolls",
  "TollTracker verified $34k/30d, $108k lifetime (Bulgaria)","low","stable","low",[805])
N("Faith-community job boards","niche_directory","Employers and job seekers in a faith community","Finding values-aligned employers/employees",
  "Community niche job boards monetise posts (Christian Tech Jobs verified $3.4k/30d, though it is actually a blockchain board); country job board $12k/30d","low","unknown","medium (employment discrimination law)",[766,81],
  notes="Analogue evidence; Muslim-professional board untested.")
