"""Pexels and Pixabay stock search, normalised to one result shape with licence + attribution.

Docs verified 2026-12:
  Pexels  https://www.pexels.com/api/documentation/   header `Authorization: <key>`,
          200 req/hour, 20k/month by default; attribution requested ("Video by X on Pexels").
  Pixabay https://pixabay.com/api/docs/               `key=` query param; results must be
          cached 24h and media downloaded to your own storage (no hotlinking).
"""

from __future__ import annotations

from dataclasses import dataclass

import requests

from ..config import get_key
from . import UA, ProviderUnavailable


@dataclass
class StockHit:
    provider: str
    kind: str  # video | image
    id: str
    page_url: str
    download_url: str
    width: int
    height: int
    duration: float
    creator: str
    license: str
    attribution: str
    tags: str = ""


def _orientation_ok(w: int, h: int, orientation: str | None) -> bool:
    if not orientation:
        return True
    if orientation == "portrait":
        return h > w
    if orientation == "landscape":
        return w > h
    return abs(w - h) / max(w, h) < 0.1


def _best_pexels_file(files: list[dict], min_height: int) -> dict | None:
    mp4 = [f for f in files if f.get("file_type") == "video/mp4" and f.get("link")]
    good = [f for f in mp4 if min(f.get("width") or 0, f.get("height") or 0) >= min_height]
    pool = good or mp4
    if not pool:
        return None
    # Smallest file that meets the bar keeps downloads fast; fall back to largest available.
    return sorted(pool, key=lambda f: (f.get("width") or 0) * (f.get("height") or 0))[0 if good else -1]


def pexels_videos(query: str, orientation: str | None = None, per_page: int = 10, min_short_side: int = 1080) -> list[StockHit]:
    key = get_key("PEXELS_API_KEY")
    if not key:
        raise ProviderUnavailable("PEXELS_API_KEY not set")
    params = {"query": query, "per_page": per_page}
    if orientation:
        params["orientation"] = orientation
    r = requests.get(
        "https://api.pexels.com/videos/search",
        params=params,
        headers={"Authorization": key, "User-Agent": UA},
        timeout=30,
    )
    r.raise_for_status()
    hits = []
    for v in r.json().get("videos", []):
        f = _best_pexels_file(v.get("video_files", []), min_short_side)
        if not f:
            continue
        user = (v.get("user") or {}).get("name", "")
        hits.append(
            StockHit(
                provider="pexels",
                kind="video",
                id=str(v["id"]),
                page_url=v.get("url", ""),
                download_url=f["link"],
                width=f.get("width") or v.get("width", 0),
                height=f.get("height") or v.get("height", 0),
                duration=float(v.get("duration") or 0),
                creator=user,
                license="Pexels License",
                attribution=f"Video by {user} on Pexels",
            )
        )
    return hits


def pixabay_videos(query: str, orientation: str | None = None, per_page: int = 10, min_short_side: int = 1080) -> list[StockHit]:
    key = get_key("PIXABAY_API_KEY")
    if not key:
        raise ProviderUnavailable("PIXABAY_API_KEY not set")
    r = requests.get(
        "https://pixabay.com/api/videos/",
        params={"key": key, "q": query[:100], "per_page": max(3, min(per_page, 200)), "safesearch": "true"},
        headers={"User-Agent": UA},
        timeout=30,
    )
    r.raise_for_status()
    hits = []
    for v in r.json().get("hits", []):
        variants = [x for x in (v.get("videos") or {}).values() if x.get("url")]
        good = [x for x in variants if min(x.get("width", 0), x.get("height", 0)) >= min_short_side]
        pick = sorted(good or variants, key=lambda x: x.get("width", 0) * x.get("height", 0))
        if not pick:
            continue
        f = pick[0] if good else pick[-1]
        if not _orientation_ok(f.get("width", 0), f.get("height", 0), orientation):
            continue
        hits.append(
            StockHit(
                provider="pixabay",
                kind="video",
                id=str(v["id"]),
                page_url=v.get("pageURL", ""),
                download_url=f["url"],
                width=f.get("width", 0),
                height=f.get("height", 0),
                duration=float(v.get("duration") or 0),
                creator=v.get("user", ""),
                license="Pixabay Content License",
                attribution=f"Video by {v.get('user', '')} from Pixabay",
                tags=v.get("tags", ""),
            )
        )
    return hits


def search_videos(query: str, orientation: str | None = None, min_duration: float = 0) -> list[StockHit]:
    """Query every configured provider; skip ones without keys. Raises if none is usable."""
    hits: list[StockHit] = []
    errors = []
    for fn in (pexels_videos, pixabay_videos):
        try:
            hits += fn(query, orientation)
        except ProviderUnavailable as e:
            errors.append(str(e))
        except requests.RequestException as e:
            errors.append(f"{fn.__name__}: {e.__class__.__name__}")
    if not hits and len(errors) == 2:
        raise ProviderUnavailable("; ".join(errors) + " (use MCP vidiq_find_broll instead)")
    return [h for h in hits if h.duration >= min_duration]
