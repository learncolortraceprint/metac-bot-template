"""Find-the-odd-one puzzle Shorts, rendered locally (Pillow + FFmpeg, no credits).

Format proven on WaaW Shorts (audit 2026-12-06): 6-8 s, a grid of one symbol with a single odd one,
a countdown bar, then the answer circled. Viewers rewatch it (average viewed 110-160%).

Audio is synthesized ticks and a short noise "pop": sound effects only, never music.
"""

from __future__ import annotations

import random
import subprocess
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .config import FORMATS
from .project import Asset, Project

EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
TEXT_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H, FPS = FORMATS["short"].width, FORMATS["short"].height, FORMATS["short"].fps


@dataclass
class PuzzleSpec:
    odd: str
    crowd: str
    title: str                     # top text, e.g. "Level 12: Find the 🐆"
    cols: int = 7
    rows: int = 10
    search_seconds: float = 6.0
    reveal_seconds: float = 2.0
    bg: str = "#fff7e0"
    seed: int | None = None
    footer: str = ""               # e.g. "Comment your time!"
    reveal_text: str = "Found it?"


def _is_emoji(s: str) -> bool:
    return any(ord(ch) >= 0x2300 for ch in s.replace("\ufe0f", "").replace("\u200d", ""))


def _glyph(sym: str, size: int, color: str = "#222222") -> Image.Image:
    """Render one symbol to an RGBA tile of size x size."""
    if _is_emoji(sym):
        f = ImageFont.truetype(EMOJI_FONT, 109)  # the only size Noto Color Emoji ships
        tmp = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((80, 80), sym, font=f, anchor="mm", embedded_color=True)
        tmp = tmp.crop(tmp.getbbox() or (0, 0, 160, 160))
    else:
        f = ImageFont.truetype(TEXT_FONT, 200)
        tmp = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((130, 130), sym, font=f, anchor="mm", fill=color)
        tmp = tmp.crop(tmp.getbbox() or (0, 0, 260, 260))
        target = int(size * 0.78)  # letters need visible gaps between neighbours
        tmp.thumbnail((target, target), Image.LANCZOS)
    tmp.thumbnail((size, size), Image.LANCZOS)
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    tile.paste(tmp, ((size - tmp.width) // 2, (size - tmp.height) // 2), tmp)
    return tile


def _rich_text(draw: ImageDraw.ImageDraw, base: Image.Image, text: str, cy: int, size: int) -> None:
    """Centered line mixing normal text and emoji."""
    text = text.replace("\ufe0f", "")
    while True:  # shrink until the line fits with a margin
        font = ImageFont.truetype(TEXT_FONT, size)
        parts = [(ch, size if _is_emoji(ch) else int(draw.textlength(ch, font=font))) for ch in text]
        if sum(w for _, w in parts) <= W - 100 or size <= 30:
            break
        size -= 4
    x = (W - sum(w for _, w in parts)) // 2
    for ch, w in parts:
        if _is_emoji(ch):
            g = _glyph(ch, size)
            base.paste(g, (x, cy - size // 2), g)
        else:
            draw.text((x, cy), ch, font=font, anchor="lm", fill="#1b1b1b")
        x += w


def render_frames(spec: PuzzleSpec):
    rng = random.Random(spec.seed)
    odd_idx = rng.randrange(spec.cols * spec.rows)
    top, bottom, margin = 320, 1600, 60
    cell = min((W - 2 * margin) // spec.cols, (bottom - top) // spec.rows)
    gx = (W - cell * spec.cols) // 2
    gy = top + ((bottom - top) - cell * spec.rows) // 2
    pad = int(cell * 0.12)
    crowd_t, odd_t = _glyph(spec.crowd, cell - 2 * pad), _glyph(spec.odd, cell - 2 * pad)

    base = Image.new("RGB", (W, H), spec.bg)
    d = ImageDraw.Draw(base)
    _rich_text(d, base, spec.title, 190, 78)
    for i in range(spec.cols * spec.rows):
        r, c = divmod(i, spec.cols)
        t = odd_t if i == odd_idx else crowd_t
        base.paste(t, (gx + c * cell + pad, gy + r * cell + pad), t)
    if spec.footer:
        _rich_text(d, base, spec.footer, 1830, 54)

    orow, ocol = divmod(odd_idx, spec.cols)
    ox, oy = gx + ocol * cell + cell // 2, gy + orow * cell + cell // 2
    n_search, n_total = int(spec.search_seconds * FPS), int((spec.search_seconds + spec.reveal_seconds) * FPS)
    bar_y, bar_h = 1720, 34
    for f in range(n_total):
        im = base.copy()
        dr = ImageDraw.Draw(im)
        if f < n_search:
            left = 1 - f / n_search
            dr.rounded_rectangle((80, bar_y, W - 80, bar_y + bar_h), 17, fill="#e6dcc3")
            colr = "#2bb673" if left > 0.5 else "#f5a623" if left > 0.2 else "#e8423f"
            dr.rounded_rectangle((80, bar_y, 80 + int((W - 160) * left), bar_y + bar_h), 17, fill=colr)
            secs = int(spec.search_seconds - f / FPS) + 1
            dr.text((W // 2, bar_y - 50), str(min(secs, int(spec.search_seconds))), font=ImageFont.truetype(TEXT_FONT, 64),
                    anchor="mm", fill="#1b1b1b")
        else:
            k = min(1.0, (f - n_search) / (0.25 * FPS))     # circle grows in over 0.25 s
            rad = int(cell * (0.4 + 0.35 * k))
            dr.ellipse((ox - rad, oy - rad, ox + rad, oy + rad), outline="#e8423f", width=12)
            dr.text((W // 2, bar_y + 10), spec.reveal_text, font=ImageFont.truetype(TEXT_FONT, 70), anchor="mm", fill="#e8423f")
        yield im
    return


def _sfx(spec: PuzzleSpec, out: Path) -> None:
    """1 kHz tick each second while searching, short noise pop at the reveal. SFX only."""
    ticks = [i for i in range(int(spec.search_seconds))]
    total = spec.search_seconds + spec.reveal_seconds
    inputs, filters = [], []
    for n, t in enumerate(ticks):
        inputs += ["-f", "lavfi", "-i", "sine=frequency=1000:duration=0.05"]
        filters.append(f"[{n}]volume=0.5,adelay={int(t * 1000)}|{int(t * 1000)}[t{n}]")
    k = len(ticks)
    inputs += ["-f", "lavfi", "-i", "anoisesrc=color=pink:duration=0.18:amplitude=0.8"]
    filters.append(f"[{k}]afade=t=out:st=0.02:d=0.16,lowpass=f=2500,adelay={int(spec.search_seconds * 1000)}|"
                   f"{int(spec.search_seconds * 1000)}[p]")
    mix_in = "".join(f"[t{n}]" for n in range(k)) + "[p]"
    filters.append(f"{mix_in}amix=inputs={k + 1}:normalize=0,apad,atrim=0:{total},"
                   f"loudnorm=I=-16:TP=-2:LRA=11[a]")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs,
                    "-filter_complex", ";".join(filters), "-map", "[a]", "-ar", "48000", "-ac", "2", str(out)],
                   check=True)


def render(spec: PuzzleSpec, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".sfx.wav")
    _sfx(spec, wav)
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav),
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)],
        stdin=subprocess.PIPE,
    )
    for im in render_frames(spec):
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg failed rendering puzzle")
    wav.unlink(missing_ok=True)
    return out


def make_project(spec: PuzzleSpec, channel: str, topic: str | None = None) -> Project:
    """Create a project, render the puzzle into build/final.mp4 and register it so `qc` can run."""
    proj = Project.create(topic or spec.title, channel=channel, fmt="short", factual=False, kind="puzzle",
                          puzzle={"odd": spec.odd, "crowd": spec.crowd, "seed": spec.seed})
    render(spec, proj.path("build/final.mp4"))
    proj.add_asset(Asset(id="puzzle", path="build/final.mp4", kind="video", source="studio-puzzle",
                         license="Own work (generated locally; Noto Emoji, SIL OFL)"))
    proj.set_scenes([{"duration": spec.search_seconds + spec.reveal_seconds, "narration": "",
                      "on_screen_text": spec.title, "visual": {"kind": "graphic", "asset": "puzzle"}}])
    proj.set_status("rendered")
    return proj
