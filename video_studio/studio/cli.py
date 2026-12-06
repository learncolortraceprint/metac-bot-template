"""Command line: python -m studio <command>

  doctor                         audit local tools, keys and network reachability
  new TOPIC --channel C [--format short|long|reel|square]
  briefing CHANNEL               print memory context pack for a new video
  stock QUERY [--orientation portrait|landscape]   search Pexels/Pixabay (needs keys)
  fetch PROJECT URL --id ID --kind video|image|audio --source S --license L [--creator X --attribution Y --ai --music]
  assemble PROJECT [--no-burn]   render build/final.mp4 + .srt
  qc PROJECT                     run the QC/compliance gate
  finish PROJECT                 record costs to memory (after QC passes)
  perf ...                       append a performance row
  lesson TEXT [--channel C] [--evidence E]
  puzzle --channel C --odd X --crowd Y --title T [--seed N --cols 7 --rows 10 --footer F]
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

import requests

from . import config
from .assemble import assemble, media_duration
from .memory import add_lesson, briefing, record_costs, record_performance
from .project import Asset, Project
from .providers import download
from .providers.stock import ProviderUnavailable, search_videos
from .qc import run_qc

PROBE_HOSTS = {
    "api.pexels.com": "Pexels",
    "pixabay.com": "Pixabay",
    "www.googleapis.com": "YouTube Data API",
    "api.elevenlabs.io": "ElevenLabs REST",
}


def _proj(arg: str) -> Project:
    p = Path(arg)
    if not p.exists():
        p = config.PROJECTS_DIR / arg
    if not (p / "brief.yaml").exists():
        sys.exit(f"not a project: {arg}")
    return Project(p)


def cmd_doctor(_a) -> int:
    ok = True
    print("Local tools")
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        ver = subprocess.run([tool, "-version"], capture_output=True, text=True).stdout.split("\n")[0] if path else ""
        print(f"  {'OK ' if path else 'MISSING'} {tool:8} {ver[:60]}")
        ok &= bool(path)
    print("API keys (values never shown)")
    for k, v in config.status().items():
        print(f"  {'set    ' if v else 'not set'} {k:20} {config.KNOWN_KEYS[k]}")
    print("Network reachability from this machine")
    for host, name in PROBE_HOSTS.items():
        try:
            requests.head(f"https://{host}/", timeout=8)
            state = "reachable"
        except requests.RequestException as e:
            state = f"BLOCKED ({e.__class__.__name__})"
        print(f"  {host:22} {name:18} {state}")
    print("MCP connectors are checked from Claude (see memory/tool_matrix.md).")
    return 0 if ok else 1


def cmd_new(a) -> int:
    p = Project.create(a.topic, a.channel, a.format)
    print(p.root)
    return 0


def cmd_briefing(a) -> int:
    print(briefing(a.channel))
    return 0


def cmd_stock(a) -> int:
    try:
        hits = search_videos(a.query, a.orientation, a.min_duration)
    except ProviderUnavailable as e:
        print(f"unavailable: {e}")
        return 2
    print(json.dumps([asdict(h) for h in hits[: a.limit]], indent=2))
    return 0


def cmd_fetch(a) -> int:
    p = _proj(a.project)
    ext = Path(a.url.split("?")[0]).suffix or {"video": ".mp4", "image": ".jpg", "audio": ".mp3"}[a.kind]
    rel = f"{'audio' if a.kind == 'audio' else 'assets'}/{a.id}{ext}"
    download(a.url, p.path(rel))
    p.add_asset(Asset(id=a.id, path=rel, kind=a.kind, source=a.source, license=a.license, origin_url=a.page or a.url,
                      creator=a.creator, attribution=a.attribution, ai_generated=a.ai, is_music=a.music))
    print(rel)
    return 0


def cmd_assemble(a) -> int:
    out = assemble(_proj(a.project), burn_captions=not a.no_burn)
    print(out)
    return 0


def cmd_qc(a) -> int:
    r = run_qc(_proj(a.project))
    for x in r["findings"]:
        print(f"  [{x['severity'].upper():4}] {x['check']:11} {x['message']}")
    print("PASSED" if r["passed"] else "FAILED")
    return 0 if r["passed"] else 1


def cmd_finish(a) -> int:
    p = _proj(a.project)
    qc = p.read_json("qc_report.json") if p.path("qc_report.json").exists() else {}
    if not qc.get("passed"):
        sys.exit("QC has not passed; run `qc` first")
    row = record_costs(p, media_duration(p.path("build/final.mp4")), a.notes)
    p.set_status("ready_to_publish")
    print(json.dumps(row, indent=2))
    return 0


def cmd_perf(a) -> int:
    record_performance(project=a.project, channel=a.channel, platform=a.platform, video_id=a.video_id,
                       title=a.title, format=a.format, hours_since_publish=a.hours, views=a.views,
                       likes=a.likes, comments=a.comments, avg_view_pct=a.avg_view_pct, ctr_pct=a.ctr,
                       subs_gained=a.subs, notes=a.notes)
    return 0


def cmd_lesson(a) -> int:
    add_lesson(a.text, a.channel, a.evidence)
    return 0


def cmd_puzzle(a) -> int:
    from .puzzle import PuzzleSpec, make_project
    spec = PuzzleSpec(odd=a.odd, crowd=a.crowd, title=a.title, cols=a.cols, rows=a.rows, seed=a.seed,
                      footer=a.footer, search_seconds=a.seconds)
    proj = make_project(spec, a.channel)
    print(proj.root)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="studio")
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("doctor").set_defaults(fn=cmd_doctor)
    n = sp.add_parser("new"); n.add_argument("topic"); n.add_argument("--channel", required=True)
    n.add_argument("--format", default="short", choices=sorted(config.FORMATS)); n.set_defaults(fn=cmd_new)
    b = sp.add_parser("briefing"); b.add_argument("channel"); b.set_defaults(fn=cmd_briefing)
    s = sp.add_parser("stock"); s.add_argument("query"); s.add_argument("--orientation")
    s.add_argument("--min-duration", type=float, default=0); s.add_argument("--limit", type=int, default=8)
    s.set_defaults(fn=cmd_stock)
    f = sp.add_parser("fetch")
    for x in ("project", "url"):
        f.add_argument(x)
    for x in ("--id", "--source", "--license"):
        f.add_argument(x, required=True)
    f.add_argument("--kind", required=True, choices=["video", "image", "audio"])
    for x in ("--creator", "--attribution", "--page"):
        f.add_argument(x, default="")
    f.add_argument("--ai", action="store_true"); f.add_argument("--music", action="store_true")
    f.set_defaults(fn=cmd_fetch)
    s = sp.add_parser("assemble"); s.add_argument("project"); s.add_argument("--no-burn", action="store_true")
    s.set_defaults(fn=cmd_assemble)
    q = sp.add_parser("qc"); q.add_argument("project"); q.set_defaults(fn=cmd_qc)
    fi = sp.add_parser("finish"); fi.add_argument("project"); fi.add_argument("--notes", default="")
    fi.set_defaults(fn=cmd_finish)
    pf = sp.add_parser("perf")
    for x in ("project", "channel", "platform", "video_id", "title", "format"):
        pf.add_argument(f"--{x}", required=x in ("channel", "platform", "video_id"), default="")
    for x in ("hours", "views", "likes", "comments", "avg_view_pct", "ctr", "subs"):
        pf.add_argument(f"--{x}", type=float, default=None)
    pf.add_argument("--notes", default=""); pf.set_defaults(fn=cmd_perf)
    le = sp.add_parser("lesson"); le.add_argument("text"); le.add_argument("--channel", default="all")
    le.add_argument("--evidence", default=""); le.set_defaults(fn=cmd_lesson)
    pz = sp.add_parser("puzzle")
    for x in ("--channel", "--odd", "--crowd", "--title"):
        pz.add_argument(x, required=True)
    pz.add_argument("--cols", type=int, default=7); pz.add_argument("--rows", type=int, default=10)
    pz.add_argument("--seed", type=int, default=None); pz.add_argument("--footer", default="")
    pz.add_argument("--seconds", type=float, default=6.0); pz.set_defaults(fn=cmd_puzzle)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    raise SystemExit(main())
