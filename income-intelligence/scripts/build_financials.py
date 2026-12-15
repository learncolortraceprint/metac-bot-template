"""Build deliverables/FINANCIAL_MODELS.xlsx from analysis/finance_inputs.json.

Every number the owner may change is a blue input cell on the finalist's sheet with its source/assumption
in column G (and as a cell comment). Everything else is a live formula, so the workbook recalculates.

Model per scenario (monthly, 36 months):
  new_t      = 0 before launch, then MIN(new_cap, new_per_month * (1+new_growth)^(t-launch-1))
  churned_t  = active_{t-1} * churn            (churn = 1 for one-off products: each sale is a new customer)
  active_t   = active_{t-1} + new_t - churned_t
  revenue_t  = active_t * price
  cogs_t     = revenue_t * (1 - gross_margin)   (hosting, LLM/API, data, fulfilment)
  fees_t     = revenue_t * fee_pct              (payment processor / platform / marketplace share)
  acq_t      = new_t * cac
  profit_t   = revenue_t - cogs_t - fees_t - acq_t - fixed_opex   (owner's time unpaid: noted separately)
  cash_t     = cash_{t-1} + profit_t, cash_0 = -startup_cost
"""
import json, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
inp = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "analysis", "finance_inputs.json")))
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "deliverables", "FINANCIAL_MODELS.xlsx")

F = "Arial"
BLUE, BLACK, GREEN = Font(name=F, color="0000FF"), Font(name=F), Font(name=F, color="008000")
BOLD, HEAD, TITLE = Font(name=F, bold=True), Font(name=F, bold=True, color="FFFFFF"), Font(name=F, bold=True, size=14)
NOTE = Font(name=F, italic=True, color="666666", size=9)
YEL, HDR = PatternFill("solid", fgColor="FFFF00"), PatternFill("solid", fgColor="44546A")
SUB = PatternFill("solid", fgColor="E7E6E6")
CUR, PCT, NUM, MULT, MON = '$#,##0;($#,##0);"-"', '0.0%;(0.0%);"-"', '#,##0;(#,##0);"-"', '0.0"x"', '0" mo"'
thin = Border(bottom=Side(style="thin", color="BFBFBF"))

PARAMS = [  # key, label, number format, is_key_assumption
    ("price", "Price per customer per month ($) — one-off products: price per sale", CUR, True),
    ("gross_margin", "Gross margin after hosting/LLM/data/fulfilment (%)", PCT, False),
    ("fee_pct", "Payment + platform fees (% of revenue)", PCT, False),
    ("churn", "Monthly churn (%) — 100% = one-off purchase", PCT, True),
    ("new_per_month", "New customers in first selling month", NUM, True),
    ("new_growth", "Monthly growth in new customers (%)", PCT, True),
    ("new_cap", "Ceiling on new customers per month (market / channel capacity)", NUM, True),
    ("cac", "Blended acquisition cost per new customer ($)", CUR, True),
    ("fixed_opex", "Fixed operating costs per month ($)", CUR, False),
    ("startup_cost", "Startup / validation cost, month 0 ($)", CUR, False),
    ("launch_lag", "Months before first sale", NUM, False),
    ("owner_hours", "Owner hours per week once stable (not costed)", NUM, False),
]
SCEN = ["Conservative", "Base", "Optimistic"]
TARGETS = [1000, 5000, 10000, 25000, 50000]
MONTHS = 36

wb = Workbook()
summ = wb.active
summ.title = "Summary"

def hdr(ws, r, c, text, width=None):
    cell = ws.cell(r, c, text); cell.font = HEAD; cell.fill = HDR; cell.alignment = Alignment(horizontal="center", wrap_text=True)
    return cell

