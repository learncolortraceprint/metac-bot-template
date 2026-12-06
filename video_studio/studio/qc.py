"""Quality control and compliance gate. Runs before anything is published.

Severity: "fail" blocks publishing; "warn" needs a human look; "info" is a note.
Checks
  technical   resolution, fps, duration, audio present, integrated loudness, true peak
  provenance  every used asset has source + licence; nothing is music; attributions collected
  honesty     synthetic depictions labelled; AI disclosure set in publish.json when AI is used;
              every factual claim in sources.json verified
  standards   content-standard keyword screen (for human review, not auto-judgement);
              deceptive-clickbait patterns in title/description
"""

from __future__ import annotations

import json
import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path

from .assemble import probe
from .config import FORMATS, TARGET_LUFS
from .project import SYNTHETIC_KINDS, Project, now_iso

# Topics that conflict with the channel's Islamic / halal content standard. A hit is a WARN for a
# human decision: words like "wine" can be legitimate (e.g. history of the Prophet's era trade).
SENSITIVE_TERMS = [
    "alcohol", "beer", "wine", "vodka", "whisky", "whiskey", "cocktail", "pork", "bacon", "ham ",
    "lard", "gelatin", "gambling", "casino", "betting", "lottery", "nightclub", "nudity", "lingerie",
    "dating app", "interest rate loan", "riba", "horoscope", "astrology", "fortune telling",
    "music video", "background music", "soundtrack",
]

CLICKBAIT_PATTERNS = [
    r"you won'?t believe", r"\bshocking\b", r"doctors hate", r"\b100% (?:proof|guaranteed)\b",
    r"gone wrong", r"\bnot clickbait\b", r"!!!", r"\bsecret (?:they|the government)\b",
]


@dataclass
class Finding:
    severity: str
    check: str
    message: str


