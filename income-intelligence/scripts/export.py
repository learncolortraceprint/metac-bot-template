"""Export CSV deliverables from the DB (run after rebuild_all.sh)."""
import sqlite3, os, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "deliverables")
con = sqlite3.connect(os.path.join(D, "RESEARCH_DATABASE.sqlite"))
opp = pd.read_sql("""SELECT RANK() OVER (ORDER BY total_score DESC) AS rank, * FROM opportunities ORDER BY total_score DESC""", con)
lead = ["rank","name","total_score","skeptic_verdict","confidence","model_id","niche","customer","offer","price_point","primary_channel",
        "s_profit","s_automation","s_wtp","s_recurring","s_capital","s_cac","s_time_to_rev","s_defensibility","penalty","penalty_reasons",
        "thesis","owner_tasks","automatable_tasks","unsolved_complaints","differentiation","market_trend","key_risks","skeptic_notes",
        "evidence_business_ids","sources","notes"]
opp = opp[lead + [c for c in opp.columns if c not in lead]]
opp.to_csv(os.path.join(D, "MASTER_OPPORTUNITIES.csv"), index=False)
opp[opp.skeptic_verdict.fillna("") != "eliminated"].head(50).to_csv(os.path.join(D, "TOP_50_OPPORTUNITIES.csv"), index=False)
biz = pd.read_sql("SELECT * FROM v_businesses ORDER BY model_id, monthly_revenue_usd DESC", con)
biz.drop(columns=["norm_name","is_primary"]).to_csv(os.path.join(D, "MASTER_BUSINESS_EVIDENCE.csv"), index=False)
pd.read_sql("SELECT * FROM niches ORDER BY model_id, name", con).to_csv(os.path.join(D, "NICHES.csv"), index=False)
print(f"opportunities {len(opp)}, top50 written, businesses {len(biz)}")
