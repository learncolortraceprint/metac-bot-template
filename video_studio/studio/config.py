"""Configuration. Secrets come only from environment variables (or an untracked .env file).

Nothing in this module ever prints or logs a secret value; `status()` reports only set / not set.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

STUDIO_ROOT = Path(__file__).resolve().parent.parent
PROJECTS_DIR = STUDIO_ROOT / "projects"
MEMORY_DIR = STUDIO_ROOT / "memory"

# Key name -> what it unlocks. Keys are optional: each provider degrades gracefully.
KNOWN_KEYS = {
    "PEXELS_API_KEY": "Pexels stock video/photo search (free; https://www.pexels.com/api/)",
    "PIXABAY_API_KEY": "Pixabay stock video/photo search (free; https://pixabay.com/api/docs/)",
    "YOUTUBE_API_KEY": "YouTube Data API v3 public reads (free quota; Google Cloud console)",
    "ELEVENLABS_API_KEY": "Direct ElevenLabs REST fallback (the MCP connector is preferred)",
}


def _load_dotenv() -> None:
    env_file = STUDIO_ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()


def get_key(name: str) -> str | None:
    val = os.environ.get(name, "").strip()
    return val or None


@dataclass(frozen=True)
class Formats:
    """Output presets. All platforms here want H.264/AAC MP4."""

    name: str
    width: int
    height: int
    fps: int = 30
    max_seconds: int | None = None


FORMATS = {
    "short": Formats("short", 1080, 1920, 30, 180),  # YouTube Shorts (up to 3 min), TikTok, Reels
    "reel": Formats("reel", 1080, 1920, 30, 90),
    "long": Formats("long", 1920, 1080, 30, None),
    "square": Formats("square", 1080, 1080, 30, None),
}

# Platform loudness target (YouTube/TikTok normalise to about -14 LUFS integrated).
TARGET_LUFS = -14.0
TRUE_PEAK_DB = -1.5


def status() -> dict[str, bool]:
    return {k: get_key(k) is not None for k in KNOWN_KEYS}
