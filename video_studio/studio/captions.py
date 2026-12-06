"""Caption generation: SRT from narration timing, chunked for readability.

Timing source, best first:
  1. per-scene `narration_start` / `narration_end` (e.g. from vidIQ voiceover `scriptLines`
     startSeconds, or a transcription with word timestamps)
  2. the scene's own start/duration on the timeline
Within a span, chunks get time in proportion to their character count.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Cue:
    start: float
    end: float
    text: str


def _fmt(t: float) -> str:
    t = max(0.0, t)
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunk_words(text: str, max_words: int) -> list[str]:
    # Keep audio tags like [whispers] out of captions.
    text = re.sub(r"\[[a-zA-Z ]+\]", "", text)
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        # Break early at sentence/clause punctuation for natural reading.
        if len(cur) >= max_words or (len(cur) >= 2 and re.search(r"[.!?;:,]$", w)):
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def cues_for_span(text: str, start: float, end: float, max_words: int) -> list[Cue]:
    chunks = chunk_words(text, max_words)
    if not chunks or end <= start:
        return []
    total = sum(len(c) for c in chunks)
    cues, t = [], start
    for c in chunks:
        d = (end - start) * len(c) / total
        cues.append(Cue(t, t + d, c))
        t += d
    return cues


def build_cues(scenes: list[dict], max_words: int = 4) -> list[Cue]:
    cues: list[Cue] = []
    t = 0.0
    for s in scenes:
        dur = float(s["duration"])
        text = (s.get("narration") or "").strip()
        if text:
            a = float(s.get("narration_start", t))
            b = float(s.get("narration_end", t + dur))
            cues += cues_for_span(text, a, b, max_words)
        t += dur
    return cues


def write_srt(cues: list[Cue], path: Path) -> Path:
    lines = []
    for i, c in enumerate(cues, 1):
        lines += [str(i), f"{_fmt(c.start)} --> {_fmt(c.end)}", c.text, ""]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
