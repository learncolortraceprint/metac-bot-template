"""Project model: one folder per video, every decision and asset recorded as plain files.

Layout of projects/<slug>/:
    brief.yaml          channel, format, topic, angle, audience, constraints
    sources.json        factual claims and the sources that verify them
    script.md           narration script (one line per beat)
    storyboard.json     scenes: narration, duration, visual plan, sfx, on-screen text
    assets.json         provenance manifest: every media file, its licence and origin
    costs.json          every paid call (tool, units, credits / USD)
    publish.json        title, description, tags, disclosures (filled at packaging)
    assets/ audio/ build/   media
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from .config import FORMATS, PROJECTS_DIR

VISUAL_KINDS = {"stock", "ai", "image", "archive", "own", "graphic"}
# Visual kinds that are synthetic and therefore need an on-screen label when used as depiction.
SYNTHETIC_KINDS = {"ai"}


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "untitled"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class Asset:
    id: str
    path: str  # relative to the project folder
    kind: str  # video | image | audio
    source: str  # pexels | pixabay | vidiq-broll | elevenlabs | vidiq-gen | runway | own | ...
    license: str  # e.g. "Pexels License", "Pixabay Content License", "Generated (ElevenLabs ToS)"
    origin_url: str = ""
    creator: str = ""
    attribution: str = ""
    ai_generated: bool = False
    is_music: bool = False
    notes: str = ""
    added_at: str = field(default_factory=now_iso)


class Project:
    def __init__(self, root: Path):
        self.root = Path(root)

    # ---------- creation / loading ----------
    @classmethod
    def create(cls, topic: str, channel: str, fmt: str = "short", **brief: Any) -> "Project":
        if fmt not in FORMATS:
            raise ValueError(f"format must be one of {sorted(FORMATS)}")
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
        root = PROJECTS_DIR / f"{stamp}-{slugify(topic)}"
        if root.exists():
            raise FileExistsError(root)
        for sub in ("assets", "audio", "build"):
            (root / sub).mkdir(parents=True)
        p = cls(root)
        p.write_yaml(
            "brief.yaml",
            {
                "topic": topic,
                "channel": channel,
                "format": fmt,
                "created_at": now_iso(),
                "status": "brief",
                **brief,
            },
        )
        p.write_json("sources.json", {"claims": []})
        p.write_json("storyboard.json", {"scenes": []})
        p.write_json("assets.json", {"assets": []})
        p.write_json("costs.json", {"entries": []})
        return p

    # ---------- file helpers ----------
    def path(self, rel: str) -> Path:
        return self.root / rel

    def read_json(self, rel: str) -> dict:
        return json.loads(self.path(rel).read_text())

    def write_json(self, rel: str, data: dict) -> None:
        self.path(rel).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    def read_yaml(self, rel: str) -> dict:
        return yaml.safe_load(self.path(rel).read_text()) or {}

    def write_yaml(self, rel: str, data: dict) -> None:
        self.path(rel).write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True))

    @property
    def brief(self) -> dict:
        return self.read_yaml("brief.yaml")

    def set_status(self, status: str) -> None:
        b = self.brief
        b["status"] = status
        b["updated_at"] = now_iso()
        self.write_yaml("brief.yaml", b)

    # ---------- research ----------
    def add_claim(self, claim: str, sources: list[dict], verified: bool, note: str = "") -> None:
        """sources: [{"url":..., "title":..., "publisher":..., "accessed":...}]. A claim counts as
        verified only with >=2 independent sources or 1 primary source marked primary=True."""
        data = self.read_json("sources.json")
        data["claims"].append(
            {"claim": claim, "sources": sources, "verified": verified, "note": note, "at": now_iso()}
        )
        self.write_json("sources.json", data)

    # ---------- assets ----------
    def add_asset(self, asset: Asset) -> None:
        data = self.read_json("assets.json")
        data["assets"] = [a for a in data["assets"] if a["id"] != asset.id] + [asdict(asset)]
        self.write_json("assets.json", data)

    def assets(self) -> dict[str, dict]:
        return {a["id"]: a for a in self.read_json("assets.json")["assets"]}

    # ---------- costs ----------
    def log_cost(self, tool: str, action: str, credits: float = 0, usd: float = 0, note: str = "") -> None:
        data = self.read_json("costs.json")
        data["entries"].append(
            {"tool": tool, "action": action, "credits": credits, "usd": usd, "note": note, "at": now_iso()}
        )
        self.write_json("costs.json", data)

    def cost_summary(self) -> dict[str, dict[str, float]]:
        out: dict[str, dict[str, float]] = {}
        for e in self.read_json("costs.json")["entries"]:
            t = out.setdefault(e["tool"], {"credits": 0.0, "usd": 0.0})
            t["credits"] += e.get("credits", 0)
            t["usd"] += e.get("usd", 0)
        return out

    # ---------- storyboard ----------
    @property
    def scenes(self) -> list[dict]:
        return self.read_json("storyboard.json")["scenes"]

    def set_scenes(self, scenes: list[dict]) -> None:
        for i, s in enumerate(scenes):
            s.setdefault("id", f"s{i + 1:02d}")
            vis = s.get("visual", {})
            if vis.get("kind") not in VISUAL_KINDS:
                raise ValueError(f"scene {s['id']}: visual.kind must be one of {sorted(VISUAL_KINDS)}")
            if vis.get("kind") in SYNTHETIC_KINDS:
                # Default label; the QC step refuses a synthetic scene with the label removed
                # unless it is explicitly marked as non-depictive (abstract / illustrative).
                vis.setdefault("label", "AI-generated reenactment")
        self.write_json("storyboard.json", {"scenes": scenes})
