"""Find-the-odd-one puzzle videos, rendered locally (Pillow + FFmpeg, no credits).

Format proven on WaaW Shorts (audit 2026-12-06): 6-8 s, a grid of one symbol with a single odd one,
a countdown bar, then the answer circled. Viewers rewatch it (average viewed 110-160%).

Extensions (2026-12-07):
- any language: on-screen text uses a script-appropriate Noto font, shaped with libraqm (RTL for Arabic/Urdu);
- an optional end card ("next level tomorrow - subscribe"), no music;
- sequences: several rounds in one video (Easy/Medium/Hard Shorts, long-form compilations);
- landscape layout for long-form (FORMATS["long"]).

Audio is synthesized ticks and a short noise "pop": sound effects only, never music.
"""

from __future__ import annotations

import random
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .config import FORMATS
from .project import Asset, Project

EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
GLYPH_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"   # grid symbols: keep the proven look
NOTO = "/usr/share/fonts/truetype/noto/"
LANG_FONT = {   # on-screen text font by language (needs fonts-noto-core)
    "hi": NOTO + "NotoSansDevanagari-Bold.ttf", "mr": NOTO + "NotoSansDevanagari-Bold.ttf",
    "ar": NOTO + "NotoSansArabic-Bold.ttf", "ur": NOTO + "NotoSansArabic-Bold.ttf",
    "bn": NOTO + "NotoSansBengali-Bold.ttf", "th": NOTO + "NotoSansThai-Bold.ttf",
}
DEFAULT_TEXT_FONT = NOTO + "NotoSans-Bold.ttf"     # Latin, Vietnamese, Cyrillic, Greek
RTL = {"ar", "ur", "fa", "he"}
FPS = 30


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
    lang: str = "en"
    fmt: str = "short"             # "short" (1080x1920) or "long" (1920x1080)
    end_card: list[str] = field(default_factory=list)   # lines shown after the reveal, e.g. ["Level 30 tomorrow", "🔔 Subscribe"]
    end_seconds: float = 1.2
    ink: str = "#222222"          # colour of letter/digit symbols (emoji keep their own colours)
    odd_count: int = 1             # EXPERT levels hide 2 odd ones; all are circled at the reveal
    badge: str = ""                # e.g. "HARD" / "EXPERT", drawn as a pill above the title
    badge_color: str = "#e8423f"
    glyph_font: str = ""           # optional font for letter/digit symbols (e.g. a serif font so l and I differ)

    @property
    def seconds(self) -> float:
        return self.search_seconds + self.reveal_seconds + (self.end_seconds if self.end_card else 0)


def _is_emoji(s: str) -> bool:
    return any(ord(ch) >= 0x2300 for ch in s.replace("️", "").replace("‍", ""))


