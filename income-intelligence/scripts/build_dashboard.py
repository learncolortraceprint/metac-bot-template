"""Generate dashboard/index.html: a self-contained, offline, filterable dashboard over the research DB.
Run after scripts/rebuild_all.sh.  Open the file in any browser (no server, no CDN)."""
import sqlite3, os, json, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
con = sqlite3.connect(os.path.join(ROOT, "deliverables", "RESEARCH_DATABASE.sqlite"))

def rows(sql):
    df = pd.read_sql(sql, con)
    return json.loads(df.to_json(orient="records"))

opps = rows("""SELECT opp_id,name,model_id,niche,thesis,customer,offer,price_point,primary_channel,
  s_profit,s_automation,s_wtp,s_recurring,s_capital,s_cac,s_time_to_rev,s_defensibility,penalty,penalty_reasons,
  total_score,confidence,skeptic_verdict,skeptic_notes,key_risks,market_trend,evidence_business_ids
  FROM opportunities ORDER BY total_score DESC""")
biz = rows("""SELECT business_id,name,url,model_id,niche,problem_solved,monthly_revenue_usd,mrr_usd,monthly_profit_usd,
  revenue_evidence,profit_evidence,owner_hours_week,asking_price_usd,status,failure_reason,confidence,halal_ok,source_url,source_date
  FROM v_businesses""")
models = rows("SELECT * FROM business_models")
ev = pd.read_csv(os.path.join(ROOT, "analysis", "model_evidence.csv"))
evid = json.loads(ev.to_json(orient="records"))
stats = dict(
    businesses=len(biz), halal_excluded=sum(1 for b in biz if b["halal_ok"] == 0),
    verified=sum(1 for b in biz if b["revenue_evidence"] == "verified"),
    with_profit=sum(1 for b in biz if b["monthly_profit_usd"] is not None),
    failures=sum(1 for b in biz if b["status"] in ("failed", "shut_down")),
    niches=con.execute("SELECT COUNT(*) FROM niches").fetchone()[0],
    models=len(models), opportunities=len(opps))
data = json.dumps(dict(opps=opps, biz=biz, evid=evid, stats=stats), ensure_ascii=False).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Income Intelligence Dashboard</title>
<style>
.viz-root{color-scheme:light;--surface-0:#f7f7f5;--surface-1:#ffffff;--border:#e2e2df;--text-primary:#191919;--text-secondary:#666666;
 --series-1:#257de0;--good:#008a17;--warn:#b26b00;--bad:#c62828;--grid:#ececea;--chip:#f0f0ee}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-0:#111;--surface-1:#191919;
 --border:#2e2e2e;--text-primary:#efefef;--text-secondary:#9c9c9c;--series-1:#338ced;--good:#0aac23;--warn:#d28e05;--bad:#eb6263;--grid:#262626;--chip:#242424}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-0:#111;--surface-1:#191919;--border:#2e2e2e;--text-primary:#efefef;
 --text-secondary:#9c9c9c;--series-1:#338ced;--good:#0aac23;--warn:#d28e05;--bad:#eb6263;--grid:#262626;--chip:#242424}
*{box-sizing:border-box}body{margin:0}
.viz-root{font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--surface-0);color:var(--text-primary);min-height:100vh;padding:24px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 10px}.sub{color:var(--text-secondary);margin:0 0 16px;max-width:900px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.tile{background:var(--surface-1);border:1px solid var(--border);border-radius:10px;padding:12px 14px}
.tile .v{font-size:24px;font-weight:600;font-variant-numeric:tabular-nums}.tile .l{color:var(--text-secondary);font-size:12px}
.filters{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 12px}
select,input{font:inherit;color:var(--text-primary);background:var(--surface-1);border:1px solid var(--border);border-radius:8px;padding:6px 8px}
.card{background:var(--surface-1);border:1px solid var(--border);border-radius:10px;padding:14px;overflow:auto}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--grid);vertical-align:top}
th{color:var(--text-secondary);font-weight:600;font-size:12px;cursor:pointer;white-space:nowrap;position:sticky;top:0;background:var(--surface-1)}
td.n,th.n{text-align:right}tr.row:hover{background:var(--chip)}
.pill{display:inline-block;padding:1px 8px;border-radius:999px;background:var(--chip);font-size:12px;color:var(--text-primary)}
.ok::before{content:"✓ ";color:var(--good)}.weak::before{content:"▲ ";color:var(--warn)}.out::before{content:"✕ ";color:var(--bad)}
.detail{color:var(--text-secondary);font-size:13px;padding:6px 8px 12px}
.bar-row{display:grid;grid-template-columns:minmax(160px,340px) 1fr 44px;gap:10px;align-items:center;height:26px}
.bar-label{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px}
.bar-track{position:relative;height:26px;display:flex;align-items:center}
.bar{height:12px;background:var(--series-1);border-radius:0 4px 4px 0}
.bar-val{font-size:12px;color:var(--text-secondary);text-align:right}
#tip{position:fixed;pointer-events:none;background:var(--surface-1);color:var(--text-primary);border:1px solid var(--border);
 border-radius:8px;padding:8px 10px;font-size:12px;box-shadow:0 4px 16px rgba(0,0,0,.15);display:none;max-width:320px;z-index:9}
