"""WaaW Shorts batch 2 (made 2026-12-06, airs Dec 11-15): 7 English + 7 Spanish puzzle Shorts (0 credits).

Continues: letter "Level N" 15-17, "Spot It! Level N" 9-12.
Variety per video (theme colour, grid size, symbols) so the channel does not read as one template
repeated. Run from video_studio/:  python batches/waaw_20261206.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

# (series, level, odd, crowd, EN noun odd, EN noun crowd plural, ES odd, ES crowd plural, bg, cols, rows)
ITEMS = [
    ("letter", 15, "p", "q", '"p"', "qs", '"p"', "las q", "#fdf1e6", 8, 11),
    ("letter", 16, "M", "W", '"M"', "Ws", '"M"', "las W", "#eaf0ff", 7, 11),
    ("letter", 17, "u", "n", '"u"', "ns", '"u"', "las n", "#f0faf4", 8, 12),
    ("spot", 9, "🍓", "🍒", "Strawberry", "Cherries", "la fresa", "las cerezas", "#fff0f0", 7, 10),
    ("spot", 10, "🐧", "🐦", "Penguin", "Birds", "el pingüino", "los pájaros", "#eef7ff", 7, 11),
    ("spot", 11, "🌻", "🌼", "Sunflower", "Daisies", "el girasol", "las margaritas", "#f6fbe8", 8, 11),
    ("spot", 12, "🦁", "🐯", "Lion", "Tigers", "el león", "los tigres", "#fff6e5", 8, 12),
]

TAGS_EN = ["find the odd one out", "spot the difference", "brain teaser", "puzzles for kids",
           "visual puzzle", "find the hidden", "shorts"]
TAGS_ES = ["encuentra el diferente", "acertijos para niños", "reto visual", "juegos de agudeza visual",
           "busca el diferente", "shorts"]


def main() -> None:
    out = []
    for i, (series, lvl, odd, crowd, en_o, en_c, es_o, es_c, bg, cols, rows) in enumerate(ITEMS):
        if series == "letter":
            v = [("en", f"Level {lvl}: Find the {odd}", f'Level {lvl}: Find the {en_o} Among the {en_c} #shorts',
                  "Comment your time ⏱️"),
                 ("es", f"Nivel {lvl}: Encuentra la {odd}", f"Nivel {lvl}: ¿Encuentras la {es_o} entre {es_c}? #shorts",
                  "Comenta tu tiempo ⏱️")]
        else:
            v = [("en", f"Spot It! Level {lvl}: Find the {odd}", f"Spot It! Level {lvl}: Find the {en_o} Among the {en_c} #shorts",
                  "Comment your time ⏱️"),
                 ("es", f"¡Encuéntralo! Nivel {lvl}: {odd}", f"¡Encuéntralo! Nivel {lvl}: Busca {es_o} entre {es_c} #shorts",
                  "Comenta tu tiempo ⏱️")]
        for j, (lang, screen, title, footer) in enumerate(v):
            spec = PuzzleSpec(odd=odd, crowd=crowd, title=screen, cols=cols, rows=rows, bg=bg,
                              seed=2000 + 10 * i + j, footer=footer,
                              reveal_text="Found it?" if lang == "en" else "¿Lo encontraste?")
            proj = make_project(spec, "waaw-shorts", topic=f"{lang} {screen}")
            if lang == "en":
                desc = (f"Can you find the {en_o.strip(chr(34))} before the timer runs out? "
                        "The answer is circled at the end. Comment how many seconds it took you!\n\n"
                        "New puzzle levels every day. Subscribe so you don't miss the next one.")
                tags = TAGS_EN
            else:
                desc = ("¿Puedes encontrarlo antes de que se acabe el tiempo? La respuesta aparece al final. "
                        "¡Comenta cuántos segundos tardaste!\n\nNuevos niveles cada día. Suscríbete para no perderte el siguiente.")
                tags = TAGS_ES
            proj.write_json("publish.json", {
                "title": title, "description": desc, "tags": tags, "language": lang,
                "ai_disclosure": False, "made_for_kids": "OWNER_DECIDES", "privacy": "private",
            })
            out.append((proj.root.name, title))
    for name, t in out:
        print(f"{name}\t{t}")


if __name__ == "__main__":
    main()
