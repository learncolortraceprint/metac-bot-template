"""WaaW_Ready HARD / EXPERT series, batch 1 (made 2026-12-12). Render only: MP4 + .txt to Drive WaaW_Ready.

Owner's rules (2026-12-12, from the publishing chat):
- never upload to YouTube; .txt = line 1 title, line 2 tags, then the description;
- HARD: 5 s timer; EXPERT: 3 s timer and 2 odd ones; big grids 12x20 .. 16x28; badge on screen;
- look-alike pairs O/Q, 8/B, b/d, p/q, l/I, 5/S, bear/koala, police car/oncoming police car, grinning/big-eyes;
- title "EXPERT Level N: Find the ___ among the ___ #shorts" (HARD the same with HARD);
- every video ends with a 1 s card "SUBSCRIBE for Level N+1 👆" in its language;
- EN/ES/PT only. No music, no women, no pigs, no holiday content, no "1%" hooks, no AI labels.
Each tier/language has its own numbering, starting at 1. Every Short has its own pair direction, grid, colours
and answer positions. Letter pairs are drawn at one shared scale, so l stays taller than I.
2026-12-12 v2: Shorts safe zone, zoom-in reveal, pair fairness check, pinned-comment line in each .txt.
Run from video_studio/:  python batches/waaw_ready_hx1.py
"""

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ready" / "hx1"
SHOP = "https://learncolortraceprint.etsy.com"
AMZ_URL = "https://www.amazon.com/s?i=stripbooks&rh=p_27%3ALearnColorTracePrint%2BPress"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"   # l vs I: serifs tell them apart
HARD_C, EXPERT_C = "#f08c00", "#d62828"

L = {
    "en": dict(hard="HARD", expert="EXPERT", lvl="Level", footer="Comment your time ⏱️", reveal="Found it?",
               end="SUBSCRIBE for Level {n} 👆", pin="What was your time? ⏱️ Level {n} is next.", file={"hard": "EN_HARD", "expert": "EN_EXPERT"},
               tags="find the odd one out, hard puzzle, expert level, odd one out, spot the odd one out, "
                    "visual puzzle, observation test, brain test, shorts",
               desc=("{secs}-second challenge: can you find {what} before the timer runs out? The answer is circled "
                     "at the end. Comment your time!\n\nNew HARD and EXPERT levels every week. Subscribe for the next "
                     f"level.\n\nPrintable puzzle books for kids: {SHOP}\nActivity books on Amazon: {AMZ_URL}")),
    "es": dict(hard="DIFÍCIL", expert="EXPERTO", lvl="Nivel", footer="Comenta tu tiempo ⏱️", reveal="¿Lo encontraste?",
               end="SUSCRÍBETE para el Nivel {n} 👆", pin="¿Cuál fue tu tiempo? ⏱️ El Nivel {n} viene después.", file={"hard": "ES_DIFICIL", "expert": "ES_EXPERTO"},
               tags="encuentra el diferente, reto difícil, nivel experto, encuentra el intruso, reto visual, "
                    "test de observación, acertijos, shorts",
               desc=("Reto de {secs} segundos: ¿puedes encontrar {what} antes de que se acabe el tiempo? La respuesta "
                     "aparece al final. ¡Comenta tu tiempo!\n\nNuevos niveles DIFÍCIL y EXPERTO cada semana. "
                     f"Suscríbete para el siguiente nivel.\n\nLibros de acertijos para imprimir: {SHOP}\n"
                     f"Libros de actividades en Amazon (en inglés): {AMZ_URL}")),
    "pt": dict(hard="DIFÍCIL", expert="EXPERT", lvl="Nível", footer="Comente seu tempo ⏱️", reveal="Achou?",
               end="INSCREVA-SE para o Nível {n} 👆", pin="Qual foi o seu tempo? ⏱️ O Nível {n} vem a seguir.", file={"hard": "PT_DIFICIL", "expert": "PT_EXPERT"},
               tags="ache o diferente, desafio difícil, nível expert, encontre o diferente, desafio visual, "
                    "teste de observação, quebra-cabeça, shorts",
               desc=("Desafio de {secs} segundos: você consegue achar {what} antes do tempo acabar? A resposta aparece "
                     "no final. Comente seu tempo!\n\nNovos níveis DIFÍCIL e EXPERT toda semana. Inscreva-se para o "
                     f"próximo nível.\n\nLivros de passatempos para imprimir (em inglês): {SHOP}\n"
                     f"Livros de atividades na Amazon (em inglês): {AMZ_URL}")),
}