summary_rows = []
for f in inp["finalists"]:
    ws = wb.create_sheet(f["sheet"])
    ws.column_dimensions["A"].width = 58
    for c in "BCDEF": ws.column_dimensions[c].width = 14
    ws.column_dimensions["G"].width = 90
    ws["A1"] = f["name"]; ws["A1"].font = TITLE
    ws["A2"] = f.get("description", ""); ws["A2"].font = NOTE
    ws["A3"] = "Blue = input you can change (source in column G). Yellow = key assumptions. Black = formula. Owner time is not costed: see hours row."; ws["A3"].font = NOTE
    # ---- inputs block
    r0 = 5
    hdr(ws, r0, 1, "Input"); [hdr(ws, r0, 2 + i, s) for i, s in enumerate(SCEN)]; hdr(ws, r0, 7, "Source / basis")
    ref = {}  # (param, scen_idx) -> absolute cell ref
    for i, (k, label, fmt, key) in enumerate(PARAMS):
        r = r0 + 1 + i
        ws.cell(r, 1, label).font = BLACK
        p = f["params"][k]
        for j in range(3):
            v = p["v"][j] if isinstance(p["v"], list) else p["v"]
            c = ws.cell(r, 2 + j, v); c.font = BLUE; c.number_format = fmt
            if key: c.fill = YEL
            ref[(k, j)] = f"${L(2+j)}${r}"
        src = ws.cell(r, 7, p["src"]); src.font = NOTE; src.alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(r, 2).comment = Comment(p["src"][:500], "research")
    # ---- unit economics (formulas)
    r = r0 + len(PARAMS) + 2
    ws.cell(r, 1, "Unit economics").font = BOLD
    hdr(ws, r + 1, 1, "Metric"); [hdr(ws, r + 1, 2 + i, s) for i, s in enumerate(SCEN)]
    ue = {}
    rows = [
        ("contrib", "Contribution per customer per month ($)", lambda j: f"={ref[('price',j)]}*({ref[('gross_margin',j)]}-{ref[('fee_pct',j)]})", CUR),
        ("life", "Expected customer lifetime (months) = 1/churn", lambda j: f"=IF({ref[('churn',j)]}>0,1/{ref[('churn',j)]},0)", '0.0'),
        ("ltv", "Customer lifetime value, LTV ($) = contribution / churn", lambda j: f"=IF({ref[('churn',j)]}>0,{{c}}/{ref[('churn',j)]},0)", CUR),
        ("ltvcac", "LTV : CAC", lambda j: f'=IF({ref[("cac",j)]}>0,{{l}}/{ref[("cac",j)]},"no paid CAC")', MULT),
        ("payback", "CAC payback (months of contribution)", lambda j: f"=IF({{c}}>0,{ref[('cac',j)]}/{{c}},0)", '0.0'),
    ]
    for i, (key, label, fn, fmt) in enumerate(rows):
        rr = r + 2 + i
        ws.cell(rr, 1, label)
        for j in range(3):
            formula = fn(j).replace("{c}", ue.get(("contrib", j), "")).replace("{l}", ue.get(("ltv", j), ""))
            c = ws.cell(rr, 2 + j, formula); c.number_format = fmt
            ue[(key, j)] = f"${L(2+j)}${rr}"
    # ---- customers needed for profit targets (steady state, incl. replacing churned customers at CAC)
    r = r + 2 + len(rows) + 1
    ws.cell(r, 1, "Customers needed for a target monthly NET profit (steady state, churned customers replaced at CAC)").font = BOLD
    hdr(ws, r + 1, 1, "Target monthly net profit"); [hdr(ws, r + 1, 2 + i, s) for i, s in enumerate(SCEN)]
    hdr(ws, r + 1, 5, "Base: new/mo needed")
    for i, t in enumerate(TARGETS):
        rr = r + 2 + i
        tc = ws.cell(rr, 1, t); tc.font = BLUE; tc.number_format = CUR
        for j in range(3):
            den = f"({ue[('contrib',j)]}-{ref[('churn',j)]}*{ref[('cac',j)]})"
            c = ws.cell(rr, 2 + j, f'=IF({den}>0,ROUNDUP(($A{rr}+{ref[("fixed_opex",j)]})/{den},0),"unreachable")')
            c.number_format = NUM
        c = ws.cell(rr, 5, f'=IF(ISNUMBER(C{rr}),ROUNDUP(C{rr}*{ref[("churn",1)]},0),"-")'); c.number_format = NUM
    ws.cell(r + 2 + len(TARGETS), 1, "Read: active paying customers required; 'unreachable' = each customer's contribution doesn't cover the cost of replacing churn.").font = NOTE
    # ---- stress tests on Base (steady state at Base acquisition volume)
    r = r + 4 + len(TARGETS)
    ws.cell(r, 1, "Stress tests on Base case (steady state: active = new_cap per month / churn; profit = active × contribution − new × CAC − fixed)").font = BOLD
    heads = ["Stress", "Price", "Churn", "New/mo", "CAC", "Fees", "Steady-state customers", "Steady-state monthly profit", "LTV:CAC"]
    for i, h in enumerate(heads): hdr(ws, r + 1, 1 + i, h)
    for col in "HI": ws.column_dimensions[col].width = 16
    stresses = f.get("stresses") or [
        ("Base (no stress)", 1, 1, 1, 1, 0),
        ("Acquisition cost +50%", 1, 1, 1, 1.5, 0),
        ("Conversion −50% (half the new customers)", 1, 1, 0.5, 1, 0),
        ("Churn doubles", 1, 2, 1, 1, 0),
        ("Price −20% (competitor entry)", 0.8, 1, 1, 1, 0),
        ("Platform/processor fees +15 pts", 1, 1, 1, 1, 0.15),
        ("Combined: CAC +50%, conversion −30%, churn +50%", 1, 1.5, 0.7, 1.5, 0),
    ]
    for i, (name, pm, cm, nm, am, fadd) in enumerate(stresses):
        rr = r + 2 + i
        ws.cell(rr, 1, name)
        ws.cell(rr, 2, f"={ref[('price',1)]}*{pm}").number_format = CUR
        ws.cell(rr, 3, f"=MIN(1,{ref[('churn',1)]}*{cm})").number_format = PCT
        ws.cell(rr, 4, f"={ref[('new_cap',1)]}*{nm}").number_format = NUM
        ws.cell(rr, 5, f"={ref[('cac',1)]}*{am}").number_format = CUR
        ws.cell(rr, 6, f"={ref[('fee_pct',1)]}+{fadd}").number_format = PCT
        ws.cell(rr, 7, f"=IF(C{rr}>0,D{rr}/C{rr},0)").number_format = NUM
        ws.cell(rr, 8, f"=G{rr}*B{rr}*({ref[('gross_margin',1)]}-F{rr})-D{rr}*E{rr}-{ref[('fixed_opex',1)]}").number_format = CUR
        ws.cell(rr, 9, f'=IF(AND(E{rr}>0,C{rr}>0),B{rr}*({ref[("gross_margin",1)]}-F{rr})/C{rr}/E{rr},"no paid CAC")').number_format = MULT
    ws.cell(r + 2 + len(stresses), 1, "Steady state assumes new customers settle at the Base ceiling (new_cap) per month; it shows where the business plateaus.").font = NOTE
    # ---- 36-month projections
    r = r + 4 + len(stresses)
    proj = {}
    for j, s in enumerate(SCEN):
        ws.cell(r, 1, f"36-month projection — {s}").font = BOLD
        hdr(ws, r + 1, 1, "Month")
        for m in range(MONTHS):
            col = 2 + m
            hdr(ws, r + 1, col, m + 1)
            ws.column_dimensions[L(col)].width = max(ws.column_dimensions[L(col)].width or 0, 11)
        lines = ["New customers", "Churned customers", "Active customers", "Revenue", "COGS", "Fees", "Acquisition spend",
                 "Fixed opex", "Net profit", "Cumulative cash (after startup cost)", "flag: profitable month", "flag: cash-positive month"]
        R = {name: r + 2 + i for i, name in enumerate(lines)}
        for name, rr in R.items():
            ws.cell(rr, 1, name).font = NOTE if name.startswith("flag") else BLACK
        for m in range(MONTHS):
            col, c = 2 + m, L(2 + m)
            prev = L(1 + m)
            t = m + 1
            ws[f"{c}{R['New customers']}"] = f"=IF({t}<={ref[('launch_lag',j)]},0,MIN({ref[('new_cap',j)]},{ref[('new_per_month',j)]}*(1+{ref[('new_growth',j)]})^({t}-{ref[('launch_lag',j)]}-1)))"
            ws[f"{c}{R['Churned customers']}"] = "=0" if m == 0 else f"={prev}{R['Active customers']}*{ref[('churn',j)]}"
            ws[f"{c}{R['Active customers']}"] = (f"={c}{R['New customers']}" if m == 0 else
                f"={prev}{R['Active customers']}+{c}{R['New customers']}-{c}{R['Churned customers']}")
            ws[f"{c}{R['Revenue']}"] = f"={c}{R['Active customers']}*{ref[('price',j)]}"
            ws[f"{c}{R['COGS']}"] = f"={c}{R['Revenue']}*(1-{ref[('gross_margin',j)]})"
            ws[f"{c}{R['Fees']}"] = f"={c}{R['Revenue']}*{ref[('fee_pct',j)]}"
            ws[f"{c}{R['Acquisition spend']}"] = f"={c}{R['New customers']}*{ref[('cac',j)]}"
            ws[f"{c}{R['Fixed opex']}"] = f"={ref[('fixed_opex',j)]}"
            ws[f"{c}{R['Net profit']}"] = (f"={c}{R['Revenue']}-{c}{R['COGS']}-{c}{R['Fees']}-{c}{R['Acquisition spend']}-{c}{R['Fixed opex']}")
            ws[f"{c}{R['Cumulative cash (after startup cost)']}"] = (
                f"=-{ref[('startup_cost',j)]}+{c}{R['Net profit']}" if m == 0 else
                f"={prev}{R['Cumulative cash (after startup cost)']}+{c}{R['Net profit']}")
            ws[f"{c}{R['flag: profitable month']}"] = f"=IF({c}{R['Net profit']}>0,{t},999)"
            ws[f"{c}{R['flag: cash-positive month']}"] = f"=IF({c}{R['Cumulative cash (after startup cost)']}>=0,{t},999)"
            for name in ["New customers", "Churned customers", "Active customers"]:
                ws[f"{c}{R[name]}"].number_format = '#,##0.0;(#,##0.0);"-"'
            for name in ["Revenue", "COGS", "Fees", "Acquisition spend", "Fixed opex", "Net profit", "Cumulative cash (after startup cost)"]:
                ws[f"{c}{R[name]}"].number_format = CUR
        last = L(1 + MONTHS)
        rng = lambda name: f"$B${R[name]}:${last}${R[name]}"
        proj[j] = dict(
            m12_profit=f"'{f['sheet']}'!$M${R['Net profit']}",
            m36_profit=f"'{f['sheet']}'!${last}${R['Net profit']}",
            m36_cust=f"'{f['sheet']}'!${last}${R['Active customers']}",
            y1_rev=f"SUM('{f['sheet']}'!$B${R['Revenue']}:$M${R['Revenue']})",
            breakeven=f"MIN('{f['sheet']}'!{rng('flag: profitable month')})",
            payback=f"MIN('{f['sheet']}'!{rng('flag: cash-positive month')})",
            trough=f"MIN('{f['sheet']}'!{rng('Cumulative cash (after startup cost)')})",
        )
        r = r + 3 + len(lines)
    ws.freeze_panes = "B5"
    summary_rows.append((f, proj, ref, ue))

