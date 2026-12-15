"""Merge analysis/skeptic_part*.json (+ lead reviews in analysis/lead_reviews.json) -> analysis/skeptic_verdicts.json.
Rules: worst verdict wins (eliminated > weakened > survives); largest extra_penalty wins; notes concatenated.
'promote' entries are advisory only (they don't change scores)."""
import json, glob, os
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analysis")
order = {"eliminated": 3, "weakened": 2, "survives": 1}
merged = {}
files = sorted(glob.glob(os.path.join(A, "skeptic_part*.json"))) + [os.path.join(A, "lead_reviews.json")]
for f in files:
    if not os.path.exists(f): continue
    tag = os.path.basename(f).replace(".json", "")
    for v in json.load(open(f)):
        if v.get("verdict") not in order: continue
        v = dict(v); v["notes"] = f"[{tag}] " + (v.get("notes") or "")
        m = merged.get(v["name"])
        if not m:
            merged[v["name"]] = v; continue
        m["notes"] += " | " + v["notes"]
        if order[v["verdict"]] > order[m["verdict"]]: m["verdict"] = v["verdict"]
        if (v.get("extra_penalty") or 0) > (m.get("extra_penalty") or 0):
            m["extra_penalty"], m["extra_penalty_reason"] = v["extra_penalty"], v.get("extra_penalty_reason")
        if v.get("fin_inputs"): m.setdefault("fin_inputs_all", []).append({tag: v["fin_inputs"]})
json.dump(list(merged.values()), open(os.path.join(A, "skeptic_verdicts.json"), "w"), indent=1, ensure_ascii=False)
print(len(merged), {k: sum(1 for v in merged.values() if v["verdict"] == k) for k in order})