def _loudness(path: Path) -> tuple[float | None, float | None]:
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    tail = p.stderr[p.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    return (float(i.group(1)) if i else None, float(tp.group(1)) if tp else None)


def run_qc(proj: Project, video: Path | None = None) -> dict:
    f: list[Finding] = []
    brief = proj.brief
    fmt = FORMATS[brief["format"]]
    board = proj.read_json("storyboard.json")
    scenes = board["scenes"]
    assets = proj.assets()
    video = video or proj.path("build/final.mp4")

    # ---------- technical ----------
    expected = sum(float(s["duration"]) for s in scenes)
    if not video.exists():
        f.append(Finding("fail", "technical", f"render missing: {video.name}"))
    else:
        info = probe(video)
        v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
        a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
        if not v or (int(v["width"]), int(v["height"])) != (fmt.width, fmt.height):
            f.append(Finding("fail", "technical", f"resolution {v and (v['width'], v['height'])} != {fmt.width}x{fmt.height}"))
        dur = float(info["format"]["duration"])
        if abs(dur - expected) > 0.5:
            f.append(Finding("fail", "technical", f"duration {dur:.2f}s vs storyboard {expected:.2f}s"))
        if fmt.max_seconds and dur > fmt.max_seconds:
            f.append(Finding("fail", "technical", f"{dur:.1f}s exceeds {fmt.name} max {fmt.max_seconds}s"))
        if not a:
            f.append(Finding("warn", "technical", "no audio stream"))
        else:
            lufs, tp = _loudness(video)
            if lufs is not None and abs(lufs - TARGET_LUFS) > 2:
                f.append(Finding("warn", "technical", f"integrated loudness {lufs} LUFS (target {TARGET_LUFS})"))
            if tp is not None and tp > -1.0:
                f.append(Finding("warn", "technical", f"true peak {tp} dBFS (should be <= -1.0)"))
            f.append(Finding("info", "technical", f"loudness {lufs} LUFS, peak {tp} dBFS, {dur:.2f}s"))

    # ---------- provenance ----------
    used_ids = {s["visual"].get("asset") for s in scenes}
    used_ids |= {fx["asset"] for s in scenes for fx in s.get("sfx", [])}
    used_ids |= {a["asset"] for a in board.get("ambience", [])}
    if board.get("narration"):
        used_ids.add(board["narration"]["asset"])
    attributions = []
    for aid in sorted(i for i in used_ids if i):
        a = assets.get(aid)
        if not a:
            f.append(Finding("fail", "provenance", f"asset {aid} used but not in manifest"))
            continue
        if not a.get("source") or not a.get("license"):
            f.append(Finding("fail", "provenance", f"asset {aid} lacks source/licence"))
        if a.get("is_music"):
            f.append(Finding("fail", "standards", f"asset {aid} is music (no background music policy)"))
        if a.get("attribution"):
            attributions.append(a["attribution"])
        if a.get("license", "").lower().startswith(("unknown", "youtube", "all rights")):
            f.append(Finding("fail", "provenance", f"asset {aid} licence '{a['license']}' does not permit reuse"))

    # ---------- honesty ----------
    ai_used = False
    for s in scenes:
        vis = s["visual"]
        a = assets.get(vis.get("asset"), {})
        synthetic = vis.get("kind") in SYNTHETIC_KINDS or a.get("ai_generated")
        if synthetic:
            ai_used = True
            if vis.get("kind") not in SYNTHETIC_KINDS:
                f.append(Finding("fail", "honesty", f"scene {s['id']}: AI asset marked as kind '{vis.get('kind')}'"))
            if not vis.get("non_depictive") and not vis.get("label"):
                f.append(Finding("fail", "honesty", f"scene {s['id']}: synthetic depiction without on-screen label"))
    claims = proj.read_json("sources.json")["claims"]
    for c in claims:
        if not c.get("verified"):
            f.append(Finding("fail", "accuracy", f"unverified claim: {c['claim'][:90]}"))
        elif len(c.get("sources", [])) < 2 and not any(s.get("primary") for s in c.get("sources", [])):
            f.append(Finding("warn", "accuracy", f"claim has a single non-primary source: {c['claim'][:80]}"))
    if not claims and brief.get("factual", True):
        f.append(Finding("fail", "accuracy", "no claims logged in sources.json for a factual video "
                                            "(set factual: false in brief.yaml for non-factual content)"))

    pub_path = proj.path("publish.json")
    pub = json.loads(pub_path.read_text()) if pub_path.exists() else {}
    if not pub:
        f.append(Finding("warn", "packaging", "publish.json missing (title/description/tags)"))
    if ai_used and not pub.get("ai_disclosure"):
        f.append(Finding("fail", "honesty", "AI footage used: set publish.json ai_disclosure=true "
                                          "(YouTube 'altered or synthetic content' setting)"))

    # ---------- standards ----------
    text_blob = " ".join(
        [s.get("narration", "") + " " + s.get("on_screen_text", "") for s in scenes]
        + [pub.get("title", ""), pub.get("description", "")]
    ).lower()
    for term in SENSITIVE_TERMS:
        if term in text_blob:
            f.append(Finding("warn", "standards", f"sensitive term '{term.strip()}' present: review against halal standard"))
    for pat in CLICKBAIT_PATTERNS:
        if re.search(pat, (pub.get("title", "") + " " + pub.get("description", "")).lower()):
            f.append(Finding("warn", "standards", f"clickbait pattern /{pat}/ in packaging"))
    title = pub.get("title", "")
    if title and sum(ch.isupper() for ch in title) > 0.6 * sum(ch.isalpha() for ch in title):
        f.append(Finding("warn", "standards", "title is mostly capitals"))
    if attributions and pub and not all(x in pub.get("description", "") for x in set(attributions)):
        f.append(Finding("warn", "provenance", "description is missing some stock attributions"))

    report = {
        "at": now_iso(),
        "video": str(video.relative_to(proj.root)) if video.is_relative_to(proj.root) else str(video),
        "passed": not any(x.severity == "fail" for x in f),
        "ai_used": ai_used,
        "attributions": sorted(set(attributions)),
        "findings": [asdict(x) for x in f],
    }
    proj.write_json("qc_report.json", report)
    if report["passed"]:
        proj.set_status("qc_passed")
    return report