def _glyph(sym: str, size: int, color: str = "#222222") -> Image.Image:
    """Render one symbol to an RGBA tile of size x size."""
    if _is_emoji(sym):
        f = ImageFont.truetype(EMOJI_FONT, 109)  # the only size Noto Color Emoji ships
        tmp = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((80, 80), sym, font=f, anchor="mm", embedded_color=True)
        tmp = tmp.crop(tmp.getbbox() or (0, 0, 160, 160))
    else:
        f = ImageFont.truetype(GLYPH_FONT, 200)
        tmp = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((130, 130), sym, font=f, anchor="mm", fill=color)
        tmp = tmp.crop(tmp.getbbox() or (0, 0, 260, 260))
        target = int(size * 0.78)  # letters need visible gaps between neighbours
        tmp.thumbnail((target, target), Image.LANCZOS)
    tmp.thumbnail((size, size), Image.LANCZOS)
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    tile.paste(tmp, ((size - tmp.width) // 2, (size - tmp.height) // 2), tmp)
    return tile


def _glyph_pair(a: str, b: str, size: int, color: str, font: str = "") -> tuple[Image.Image, Image.Image]:
    """Two symbols at ONE shared scale, so pairs that differ in height (l/I) or width keep that difference."""
    if _is_emoji(a) or _is_emoji(b):
        return _glyph(a, size, color), _glyph(b, size, color)
    f = ImageFont.truetype(font or GLYPH_FONT, 200)
    ims = []
    for sym in (a, b):
        tmp = Image.new("RGBA", (420, 300), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((210, 150), sym, font=f, anchor="mm", fill=color)
        ims.append(tmp)
    boxes = [im.getbbox() or (0, 0, 420, 300) for im in ims]
    box = (min(x[0] for x in boxes), min(x[1] for x in boxes), max(x[2] for x in boxes), max(x[3] for x in boxes))
    target = int(size * 0.78)
    out = []
    for im in ims:
        im = im.crop(box)
        im.thumbnail((target, target), Image.LANCZOS)
        tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        tile.paste(im, ((size - im.width) // 2, (size - im.height) // 2), im)
        out.append(tile)
    return out[0], out[1]


def _runs(text: str, lang: str = "en") -> list[tuple[str, str]]:
    """Split into (kind, chunk) runs: 'emoji', 'latin' (Latin letters inside a non-Latin script line, which
    script fonts such as Noto Devanagari/Arabic lack) or 'text'. Text runs keep their shaping."""
    out: list[tuple[str, str]] = []
    for ch in text:
        if _is_emoji(ch):
            k = "emoji"
        elif lang in LANG_FONT and ch.isascii() and ch.isalpha():
            k = "latin"
        else:
            k = "text"
        if out and out[-1][0] == k and k != "emoji":
            out[-1] = (k, out[-1][1] + ch)
        else:
            out.append((k, ch))
    return out


def _rich_text(base: Image.Image, text: str, cy: int, size: int, lang: str = "en",
               fill: str = "#1b1b1b") -> None:
    """Centered line mixing shaped text (any script) and colour emoji."""
    W = base.width
    draw = ImageDraw.Draw(base)
    text = text.replace("️", "")
    rtl = lang in RTL
    fpath = LANG_FONT.get(lang, DEFAULT_TEXT_FONT)
    kw = {"direction": "rtl", "language": lang} if rtl else {"language": lang}
    runs = _runs(text, lang)
    while True:  # shrink until the line fits with a margin
        font = ImageFont.truetype(fpath, size, layout_engine=ImageFont.Layout.RAQM)
        latin = ImageFont.truetype(DEFAULT_TEXT_FONT, size, layout_engine=ImageFont.Layout.RAQM)
        widths = [size if k == "emoji" else int(draw.textlength(t, font=latin)) if k == "latin"
                  else int(draw.textlength(t, font=font, **kw)) for k, t in runs]
        if sum(widths) <= W - 100 or size <= 30:
            break
        size -= 4
    if rtl:
        runs, widths = runs[::-1], widths[::-1]
    x = (W - sum(widths)) // 2
    for (k, t), w in zip(runs, widths):
        if k == "emoji":
            g = _glyph(t, size)
            base.paste(g, (x, cy - size // 2), g)
        elif k == "latin":
            draw.text((x, cy), t, font=latin, anchor="lm", fill=fill)
        else:
            draw.text((x, cy), t, font=font, anchor="lm", fill=fill, **kw)
        x += w


def _layout(spec: PuzzleSpec) -> dict:
    W, H = FORMATS[spec.fmt].width, FORMATS[spec.fmt].height
    if H > W:   # portrait Short
        return dict(W=W, H=H, title_y=190, title_px=78, top=320, bottom=1600, margin=60,
                    bar_y=1720, bar_h=34, bar_x=80, count_px=64, reveal_px=70, footer_y=1830, footer_px=54)
    return dict(W=W, H=H, title_y=75, title_px=58, top=140, bottom=900, margin=200,
                bar_y=975, bar_h=28, bar_x=260, count_px=50, reveal_px=56, footer_y=1040, footer_px=38)


def render_frames(spec: PuzzleSpec):
    L = _layout(spec)
    W, H = L["W"], L["H"]
    rng = random.Random(spec.seed)
    n_cells = spec.cols * spec.rows
    odd_ids: list[int] = []
    while len(odd_ids) < spec.odd_count:   # odd ones far apart, never touching
        i = rng.randrange(n_cells)
        if all(abs(i // spec.cols - j // spec.cols) + abs(i % spec.cols - j % spec.cols) > 4 for j in odd_ids):
            odd_ids.append(i)
    top, bottom, margin = L["top"], L["bottom"], L["margin"]
    cell = min((W - 2 * margin) // spec.cols, (bottom - top) // spec.rows)
    gx = (W - cell * spec.cols) // 2
    gy = top + ((bottom - top) - cell * spec.rows) // 2
    pad = int(cell * 0.12)
    crowd_t, odd_t = _glyph_pair(spec.crowd, spec.odd, cell - 2 * pad, spec.ink, spec.glyph_font)

    base = Image.new("RGB", (W, H), spec.bg)
    _rich_text(base, spec.title, L["title_y"], L["title_px"], spec.lang)
    if spec.badge:
        bf = ImageFont.truetype(DEFAULT_TEXT_FONT, int(L["title_px"] * 0.75))
        bd = ImageDraw.Draw(base)
        tw = int(bd.textlength(spec.badge, font=bf))
        by = L["title_y"] - int(L["title_px"] * 1.35)
        bh = int(L["title_px"] * 0.95)
        bd.rounded_rectangle((W // 2 - tw // 2 - 36, by - bh // 2, W // 2 + tw // 2 + 36, by + bh // 2), bh // 2,
                             fill=spec.badge_color)
        bd.text((W // 2, by), spec.badge, font=bf, anchor="mm", fill="#ffffff")
    for i in range(n_cells):
        r, c = divmod(i, spec.cols)
        t = odd_t if i in odd_ids else crowd_t
        base.paste(t, (gx + c * cell + pad, gy + r * cell + pad), t)
    if spec.footer:
        _rich_text(base, spec.footer, L["footer_y"], L["footer_px"], spec.lang)

    centres = [(gx + (i % spec.cols) * cell + cell // 2, gy + (i // spec.cols) * cell + cell // 2) for i in odd_ids]
    n_search = int(spec.search_seconds * FPS)
    n_reveal = int(spec.reveal_seconds * FPS)
    bar_y, bar_h, bx = L["bar_y"], L["bar_h"], L["bar_x"]
    count_font = ImageFont.truetype(DEFAULT_TEXT_FONT, L["count_px"])
    last = None
    for f in range(n_search + n_reveal):
        im = base.copy()
        dr = ImageDraw.Draw(im)
        if f < n_search:
            left = 1 - f / n_search
            dr.rounded_rectangle((bx, bar_y, W - bx, bar_y + bar_h), bar_h // 2, fill="#e6dcc3")
            colr = "#2bb673" if left > 0.5 else "#f5a623" if left > 0.2 else "#e8423f"
            dr.rounded_rectangle((bx, bar_y, bx + int((W - 2 * bx) * left), bar_y + bar_h), bar_h // 2, fill=colr)
            secs = int(spec.search_seconds - f / FPS) + 1
            dr.text((W // 2, bar_y - int(L["count_px"] * 0.8)), str(min(secs, int(spec.search_seconds))),
                    font=count_font, anchor="mm", fill="#1b1b1b")
        else:
            k = min(1.0, (f - n_search) / (0.25 * FPS))     # circle grows in over 0.25 s
            rad = int(cell * (0.4 + 0.35 * k)) if cell >= 70 else int(cell * (0.6 + 0.5 * k))
            for ox, oy in centres:
                dr.ellipse((ox - rad, oy - rad, ox + rad, oy + rad), outline="#e8423f", width=max(6, cell // 10))
            _rich_text(im, spec.reveal_text, bar_y + bar_h // 2, L["reveal_px"], spec.lang, fill="#e8423f")
        last = im
        yield im
    if spec.end_card:
        card = last.copy()
        ov = Image.new("RGBA", card.size, (255, 255, 255, 210))
        card = Image.alpha_composite(card.convert("RGBA"), ov).convert("RGB")
        n = len(spec.end_card)
        px = int(L["title_px"] * 1.25)
        for i, line in enumerate(spec.end_card):
            _rich_text(card, line, H // 2 + int((i - (n - 1) / 2) * px * 1.6), px, spec.lang)
        for _ in range(int(spec.end_seconds * FPS)):
            yield card


def _sfx(spec: PuzzleSpec, out: Path) -> None:
    """1 kHz tick each second while searching, short noise pop at the reveal, silence on the end card. SFX only."""
    ticks = list(range(int(spec.search_seconds)))
    total = spec.seconds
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


def _frame_count(spec: PuzzleSpec) -> int:
    return int(spec.search_seconds * FPS) + int(spec.reveal_seconds * FPS) + \
        (int(spec.end_seconds * FPS) if spec.end_card else 0)


def render_sequence(specs: list[PuzzleSpec], out: Path) -> Path:
    """Render one or more rounds back to back into one video (all specs must share fmt)."""
    fmt = specs[0].fmt
    assert all(s.fmt == fmt for s in specs)
    W, H = FORMATS[fmt].width, FORMATS[fmt].height
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wavs = []
        for i, s in enumerate(specs):
            w = Path(td) / f"r{i}.wav"
            _sfx(s, w)
            # pad/trim each round's audio to exactly its frame count so A/V stay in sync across rounds
            exact = Path(td) / f"e{i}.wav"
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(w), "-af",
                            f"apad,atrim=0:{_frame_count(s) / FPS}", str(exact)], check=True)
            wavs.append(exact)
        lst = Path(td) / "list.txt"
        lst.write_text("".join(f"file '{w}'\n" for w in wavs))
        wav = Path(td) / "all.wav"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", str(lst), str(wav)], check=True)
        p = subprocess.Popen(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav),
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)],
            stdin=subprocess.PIPE,
        )
        for s in specs:
            for im in render_frames(s):
                p.stdin.write(im.tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise RuntimeError("ffmpeg failed rendering puzzle")
    return out


def render(spec: PuzzleSpec, out: Path) -> Path:
    return render_sequence([spec], out)


def make_project(spec: PuzzleSpec | list[PuzzleSpec], channel: str, topic: str | None = None) -> Project:
    """Create a project, render the puzzle(s) into build/final.mp4 and register it so `qc` can run."""
    specs = spec if isinstance(spec, list) else [spec]
    first = specs[0]
    proj = Project.create(topic or first.title, channel=channel, fmt=first.fmt, factual=False, kind="puzzle",
                          puzzle=[{"odd": s.odd, "crowd": s.crowd, "seed": s.seed} for s in specs]
                          if len(specs) > 1 else {"odd": first.odd, "crowd": first.crowd, "seed": first.seed})
    render_sequence(specs, proj.path("build/final.mp4"))
    proj.add_asset(Asset(id="puzzle", path="build/final.mp4", kind="video", source="studio-puzzle",
                         license="Own work (generated locally; Noto fonts and Noto Emoji, SIL OFL)"))
    proj.set_scenes([{"duration": _frame_count(s) / FPS, "narration": "", "on_screen_text": s.title,
                      "visual": {"kind": "graphic", "asset": "puzzle"}} for s in specs])
    proj.set_status("rendered")
    return proj