#tip table td{padding:1px 6px;border:0}
.toggle{margin-left:auto}.note{color:var(--text-secondary);font-size:12px;margin-top:8px}
</style></head>
<body><div class="viz-root">
<div style="display:flex;align-items:baseline;gap:12px"><h1>Income Intelligence Dashboard</h1>
<button class="toggle" onclick="toggleTheme()" style="font:inherit;background:var(--surface-1);color:var(--text-primary);border:1px solid var(--border);border-radius:8px;padding:4px 10px">Theme</button></div>
<p class="sub">Research only. No figures are invented: every business figure is labelled verified, broker-listed, founder-reported or a third-party estimate. Revenue is not profit. Scores follow SCORING_RUBRIC.md, with penalties already subtracted.</p>
<div class="tiles" id="tiles"></div>

<h2>Opportunities: total score (out of 100, after penalties)</h2>
<div class="filters">
 <select id="oModel"><option value="">All models</option></select>
 <select id="oVerdict"><option value="">All skeptic verdicts</option><option>survives</option><option>weakened</option><option>eliminated</option><option value="__none">not reviewed</option></select>
 <select id="oConf"><option value="">Any confidence</option><option>high</option><option>medium</option><option>low</option></select>
 <label>Min score <input id="oMin" type="number" value="0" style="width:70px"></label>
 <input id="oQ" placeholder="Search opportunities…" style="min-width:220px">
 <span class="note" id="oCount"></span>
</div>
<div class="card"><div id="bars"></div></div>
<div class="card" style="margin-top:10px;max-height:620px"><table id="oTable"></table></div>

<h2>Evidence by business model</h2>
<p class="note">These medians come from public examples, which over-represent winners and businesses listed for sale, so expect real outcomes to be lower. In the base rates, the median indie SaaS makes about $145/mo of recurring revenue (see BENCHMARKS.md).</p>
<div class="card" style="max-height:480px"><table id="mTable"></table></div>

<h2>Business evidence (deduplicated)</h2>
<div class="filters">
 <select id="bModel"><option value="">All models</option></select>
 <select id="bEv"><option value="">Any evidence</option><option>verified</option><option>broker_listed</option><option>founder_reported</option><option>third_party_est</option></select>
 <select id="bStatus"><option value="">Any status</option><option>active</option><option>for_sale</option><option>sold</option><option>failed</option><option>shut_down</option></select>
 <label><input type="checkbox" id="bHalal" checked> Hide halal-excluded</label>
 <label>Min revenue $/mo <input id="bMin" type="number" value="0" style="width:90px"></label>
 <label>Has profit figure <input type="checkbox" id="bProf"></label>
 <input id="bQ" placeholder="Search businesses…" style="min-width:220px">
 <span class="note" id="bCount"></span>
