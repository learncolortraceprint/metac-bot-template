"""YouTube Data API v3 public reads (API key). Uploading needs OAuth and is NOT done here:
publishing goes through an explicit, user-approved step (vidIQ `vidiq_video_upload` or YouTube
Studio), never automatically.

Quota (verified 2026-12, developers.google.com/youtube/data/guides/quota_and_compliance_audits):
10,000 units/day general bucket; search.list and videos.insert have their own 100/day buckets.
videos.list / channels.list cost 1 unit.
"""

from __future__ import annotations

import requests

from ..config import get_key
from . import UA, ProviderUnavailable

BASE = "https://www.googleapis.com/youtube/v3"


def _get(path: str, **params) -> dict:
    key = get_key("YOUTUBE_API_KEY")
    if not key:
        raise ProviderUnavailable("YOUTUBE_API_KEY not set")
    r = requests.get(f"{BASE}/{path}", params={**params, "key": key}, headers={"User-Agent": UA}, timeout=30)
    r.raise_for_status()
    return r.json()


def video_stats(video_ids: list[str]) -> list[dict]:
    out = []
    for i in range(0, len(video_ids), 50):
        data = _get("videos", part="snippet,statistics,contentDetails", id=",".join(video_ids[i : i + 50]))
        for it in data.get("items", []):
            s = it.get("statistics", {})
            out.append(
                {
                    "id": it["id"],
                    "title": it["snippet"]["title"],
                    "published_at": it["snippet"]["publishedAt"],
                    "duration": it["contentDetails"]["duration"],
                    "views": int(s.get("viewCount", 0)),
                    "likes": int(s.get("likeCount", 0)),
                    "comments": int(s.get("commentCount", 0)),
                }
            )
    return out


def channel_uploads(channel_id: str, max_items: int = 50) -> list[str]:
    ch = _get("channels", part="contentDetails", id=channel_id)
    items = ch.get("items") or []
    if not items:
        return []
    uploads = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids: list[str] = []
    token = None
    while len(ids) < max_items:
        pl = _get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50, **({"pageToken": token} if token else {}))
        ids += [x["contentDetails"]["videoId"] for x in pl.get("items", [])]
        token = pl.get("nextPageToken")
        if not token:
            break
    return ids[:max_items]
