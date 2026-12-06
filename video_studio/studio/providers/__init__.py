"""Direct API providers used when running headless (CI / cron) without MCP connectors.

Each provider needs an API key in the environment and network access to its host. When either is
missing, `available()` is False and callers fall back to the matching MCP tool (e.g. vidIQ
`vidiq_find_broll` for stock footage).
"""

from __future__ import annotations

from pathlib import Path

import requests

UA = "ai-video-studio/0.1 (+automation)"


class ProviderUnavailable(RuntimeError):
    pass


def download(url: str, dest: Path, timeout: int = 120) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=timeout, headers={"User-Agent": UA}) as r:
        r.raise_for_status()
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(1 << 16):
                f.write(chunk)
        tmp.replace(dest)
    return dest
