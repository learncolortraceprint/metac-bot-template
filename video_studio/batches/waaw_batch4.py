"""WaaW Shorts batch 4 (made 2026-12-07, airs Dec 21-25): 7 English + 7 Spanish puzzle Shorts (0 credits).

Continues: letter "Level N" 21-23, "Spot It! Level N" 17-20.
Variety per video (theme colour, grid size, symbols) so the channel does not read as one template
repeated. Run from video_studio/:  python batches/waaw_batch4.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

# (series, level, odd, crowd, EN noun odd, EN noun crowd plural, ES odd, ES crowd plural, bg, cols, rows)
ITEMS = [
    ("letter", 21, "Z", "N", '"Z"', "Ns", '"Z"', "las N", "#fdf2e9", 8, 11),
    ("letter", 22, "b", "h", '"b"', "hs", '"b"', "las h", "#eef2fd", 8, 12),
    ("letter", 23, "W", "V", '"W"', "Vs", '"W"', "las V", "#f0f9f2", 7, 11),
    ("spot", 17, "🍋", "🍌", "Lemon", "Bananas", "el limón", "los plátanos", "#fffbe6", 7, 10),
    ("spot", 18, "🐢", "🐸", "Turtle", "Frogs", "la tortuga", "las ranas", "#eefaf0", 7, 11),
    ("spot", 19, "🍏", "🍐", "Green Apple", "Pears", "la manzana verde", "las peras", "#f6fbe9", 8, 11),
    ("spot", 20, "🦉", "🦅", "Owl", "Eagles", "el búho", "las águilas", "#f7f1ea", 8, 12),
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
                              seed=4000 + 10 * i + j, footer=footer,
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
