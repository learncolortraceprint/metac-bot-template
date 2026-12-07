"""WaaW Shorts batch 5 (made 2026-12-07, airs Dec 25-30): 7 English + 7 Spanish puzzle Shorts (0 credits).

Data-led (audit 2026-12-07): the channel's top Shorts are look-alike digit/letter pairs
(9 in 6s 10.3K, N in Ms 7.7K, B in 8s 6.4K, Q in Os 4.1K, 8 in 3s 3.5K) against ~1K for emoji Spot It.
Older uploads are also older (more days to collect views), so this is a test: 5 look-alike levels
(24-28) + 2 Spot It (21-22). Compare at equal age before changing the mix again.
Descriptions bring back the shop + free-sampler links that batches 1-4 dropped.
Variety per video (theme colour, grid size, symbols) so the channel does not read as one template
repeated. Run from video_studio/:  python batches/waaw_batch4.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

# (series, level, odd, crowd, EN noun odd, EN noun crowd plural, ES odd, ES crowd plural, bg, cols, rows)
# Letter rows: ES odd/crowd carry their own article ("el" for digits, "la" for letters).
ITEMS = [
    ("letter", 24, "6", "9", '"6"', "9s", 'el "6"', "los nueves", "#fdf2e9", 8, 11),
    ("letter", 25, "S", "5", '"S"', "5s", 'la "S"', "los cincos", "#eef2fd", 8, 12),
    ("letter", 26, "2", "Z", '"2"', "Zs", 'el "2"', "las Z", "#f0f9f2", 8, 11),
    ("letter", 27, "7", "1", '"7"', "1s", 'el "7"', "los unos", "#fff4f4", 8, 12),
    ("letter", 28, "3", "8", '"3"', "8s", 'el "3"', "los ochos", "#f4f0fd", 8, 11),
    ("spot", 21, "🐭", "🐹", "Mouse", "Hamsters", "el ratón", "los hámsters", "#fdf6ee", 7, 10),
    ("spot", 22, "🐊", "🦎", "Crocodile", "Lizards", "el cocodrilo", "las lagartijas", "#eefaf0", 7, 11),
]

LINKS_EN = ("\n\nPrintable puzzle books for kids: https://learncolortraceprint.etsy.com"
            "\nFREE 10-page sampler: https://aymanboom.gumroad.com/l/free-sampler")
LINKS_ES = ("\n\nLibros de acertijos para imprimir: https://learncolortraceprint.etsy.com"
            "\nMuestra GRATIS de 10 páginas: https://aymanboom.gumroad.com/l/free-sampler")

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
                 ("es", f"Nivel {lvl}: Encuentra {es_o.split()[0]} {odd}", f"Nivel {lvl}: ¿Encuentras {es_o} entre {es_c}? #shorts",
                  "Comenta tu tiempo ⏱️")]
        else:
            v = [("en", f"Spot It! Level {lvl}: Find the {odd}", f"Spot It! Level {lvl}: Find the {en_o} Among the {en_c} #shorts",
                  "Comment your time ⏱️"),
                 ("es", f"¡Encuéntralo! Nivel {lvl}: {odd}", f"¡Encuéntralo! Nivel {lvl}: Busca {es_o} entre {es_c} #shorts",
                  "Comenta tu tiempo ⏱️")]
        for j, (lang, screen, title, footer) in enumerate(v):
            spec = PuzzleSpec(odd=odd, crowd=crowd, title=screen, cols=cols, rows=rows, bg=bg,
                              seed=5000 + 10 * i + j, footer=footer,
                              reveal_text="Found it?" if lang == "en" else "¿Lo encontraste?")
            proj = make_project(spec, "waaw-shorts", topic=f"{lang} {screen}")
            if lang == "en":
                desc = (f"Can you find the {en_o.strip(chr(34))} before the timer runs out? "
                        "The answer is circled at the end. Comment how many seconds it took you!\n\n"
                        "New puzzle levels every day. Subscribe so you don't miss the next one." + LINKS_EN)
                tags = TAGS_EN
            else:
                desc = ("¿Puedes encontrarlo antes de que se acabe el tiempo? La respuesta aparece al final. "
                        "¡Comenta cuántos segundos tardaste!\n\nNuevos niveles cada día. Suscríbete para no perderte el siguiente." + LINKS_ES)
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
