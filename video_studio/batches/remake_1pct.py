"""Re-make the 30 old "1% Challenge" Shorts without the "1%" claims (owner rule 2026-12-12, rule 5).

Source: Drive folder 1dPCgkeciOZh42kkAs5WpqE1Wqu8T_TUn, files one_01.mp4 .. one_30.mp4 (1080x1920, 30 fps, AAC mono).
Each shows "ONLY 1% CAN FIND IT!" in the header and "1% CHALLENGE #N" under the grid. This script:
- replaces the header line with "CAN YOU FIND IT?" (same yellow, same place);
- erases the "1% CHALLENGE #N" label (keeps the countdown disc that overlaps it);
- adds the 1 s end card "SUBSCRIBE for Challenge #N+1 👆" (rule 3); the puzzle itself is unchanged.
Usage (from video_studio/):  python batches/remake_1pct.py <dir with one_NN.mp4> <out dir>
"""

import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import _rich_text  # noqa: E402

W, H, FPS = 1080, 1920, 30
NAVY = (20, 32, 65)
YELLOW = (255, 213, 48)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
HDR = (80, 80, 1000, 146)             # x0, y0, x1, y1 of the "ONLY 1% CAN FIND IT!" line
LBL = (280, 1510, 800, 1564)          # "1% CHALLENGE #N" label
DISC_C, DISC_R = (540, 1660), 122      # countdown disc that overlaps the label's bottom


def patch(frame: np.ndarray, bg: np.ndarray, header: Image.Image) -> np.ndarray:
    f = frame.copy()
    x0, y0, x1, y1 = HDR
    f[y0:y1, x0:x1] = header
    x0, y0, x1, y1 = LBL
    yy, xx = np.mgrid[y0:y1, x0:x1]
    outside = (xx - DISC_C[0]) ** 2 + (yy - DISC_C[1]) ** 2 > DISC_R ** 2
    disc_on = frame[DISC_C[1], DISC_C[0] - 100].astype(int).sum() < 200   # navy inside the disc?
    mask = outside if disc_on else np.ones_like(outside)
    region = f[y0:y1, x0:x1]
    region[mask] = bg
    return f


def header_tile() -> np.ndarray:
    x0, y0, x1, y1 = HDR
    im = Image.new("RGB", (x1 - x0, y1 - y0), NAVY)
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(BOLD, 62)
    d.text(((x1 - x0) // 2, (y1 - y0) // 2 + 1), "CAN YOU FIND IT?", font=font, anchor="mm", fill=YELLOW)
    return np.asarray(im)


def remake(src: Path, out: Path, n: int) -> None:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         check=True, capture_output=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    bg = frames[0][1530, 60].copy()
    hdr = header_tile()
    patched = [patch(fr, bg, hdr) for fr in frames]
    last = Image.fromarray(patched[-1])
    card = Image.alpha_composite(last.convert("RGBA"), Image.new("RGBA", last.size, (255, 255, 255, 215))).convert("RGB")
    _rich_text(card, f"SUBSCRIBE for Challenge #{n + 1} 👆" if n < 30 else "SUBSCRIBE for more 👆", H // 2, 84, "en")
    card = np.asarray(card)
    total = len(patched) + FPS
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(src), "-filter_complex", f"[1:a]apad,atrim=0:{total / FPS}[a]", "-map", "0:v",
         "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for fr in patched:
        p.stdin.write(fr.tobytes())
    for _ in range(FPS):
        p.stdin.write(card.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed for {src}")


if __name__ == "__main__":
    src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    for n in range(1, 31):
        remake(src_dir / f"one_{n:02d}.mp4", out_dir / f"one_{n:02d}.mp4", n)
        print("done", n)
