# Research log

## 2026-12-15 — Phase 1
- Audited tools (see CAPABILITIES.md). Direct web access is blocked; the allowlist change was rejected. Using WebSearch + Firecrawl scrape.
- Firecrawl credits used by the lead agent: 4 (TrustMRR home, llms.txt, /api/ai, /api/ai/discovery).
- TrustMRR `llms.txt` asks AI tools not to scrape the full marketplace. Decision: use only its public AI endpoints, category pages and `.md` startup pages.
- Built the schema (`scripts/schema.sql`), an idempotent rebuild script (`scripts/build_db.py`), and seeded 32 business models and 18 source-access records.
- Ingested 159 TrustMRR records (148 unique names; payment-provider-verified revenue).
- Decision: TrustMRR "profit margin" is owner-entered, so it is tagged founder_reported even though revenue is verified.
- Decision: halal and ethics screening excludes gambling, prediction markets, interest-based finance, trading signals, adult content, alcohol and deceptive models (`halal_ok = 0`, retained for transparency, excluded from ranking).

## Phase 2–3 launched
Six parallel agents, each writing `staging/<agent>.jsonl` under RESEARCH_PROTOCOL.md:
agent_trustmrr (verified revenue by category), agent_marketplaces (Flippa/EF/Acquire/Microns profit + hours),
agent_platforms (Shopify/WP/Chrome/mobile/API ecosystems), agent_b2b (boring B2B niches, monitoring, data, vertical SaaS, AI for SMB),
agent_content (newsletters, memberships, affiliate, pSEO, YouTube, KDP, POD, templates, stock),
agent_baserates (failures + benchmark numbers + Puerto Rico specifics).
- agent_marketplaces done: 185 businesses, 20 niches, 10 sources; 23 Firecrawl scrapes. Raw copied to raw/marketplaces/.
- agent_trustmrr done: 275 businesses (13 categories + 9 startup .md pages); 23 scrapes. Low-touch clusters: paperwork/legal-form services, niche exam prep, niche job boards, small dev APIs, Chrome extensions, WP maintenance retainers.
- agent_content done: 132 businesses, 37 niches, 12 sources; 13 scrapes. Affiliate/pSEO/faceless YouTube/KDP low-content/Etsy/microstock show sourced decline; durable = paid B2B data pubs, evergreen memberships, own-channel templates, asset back-catalogues.
