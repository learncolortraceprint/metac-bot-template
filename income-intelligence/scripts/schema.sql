-- Income Intelligence Engine research database
-- Evidence rule: never invent figures. NULL = unknown. Every numeric claim carries an evidence_type.
-- evidence_type values:
--   verified          = payment-provider verified (e.g. TrustMRR Stripe/LemonSqueezy key) or audited/broker-verified P&L
--   broker_listed     = figure shown on a marketplace listing (Acquire/Flippa/Empire Flippers); seller-supplied, broker vetting varies
--   founder_reported  = founder's own public claim (blog, X, Indie Hackers, interview)
--   third_party_est   = estimate by a third party (Sensor Tower, SimilarWeb, journalists, analytics tools)
--   assumption        = our own modelling assumption (never used for business examples, only models)

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS business_models (
  model_id            TEXT PRIMARY KEY,          -- e.g. 'micro_saas'
  name                TEXT NOT NULL,
  description         TEXT,
  typical_startup_cost_usd_low  REAL,
  typical_startup_cost_usd_high REAL,
  typical_gross_margin_pct      REAL,
  recurring_revenue   INTEGER,                   -- 0/1/2 (none/partial/strong)
  typical_owner_hours_week REAL,
  platform_dependency TEXT,
  notes               TEXT,
  sources             TEXT                       -- ; separated URLs
);

CREATE TABLE IF NOT EXISTS niches (
  niche_id            INTEGER PRIMARY KEY AUTOINCREMENT,
  name                TEXT NOT NULL,
  model_id            TEXT REFERENCES business_models(model_id),
  customer_segment    TEXT,
  problem             TEXT,
  demand_signals      TEXT,                      -- evidence of willingness to pay
  competitor_density  TEXT,                      -- low/medium/high
  market_trend        TEXT,                      -- growing/stable/declining/unknown
  regulatory_risk     TEXT,
  halal_ok            INTEGER DEFAULT 1,         -- 0 = excluded on ethics/halal grounds
  notes               TEXT,
  sources             TEXT,
  UNIQUE(name, model_id)
);

CREATE TABLE IF NOT EXISTS businesses (
  business_id         INTEGER PRIMARY KEY AUTOINCREMENT,
  name                TEXT NOT NULL,
  url                 TEXT,
  model_id            TEXT REFERENCES business_models(model_id),
  niche               TEXT,
  customer_demographic TEXT,
  problem_solved      TEXT,
  product_pricing     TEXT,
  monthly_revenue_usd REAL,
  mrr_usd             REAL,
  monthly_profit_usd  REAL,
  revenue_period      TEXT,                      -- e.g. 'last 30 days', 'TTM avg', 'claimed MRR'
  revenue_evidence    TEXT,                      -- evidence_type (see header)
  profit_evidence     TEXT,
  est_opex_usd_month  REAL,
  acquisition_channels TEXT,
  cac_usd             REAL,
  retention_churn     TEXT,
  startup_capital_usd REAL,
  tech_requirements   TEXT,
  maintenance_workload TEXT,
  owner_hours_week    REAL,
  automation_potential TEXT,                     -- low/medium/high
  competitor_density  TEXT,
  customer_complaints TEXT,
  market_demand       TEXT,
  regulatory_risk     TEXT,
  platform_dependency TEXT,
  geo_restrictions    TEXT,
  asking_price_usd    REAL,                      -- if listed for sale
  status              TEXT,                      -- active / for_sale / sold / failed / shut_down
  failure_reason      TEXT,                      -- for failed businesses (survivorship-bias control)
  source_url          TEXT NOT NULL,
  source_date         TEXT,                      -- date the source states or date we read it
  collected_on        TEXT NOT NULL,
  collected_by        TEXT,                      -- agent / script name
  confidence          TEXT,                      -- high / medium / low
  notes               TEXT,
  halal_ok            INTEGER DEFAULT 1,
  UNIQUE(name, source_url)
);

CREATE TABLE IF NOT EXISTS sources (
  source_id           INTEGER PRIMARY KEY AUTOINCREMENT,
  name                TEXT UNIQUE,
  url                 TEXT,
  access_method       TEXT,                      -- firecrawl / websearch / blocked
  status              TEXT,                      -- accessible / partial / inaccessible
  notes               TEXT,
  checked_on          TEXT
);

CREATE TABLE IF NOT EXISTS opportunities (
  opp_id              INTEGER PRIMARY KEY AUTOINCREMENT,
  name                TEXT UNIQUE NOT NULL,
  model_id            TEXT REFERENCES business_models(model_id),
  niche               TEXT,
  thesis              TEXT,
  customer            TEXT,
  offer               TEXT,
  price_point         TEXT,
  primary_channel     TEXT,
  owner_tasks         TEXT,   -- what still needs a human
  automatable_tasks   TEXT,
  unsolved_complaints TEXT,
  differentiation     TEXT,
  market_trend        TEXT,
  key_risks           TEXT,
  sources             TEXT,
  notes               TEXT,
  evidence_business_ids TEXT,                    -- comma list of businesses.business_id
  -- scoring (Phase 6)
  s_profit            REAL,   -- /25
  s_automation        REAL,   -- /25
  s_wtp               REAL,   -- /15
  s_recurring         REAL,   -- /10
  s_capital           REAL,   -- /10
  s_cac               REAL,   -- /5
  s_time_to_rev       REAL,   -- /5
  s_defensibility     REAL,   -- /5
  penalty             REAL,   -- subtracted (evidence, regulatory, ethics, founder dependence)
  penalty_reasons     TEXT,
  total_score         REAL,
  confidence          TEXT,
  skeptic_verdict     TEXT,   -- survives / weakened / eliminated
  skeptic_notes       TEXT,
  updated_on          TEXT
);

CREATE TABLE IF NOT EXISTS research_log (
  log_id              INTEGER PRIMARY KEY AUTOINCREMENT,
  ts                  TEXT DEFAULT (datetime('now')),
  phase               TEXT,
  actor               TEXT,
  entry               TEXT
);

CREATE VIEW IF NOT EXISTS v_evidence_summary AS
  SELECT model_id, COUNT(*) n,
         SUM(revenue_evidence='verified') n_verified,
         ROUND(AVG(monthly_revenue_usd),0) avg_rev,
         ROUND(AVG(owner_hours_week),1) avg_hours
  FROM businesses GROUP BY model_id;