# ---- Summary sheet
s = summ
s["A1"] = "Financial models: finalists (formulas link to each finalist's sheet)"; s["A1"].font = TITLE
s["A2"] = ("Illustrative projections built from sourced inputs. They are not forecasts or guarantees. The base rates (BENCHMARKS.md) show "
           "most new products never reach $1k/month. Owner time is not costed. Taxes are excluded (Puerto Rico Act 60 status unconfirmed).")
s["A2"].font = NOTE
cols = ["Finalist", "Scenario", "Startup cost", "First profitable month", "Cash payback month", "Max cash needed (trough)",
        "Year-1 revenue", "Month-12 net profit", "Month-36 net profit", "Month-36 customers", "LTV:CAC", "Customers for $10k/mo profit", "Owner h/wk"]
for i, h in enumerate(cols): hdr(s, 4, 1 + i, h)
s.column_dimensions["A"].width = 46; s.column_dimensions["B"].width = 14
for i in range(3, 14): s.column_dimensions[L(i)].width = 15
rr = 5
for f, proj, ref, ue in summary_rows:
    sh = f"'{f['sheet']}'!"
    tgt_row = None
    for j, scen in enumerate(SCEN):
        s.cell(rr, 1, f["name"] if j == 0 else "").font = BOLD
        s.cell(rr, 2, scen)
        vals = [
            (f"={sh}{ref[('startup_cost',j)]}", CUR),
            (f'=IF({proj[j]["breakeven"]}=999,"not in 36 mo",{proj[j]["breakeven"]})', MON),
            (f'=IF({proj[j]["payback"]}=999,"not in 36 mo",{proj[j]["payback"]})', MON),
            (f"=-MIN(0,{proj[j]['trough']})", CUR),
            (f"={proj[j]['y1_rev']}", CUR),
            (f"={proj[j]['m12_profit']}", CUR),
            (f"={proj[j]['m36_profit']}", CUR),
            (f"={proj[j]['m36_cust']}", NUM),
            (f"={sh}{ue[('ltvcac',j)]}", MULT),
            (None, NUM),
            (f"={sh}{ref[('owner_hours',j)]}", '0.0'),
        ]
        for k, (fm, fmt) in enumerate(vals):
            c = s.cell(rr, 3 + k, fm)
            c.number_format = fmt
            if fm and "!" in fm: c.font = GREEN
        rr += 1
    rr += 1
# fill "customers for $10k" by locating target row 3 ($10k) on each sheet: computed from the row layout
for idx, (f, proj, ref, ue) in enumerate(summary_rows):
    base_r = 5 + idx * 4
    # target table starts 2 rows after unit-econ block; recompute its row deterministically
    r_ue = 5 + len(PARAMS) + 2
    r_t = r_ue + 2 + 5 + 1
    row_10k = r_t + 2 + TARGETS.index(10000)
    for j in range(3):
        c = s.cell(base_r + j, 12, f"='{f['sheet']}'!{L(2+j)}{row_10k}"); c.font = GREEN; c.number_format = NUM
s.freeze_panes = "C5"
# Method sheet
m = wb.create_sheet("Method")
m.column_dimensions["A"].width = 120
for i, line in enumerate((__doc__ or "").strip().splitlines() + [""] + inp.get("method_notes", [])):
    m.cell(i + 1, 1, line).font = Font(name=F)
wb.save(OUT)
print("saved", OUT)
