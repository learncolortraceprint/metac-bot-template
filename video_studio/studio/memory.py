"""Persistent project memory: plain files under memory/, versioned in git, mirrored to Google Drive.

memory/
  channels/<slug>.yaml      identity, audience, voice settings, visual style, do / don't
  content_standards.md      non-negotiable rules (read before every script)
  hooks.md                  hook library with measured results
  lessons.md                dated lessons learned, newest first
  performance.csv           one row per published video per check-in
  costs.csv                 one row per finished video
  prompts/*.md              reusable prompts (script, storyboard, AI shot, thumbnail)
  research/<topic>.md       reusable research dossiers with sources
"""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

import yaml

from .config import MEMORY_DIR
from .project import Project, now_iso

PERF_FIELDS = ["date", "project", "channel", "platform", "video_id", "title", "format", "hours_since_publish",
               "views", "likes", "comments", "avg_view_pct", "ctr_pct", "subs_gained", "notes"]
COST_FIELDS = ["date", "project", "channel", "format", "seconds", "vidiq_credits", "elevenlabs_credits",
               "firecrawl_credits", "other_usd", "notes"]


def _append_csv(path: Path, fields: list[str], row: dict) -> None:
    new = not path.exists()
    with open(path, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(row)


def channel_profile(channel: str) -> dict:
    p = MEMORY_DIR / "channels" / f"{channel}.yaml"
    if not p.exists():
        raise FileNotFoundError(f"no channel profile {p.name}; create one from channels/_template.yaml")
    return yaml.safe_load(p.read_text())


def record_performance(**row) -> None:
    row.setdefault("date", date.today().isoformat())
    _append_csv(MEMORY_DIR / "performance.csv", PERF_FIELDS, row)


def record_costs(proj: Project, seconds: float, notes: str = "") -> dict:
    summ = proj.cost_summary()
    row = {
        "date": date.today().isoformat(),
        "project": proj.root.name,
        "channel": proj.brief["channel"],
        "format": proj.brief["format"],
        "seconds": round(seconds, 1),
        "vidiq_credits": summ.get("vidiq", {}).get("credits", 0),
        "elevenlabs_credits": summ.get("elevenlabs", {}).get("credits", 0),
        "firecrawl_credits": summ.get("firecrawl", {}).get("credits", 0),
        "other_usd": round(sum(v["usd"] for v in summ.values()), 2),
        "notes": notes,
    }
    _append_csv(MEMORY_DIR / "costs.csv", COST_FIELDS, row)
    return row


def add_lesson(text: str, channel: str = "all", evidence: str = "") -> None:
    p = MEMORY_DIR / "lessons.md"
    head, _, body = p.read_text().partition("<!-- entries -->")
    entry = f"\n- **{date.today().isoformat()}** [{channel}] {text}" + (f" _Evidence: {evidence}_" if evidence else "")
    p.write_text(head + "<!-- entries -->" + entry + body)


def add_hook(hook: str, channel: str, project: str, result: str = "pending") -> None:
    with open(MEMORY_DIR / "hooks.md", "a") as fh:
        fh.write(f"| {date.today().isoformat()} | {channel} | {hook.replace('|', '/')} | {project} | {result} |\n")


def briefing(channel: str, n_lessons: int = 12) -> str:
    """Context pack loaded at the start of every new video so it builds on past work."""
    prof = channel_profile(channel)
    lessons = [ln for ln in (MEMORY_DIR / "lessons.md").read_text().splitlines()
               if ln.startswith("- **") and (f"[{channel}]" in ln or "[all]" in ln)][:n_lessons]
    hooks = [ln for ln in (MEMORY_DIR / "hooks.md").read_text().splitlines()
             if ln.startswith("| 20") and f"| {channel} |" in ln][-10:]
    perf_path = MEMORY_DIR / "performance.csv"
    perf = []
    if perf_path.exists():
        rows = [r for r in csv.DictReader(open(perf_path)) if r["channel"] == channel]
        rows.sort(key=lambda r: float(r.get("views") or 0), reverse=True)
        perf = [f"{r['views']:>8} views  {r['title']}" for r in rows[:5]]
    parts = [
        f"# Briefing for {prof.get('name', channel)} ({now_iso()})",
        "## Channel profile",
        yaml.safe_dump(prof, sort_keys=False, allow_unicode=True),
        "## Content standards: see memory/content_standards.md (binding)",
        "## Recent lessons",
        *(lessons or ["(none yet)"]),
        "## Hooks tried",
        *(hooks or ["(none yet)"]),
        "## Top performers",
        *(perf or ["(no performance data yet)"]),
    ]
    return "\n".join(parts)
