"""(Re)build RESEARCH_DATABASE.sqlite from schema + seeds + every staging/*.jsonl file.

Idempotent: safe to re-run any time research is added (resumable research).
Staging record kinds (field "kind", default "business"):
  business  -> businesses table   (requires name + source_url)
  niche     -> niches table       (requires name)
  model     -> business_models    (requires model_id + name)
  source    -> sources table      (requires name)
Unknown keys are folded into the notes column so nothing collected is lost.
"""
import json, sqlite3, glob, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "deliverables", "RESEARCH_DATABASE.sqlite")
today = datetime.date.today().isoformat()

def cols(con, table):
    return [r[1] for r in con.execute(f"PRAGMA table_info({table})")]

def upsert(con, table, rec, required):
    if any(not rec.get(k) for k in required):
        return False
    c = cols(con, table)
    extra = {k: v for k, v in rec.items() if k not in c and k != "kind" and v not in (None, "")}
    row = {k: v for k, v in rec.items() if k in c}
    if extra and "notes" in c:
        row["notes"] = "; ".join(filter(None, [row.get("notes"), json.dumps(extra, ensure_ascii=False)]))
    for k, v in list(row.items()):
        if isinstance(v, (list, dict)):
            row[k] = json.dumps(v, ensure_ascii=False)
    if table == "opportunities":
        subs = ["s_profit","s_automation","s_wtp","s_recurring","s_capital","s_cac","s_time_to_rev","s_defensibility"]
        if all(isinstance(row.get(k), (int, float)) for k in subs):
            row["total_score"] = round(sum(row[k] for k in subs) - (row.get("penalty") or 0), 1)
    if table == "businesses":
        row.setdefault("collected_on", today)
    keys = list(row)
    con.execute(
        f"INSERT OR REPLACE INTO {table} ({','.join(keys)}) VALUES ({','.join('?'*len(keys))})",
        [row[k] for k in keys])
    return True

def main():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    con.executescript(open(os.path.join(ROOT, "scripts", "schema.sql")).read())
    counts, bad = {}, 0
    files = sorted(glob.glob(os.path.join(ROOT, "seeds", "*.jsonl"))) + \
            sorted(glob.glob(os.path.join(ROOT, "staging", "*.jsonl")))
    spec = {"business": ("businesses", ["name", "source_url"]),
            "niche": ("niches", ["name"]),
            "model": ("business_models", ["model_id", "name"]),
            "source": ("sources", ["name"]),
            "opportunity": ("opportunities", ["name"])}
    # models first so foreign keys resolve
    lines = []
    for f in files:
        for ln in open(f):
            ln = ln.strip()
            if not ln:
                continue
            try:
                rec = json.loads(ln)
            except json.JSONDecodeError:
                bad += 1
                continue
            lines.append(rec)
    lines.sort(key=lambda r: 0 if r.get("kind") == "model" else 1)
    con.execute("PRAGMA foreign_keys = OFF")  # tolerate model ids that a seed has not defined yet
    for rec in lines:
        kind = rec.get("kind", "business")
        table, req = spec.get(kind, spec["business"])
        ok = upsert(con, table, rec, req)
        counts[table] = counts.get(table, 0) + ok
        bad += (not ok)
    con.commit()
    for t in ["business_models", "niches", "businesses", "sources", "opportunities"]:
        n = con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        print(f"{t:16s} {n}")
    print(f"skipped/invalid records: {bad}")
    con.close()

if __name__ == "__main__":
    main()