# (lang, tier, n, odd, crowd, screen "find" text, title "find ... among ..." part, description "what",
#  cols, rows, bg, ink, seed)
B = [
    ("en", "hard", 1, "Q", "O", 'Find the "Q"', 'Find the "Q" among the "O"s', 'the "Q"', 12, 20, "#fff4e0", "#1d3557", 9201),
    ("en", "hard", 2, "B", "8", 'Find the "B"', 'Find the "B" among the "8"s', 'the "B"', 13, 22, "#eef6ff", "#14213d", 9202),
    ("en", "hard", 3, "d", "b", 'Find the "d"', 'Find the "d" among the "b"s', 'the "d"', 14, 24, "#f1fbef", "#2d6a4f", 9203),
    ("en", "hard", 4, "🐨", "🐻", "Find the 🐨", "Find the Koala 🐨 among the Bears 🐻", "the koala", 12, 20, "#e9f5fb", "#222222", 9204),
    ("en", "hard", 5, "S", "5", 'Find the "S"', 'Find the "S" among the "5"s', 'the "S"', 14, 24, "#fdf0f5", "#5a189a", 9205),
    ("en", "expert", 1, "q", "p", 'Find the 2 "q"s', 'Find the 2 "q"s among the "p"s', 'both "q"s', 15, 26, "#fffbe6", "#7f4f24", 9206),
    ("en", "expert", 2, "I", "l", 'Find the 2 "I"s', 'Find the 2 capital "I"s among the "l"s', 'both capital "I"s', 14, 24, "#f3efff", "#3c096c", 9207),
    ("en", "expert", 3, "🚔", "🚓", "Find the 2 🚔", "Find the 2 Oncoming Police Cars 🚔 among the 🚓", "both oncoming police cars", 13, 22, "#eef7f7", "#222222", 9208),
    ("en", "expert", 4, "😃", "😀", "Find the 2 😃", "Find the 2 Big-Eyed Faces 😃 among the 😀", "both big-eyed faces", 12, 20, "#fff8e1", "#222222", 9209),
    ("en", "expert", 5, "8", "B", 'Find the 2 "8"s', 'Find the 2 "8"s among the "B"s', 'both "8"s', 16, 28, "#e8f3ff", "#023e8a", 9210),
    ("es", "hard", 1, "O", "Q", 'Encuentra la "O"', 'Encuentra la "O" entre las "Q"', 'la "O"', 13, 22, "#fff1e6", "#9c2c2c", 9211),
    ("es", "hard", 2, "p", "q", 'Encuentra la "p"', 'Encuentra la "p" entre las "q"', 'la "p"', 12, 20, "#eef6ee", "#1b4332", 9212),
    ("es", "hard", 3, "🐻", "🐨", "Encuentra el 🐻", "Encuentra el oso 🐻 entre los koalas 🐨", "el oso", 13, 22, "#f6f0e8", "#222222", 9213),
    ("es", "expert", 1, "b", "d", 'Encuentra las 2 "b"', 'Encuentra las 2 "b" entre las "d"', 'las 2 "b"', 15, 26, "#e9f5fb", "#03045e", 9214),
    ("es", "expert", 2, "5", "S", 'Encuentra los 2 "5"', 'Encuentra los 2 "5" entre las "S"', 'los 2 "5"', 16, 28, "#fffbe6", "#6a040f", 9215),
    ("pt", "hard", 1, "l", "I", 'Ache o "l"', 'Ache o "l" minúsculo entre os "I"', 'o "l" minúsculo', 13, 22, "#f1fbef", "#081c15", 9216),
    ("pt", "hard", 2, "🚓", "🚔", "Ache o 🚓", "Ache a viatura de lado 🚓 entre as 🚔", "a viatura de lado", 12, 20, "#eef6ff", "#222222", 9217),
    ("pt", "hard", 3, "😀", "😃", "Ache o 😀", "Ache o 😀 entre os 😃", "o rosto de olhos pequenos", 12, 20, "#fdf0f5", "#222222", 9218),
    ("pt", "expert", 1, "Q", "O", 'Ache os 2 "Q"', 'Ache os 2 "Q" entre os "O"', 'os 2 "Q"', 13, 22, "#fff4e0", "#370617", 9219),
    ("pt", "expert", 2, "d", "b", 'Ache os 2 "d"', 'Ache os 2 "d" entre os "b"', 'os 2 "d"', 16, 28, "#f3efff", "#240046", 9220),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    index = []
    for lang, tier, n, odd, crowd, screen, find, what, cols, rows, bg, ink, seed in B:
        t = L[lang]
        badge = t[tier]
        secs = 5 if tier == "hard" else 3
        spec = PuzzleSpec(
            odd=odd, crowd=crowd, title=f"{t['lvl']} {n}: {screen}", cols=cols, rows=rows,
            search_seconds=secs, reveal_seconds=2.0, bg=bg, ink=ink, seed=seed, lang=lang,
            footer=t["footer"], reveal_text=t["reveal"], odd_count=1 if tier == "hard" else 2,
            badge=badge, badge_color=HARD_C if tier == "hard" else EXPERT_C,
            end_card=[t["end"].format(n=n + 1)], end_seconds=1.0,
            glyph_font=SERIF if {odd, crowd} == {"l", "I"} else "")
        name = f"{t['file'][tier]}-{n}"
        proj = make_project(spec, "waaw-shorts", topic=f"ready hx1 {lang} {tier} {n}")
        title = f"{badge} {t['lvl']} {n}: {find} #shorts"
        assert len(title) <= 100, (name, len(title))
        shutil.copy(proj.path("build/final.mp4"), OUT / f"{name}.mp4")
        desc = t["desc"].format(secs=secs, what=what)
        pin = t["pin"].format(n=n + 1)
        (OUT / f"{name}.txt").write_text(
            f"{title}\n{t['tags']}\n{desc}\n\n---\nPINNED COMMENT (post it as a comment, then pin it):\n{pin}\n",
            encoding="utf-8")
        index.append(dict(file=name, project=proj.path("").name, title=title, odd=odd, crowd=crowd,
                          odd_count=spec.odd_count, timer=secs, grid=f"{cols}x{rows}", seed=seed))
        print(name, "|", title)
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
