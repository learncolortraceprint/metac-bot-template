"""Per-model evidence aggregates from v_businesses (halal-eligible only) -> analysis/model_evidence.csv"""
import sqlite3, os, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
con = sqlite3.connect(os.path.join(ROOT, "deliverables", "RESEARCH_DATABASE.sqlite"))
df = pd.read_sql("SELECT * FROM v_businesses WHERE halal_ok IS NOT 0", con)
df["margin"] = (df.monthly_profit_usd / df.monthly_revenue_usd).where(df.monthly_revenue_usd > 0)
df["annual_multiple"] = (df.asking_price_usd / (12 * df.monthly_profit_usd)).where(df.monthly_profit_usd > 0)
g = df.groupby("model_id")
out = pd.DataFrame({
    "n": g.size(),
    "n_verified_rev": g.apply(lambda x: (x.revenue_evidence == "verified").sum()),
    "n_failed": g.apply(lambda x: x.status.isin(["failed", "shut_down"]).sum()),
    "median_rev_usd_mo": g.monthly_revenue_usd.median().round(0),
    "p75_rev_usd_mo": g.monthly_revenue_usd.quantile(.75).round(0),
    "n_rev_ge_5k": g.apply(lambda x: (x.monthly_revenue_usd >= 5000).sum()),
    "n_with_margin": g.margin.count(),
    "median_margin": g.margin.median().round(2),
    "median_owner_hours": g.owner_hours_week.median(),
    "n_hours": g.owner_hours_week.count(),
    "median_ask_multiple_annual_profit": g.annual_multiple.median().round(2),
}).sort_values("n", ascending=False)
out.to_csv(os.path.join(ROOT, "analysis", "model_evidence.csv"))
pd.set_option("display.width", 250); print(out.to_string())