</div>
<div class="card" style="max-height:640px"><table id="bTable"></table></div>
<div id="tip"></div>
</div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent);
const $=id=>document.getElementById(id);
const fmt=v=>v==null?'—':(Math.abs(v)>=1000?'$'+Math.round(v).toLocaleString():'$'+Math.round(v));
const esc=s=>s==null?'':String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function toggleTheme(){const r=document.documentElement;const cur=r.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');r.dataset.theme=cur==='dark'?'light':'dark';}
const S=D.stats;
$('tiles').innerHTML=[['Businesses (unique)',S.businesses],['Payment-verified revenue',S.verified],['With profit figure',S.with_profit],
 ['Failures / shut-downs',S.failures],['Halal-excluded',S.halal_excluded],['Niches',S.niches],['Business models',S.models],['Opportunities scored',S.opportunities]]
 .map(([l,v])=>`<div class="tile"><div class="v">${v.toLocaleString()}</div><div class="l">${l}</div></div>`).join('');
const models=[...new Set(D.biz.map(b=>b.model_id).concat(D.opps.map(o=>o.model_id)))].filter(Boolean).sort();
for(const id of ['oModel','bModel']) $(id).innerHTML+=models.map(m=>`<option>${m}</option>`).join('');
const SUB=[['s_profit','Profit',25],['s_automation','Automation',25],['s_wtp','Willingness to pay',15],['s_recurring','Recurring',10],
 ['s_capital','Capital',10],['s_cac','Acquisition',5],['s_time_to_rev','Time to revenue',5],['s_defensibility','Defensibility',5]];
const verdictCls=v=>v==='survives'?'ok':v==='weakened'?'weak':v==='eliminated'?'out':'';
let oSort={k:'total_score',d:-1},bSort={k:'monthly_revenue_usd',d:-1};
function sorter(s){return (a,b)=>{const x=a[s.k],y=b[s.k];if(x==null)return 1;if(y==null)return -1;return (x>y?1:x<y?-1:0)*s.d;}}
function oFiltered(){const m=$('oModel').value,v=$('oVerdict').value,c=$('oConf').value,min=+$('oMin').value||0,q=$('oQ').value.toLowerCase();
 return D.opps.filter(o=>(!m||o.model_id===m)&&(!v||(v==='__none'?!o.skeptic_verdict:o.skeptic_verdict===v))&&(!c||o.confidence===c)
  &&(o.total_score??0)>=min&&(!q||JSON.stringify(o).toLowerCase().includes(q)));}
function tipHTML(o){return `<b>${esc(o.name)}</b><table>${SUB.map(([k,l,mx])=>`<tr><td>${l}</td><td style="text-align:right">${o[k]??'—'} / ${mx}</td></tr>`).join('')}
 <tr><td>Penalty</td><td style="text-align:right">−${o.penalty??0}</td></tr><tr><td><b>Total</b></td><td style="text-align:right"><b>${o.total_score??'—'}</b></td></tr></table>
 ${o.penalty_reasons?`<div style="margin-top:4px;color:var(--text-secondary)">${esc(o.penalty_reasons)}</div>`:''}`;}
const tip=$('tip');
function showTip(e,html){tip.innerHTML=html;tip.style.display='block';const x=Math.min(e.clientX+14,innerWidth-340);tip.style.left=x+'px';tip.style.top=(e.clientY+14)+'px';}
function renderOpps(){const list=oFiltered().sort(sorter(oSort));$('oCount').textContent=`${list.length} shown`;
 const top=[...list].sort((a,b)=>(b.total_score??0)-(a.total_score??0)).slice(0,25);
 $('bars').innerHTML=top.length?top.map((o,i)=>`<div class="bar-row" data-i="${i}"><div class="bar-label" title="${esc(o.name)}">${esc(o.name)}</div>
  <div class="bar-track"><div class="bar" style="width:${Math.max(0,o.total_score??0)}%"></div></div><div class="bar-val">${o.total_score??'—'}</div></div>`).join('')
  +`<div class="note">Top ${top.length} of the current filter. Hover a bar for its sub-scores.</div>`:'<div class="note">No opportunities match.</div>';
 [...$('bars').querySelectorAll('.bar-row')].forEach(r=>{const o=top[+r.dataset.i];r.onmousemove=e=>showTip(e,tipHTML(o));r.onmouseleave=()=>tip.style.display='none';});
 const cols=[['name','Opportunity'],['model_id','Model'],['total_score','Score','n'],['s_profit','Profit','n'],['s_automation','Autom.','n'],['s_wtp','WTP','n'],
  ['penalty','Penalty','n'],['confidence','Conf.'],['skeptic_verdict','Skeptic'],['price_point','Price']];
 $('oTable').innerHTML=`<tr>${cols.map(([k,l,c])=>`<th class="${c||''}" data-k="${k}">${l}${oSort.k===k?(oSort.d>0?' ↑':' ↓'):''}</th>`).join('')}</tr>`+
  list.map((o,i)=>`<tr class="row" data-i="${i}">${cols.map(([k,,c])=>`<td class="${c||''}">${k==='skeptic_verdict'&&o[k]?`<span class="pill ${verdictCls(o[k])}">${o[k]}</span>`:esc(o[k]??'—')}</td>`).join('')}</tr>
  <tr style="display:none" data-d="${i}"><td colspan="${cols.length}" class="detail"><b>Thesis:</b> ${esc(o.thesis)}<br><b>Customer:</b> ${esc(o.customer)} · <b>Offer:</b> ${esc(o.offer)} · <b>Channel:</b> ${esc(o.primary_channel)}<br>
  <b>Trend:</b> ${esc(o.market_trend)}<br><b>Risks:</b> ${esc(o.key_risks)}<br><b>Penalties:</b> ${esc(o.penalty_reasons)}<br><b>Skeptic:</b> ${esc(o.skeptic_notes)}<br><b>Evidence business_ids:</b> ${esc(o.evidence_business_ids)}</td></tr>`).join('');
 $('oTable').querySelectorAll('th').forEach(th=>th.onclick=()=>{const k=th.dataset.k;oSort={k,d:oSort.k===k?-oSort.d:-1};renderOpps();});
 $('oTable').querySelectorAll('tr.row').forEach(tr=>tr.onclick=()=>{const d=$('oTable').querySelector(`[data-d="${tr.dataset.i}"]`);d.style.display=d.style.display==='none'?'':'none';});}
function renderModels(){const cols=[['model_id','Model'],['n','Examples','n'],['n_verified_rev','Verified','n'],['n_failed','Failed','n'],['median_rev_usd_mo','Median rev/mo','n'],
 ['n_rev_ge_5k','≥$5k/mo','n'],['median_margin','Median margin','n'],['n_with_margin','n (margin)','n'],['median_owner_hours','Median h/wk','n'],['median_ask_multiple_annual_profit','Ask × annual profit','n']];
 $('mTable').innerHTML=`<tr>${cols.map(([k,l,c])=>`<th class="${c||''}">${l}</th>`).join('')}</tr>`+D.evid.map(r=>`<tr class="row">${cols.map(([k,,c])=>{let v=r[k];
  if(k==='median_rev_usd_mo')v=fmt(v);else if(k==='median_margin')v=v==null?'—':Math.round(v*100)+'%';else if(v==null)v='—';return `<td class="${c||''}">${esc(v)}</td>`}).join('')}</tr>`).join('');}
function renderBiz(){const m=$('bModel').value,e=$('bEv').value,s=$('bStatus').value,h=$('bHalal').checked,min=+$('bMin').value||0,p=$('bProf').checked,q=$('bQ').value.toLowerCase();
 const list=D.biz.filter(b=>(!m||b.model_id===m)&&(!e||b.revenue_evidence===e)&&(!s||b.status===s)&&(!h||b.halal_ok!==0)&&((b.monthly_revenue_usd??0)>=min)
  &&(!p||b.monthly_profit_usd!=null)&&(!q||(b.name+' '+(b.niche||'')+' '+(b.problem_solved||'')).toLowerCase().includes(q))).sort(sorter(bSort));
 $('bCount').textContent=`${list.length} shown`;const shown=list.slice(0,600);
 const cols=[['name','Business'],['model_id','Model'],['niche','Niche'],['monthly_revenue_usd','Rev/mo','n'],['monthly_profit_usd','Profit/mo','n'],['revenue_evidence','Evidence'],
  ['owner_hours_week','h/wk','n'],['asking_price_usd','Asking','n'],['status','Status'],['confidence','Conf.'],['source_url','Source']];
 $('bTable').innerHTML=`<tr>${cols.map(([k,l,c])=>`<th class="${c||''}" data-k="${k}">${l}${bSort.k===k?(bSort.d>0?' ↑':' ↓'):''}</th>`).join('')}</tr>`+shown.map(b=>`<tr class="row" title="${esc(b.problem_solved||b.failure_reason||'')}">${cols.map(([k,,c])=>{let v=b[k];
  if(['monthly_revenue_usd','monthly_profit_usd','asking_price_usd'].includes(k))v=fmt(v);else if(k==='source_url')return `<td><a href="${esc(v)}" target="_blank" rel="noopener" style="color:var(--series-1)">link</a></td>`;else if(v==null)v='—';
  return `<td class="${c||''}">${esc(v)}</td>`}).join('')}</tr>`).join('')+(list.length>600?`<tr><td colspan="${cols.length}" class="note">Showing the first 600 of ${list.length}. Narrow the filters to see the rest.</td></tr>`:'');
 $('bTable').querySelectorAll('th').forEach(th=>th.onclick=()=>{const k=th.dataset.k;bSort={k,d:bSort.k===k?-bSort.d:-1};renderBiz();});}
['oModel','oVerdict','oConf','oMin','oQ'].forEach(id=>$(id).oninput=renderOpps);
['bModel','bEv','bStatus','bHalal','bMin','bProf','bQ'].forEach(id=>$(id).oninput=renderBiz);
renderOpps();renderModels();renderBiz();
</script></body></html>"""
out = os.path.join(ROOT, "dashboard", "index.html")
open(out, "w").write(HTML.replace("__DATA__", data))
print(f"dashboard -> {out} ({os.path.getsize(out)//1024} KB): {stats}")
