"""WaaW long-form #1 (made 2026-12-07): 30 odd-one-out rounds, Easy -> Medium -> Hard, 16:9, ~5 min, 0 credits.

Why (memory/research/waaw_demand_2026-12-07.md): "odd one out" 521K searches/mo (+45%), "find the odd one out"
301K, "find the different number" 21K at low competition. Long-form compilations are watched on TV/desktop by
families and older viewers ("all audiences"), and feed Shorts viewers into longer watch sessions.
No music: countdown ticks and reveal pops only. Run from video_studio/:  python batches/waaw_longform1.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import FPS, PuzzleSpec, _frame_count, make_project  # noqa: E402

SHOP = "https://learncolortraceprint.etsy.com"
FREE = "https://aymanboom.gumroad.com/l/free-sampler"

# (odd, crowd) pairs; look-alikes get harder through the video.
EASY = [("7", "1"), ("6", "0"), ("E", "F"), ("🍏", "🍎"), ("3", "8"),
        ("G", "C"), ("😃", "😀"), ("9", "6"), ("P", "R"), ("🌼", "🌸")]
MEDIUM = [("5", "2"), ("Q", "O"), ("8", "B"), ("🐢", "🐸"), ("6", "5"),
          ("M", "N"), ("🍋", "🍊"), ("W", "V"), ("😊", "🙂"), ("4", "A")]
HARD = [("0", "O"), ("8", "3"), ("😐", "😑"), ("2", "Z"), ("5", "S"),
        ("🌓", "🌗"), ("6", "b"), ("V", "U"), ("E", "B"), ("1", "I")]
LEVELS = [  # label, rounds, cols, rows, search s, background
    ("🟢 EASY", EASY, 8, 5, 6.0, "#eefaf0"),
    ("🟡 MEDIUM", MEDIUM, 11, 6, 8.0, "#fffbe6"),
    ("🔴 HARD", HARD, 14, 8, 10.0, "#fff0f3"),
]


def ts(sec: float) -> str:
    s = int(sec)
    return f"{s // 60}:{s % 60:02d}"


def main() -> None:
    specs, chapters, t, n = [], [], 0.0, 0
    for li, (label, rounds, cols, rows, secs, bg) in enumerate(LEVELS):
        chapters.append((t, label.split(" ", 1)[1].title() + f" (rounds {n + 1}-{n + len(rounds)})"))
        for k, (o, c) in enumerate(rounds):
            n += 1
            last = n == 30
            s = PuzzleSpec(odd=o, crowd=c, title=f"{label}  Round {n}/30: Find the {o}", cols=cols, rows=rows,
                           bg=bg, seed=7000 + n, footer="Count your score out of 30!", reveal_text="Found it?",
                           search_seconds=secs, reveal_seconds=2.0, fmt="long",
                           end_card=["You finished all 30! What was your score?", "🔔 Subscribe for new puzzles"]
                           if last else [])
            specs.append(s)
            t += _frame_count(s) / FPS
    proj = make_project(specs, "waaw-shorts", topic="odd one out 30 puzzles easy to hard long1")
    chap = "\n".join(f"{ts(a)} {b}" for a, b in chapters)
    desc = ("30 \"find the odd one out\" puzzles, from easy to hard. Numbers, letters and emoji: one of them is "
            "different. Find it before the timer runs out; the answer is circled after every round. "
            "Keep score and tell us in the comments how many you got out of 30!\n\n"
            f"Chapters:\n{chap}\n\n"
            "A screen-free version for kids: printable puzzle books at " + SHOP + "\n"
            "FREE 10-page sampler: " + FREE + "\n\n"
            "New puzzles every day. Subscribe so you don't miss the next one.")
    proj.write_json("publish.json", {
        "title": "Find the Odd One Out: 30 Puzzles from Easy to Hard | Brain Test for All Ages",
        "description": desc,
        "tags": ["find the odd one out", "odd one out", "find the different number", "find the odd emoji",
                 "visual puzzle", "observation test", "brain test", "observation puzzle", "puzzle games",
                 "brain teasers", "find the letter", "eye test"],
        "language": "en", "ai_disclosure": False, "made_for_kids": "OWNER_DECIDES", "privacy": "private",
    })
    print(proj.root.name, f"{t:.1f}s")
    print(chap)


if __name__ == "__main__":
    main()
