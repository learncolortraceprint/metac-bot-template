"""WaaW_Ready weekly batch 3 (made 2026-12-23): 5 HARD + 1 EXPERT + 8 Number Hunt + 6 regular Level/Spot It.
Mix from the wk2 results (memory/perf/waaw_ready_wk2_results_20261223.json): Number Hunt 3/3 took off, EXPERT 0/1.
Based on waaw_ready_hx1.py. Render only: MP4 + .txt to Drive WaaW_Ready.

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
Run from video_studio/:  python batches/waaw_ready_wk3.py
"""

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ready" / "wk3"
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


# Regular 8 s Level / Spot It and Number Hunt texts (same as waaw_ready_w1.py / waaw_batch13.py, EN/ES/PT only).
R = {
    "en": dict(level=("Level {n}: Find the {o}", 'Find the Odd One Out: "{o}" Among the "{c}"s | Level {n} #shorts',
                      "find the odd one out, odd one out, spot the odd one out, find the letter, visual puzzle, observation test, brain test, shorts"),
               spot=("Spot It! Level {n}: Find the {o}", "Find the Odd Emoji: {on} Among the {cn} | Spot It! Level {n} #shorts",
                     "find the odd emoji, find the odd emoji out, find the odd one out, odd one out, visual puzzle, observation test, brain test, shorts"),
               nh=("Number Hunt {n}: Find the {o}", 'Find the Different Number: "{o}" Among the {c}s | Number Hunt {n} #shorts',
                   "find the different number, find the odd one out, odd one out, number puzzle, visual puzzle, observation test, brain test, shorts"),
               nh_end="SUBSCRIBE for Number Hunt {n} 👆", nh_pin="What was your time? ⏱️ Number Hunt {n} is next.",
               desc=("Can you find it before the timer ends? The answer is circled at the end. Comment your time!\n\n"
                     f"New puzzles every week. Subscribe so you don't miss the next one.\n\nPrintable puzzle books for kids: {SHOP}\nActivity books on Amazon: {AMZ_URL}")),
    "es": dict(level=("Nivel {n}: Encuentra la {o}", 'Encuentra el diferente: la "{o}" entre las {c} | Nivel {n} #shorts',
                      "encuentra el diferente, encuentra el intruso, encuentra la letra, reto visual, test de observación, acertijos, shorts"),
               spot=("¡Encuéntralo! Nivel {n}: Busca el {o}", "Encuentra el emoji diferente: {on} entre {cn} | Nivel {n} #shorts",
                     "encuentra el emoji diferente, encuentra el diferente, encuéntralo, reto visual, test de observación, acertijos, shorts"),
               nh=("Caza de Números {n}: Encuentra el {o}", 'Encuentra el número diferente: el "{o}" entre los {c} | Caza de Números {n} #shorts',
                   "encuentra el diferente, encuentra el número diferente, encuentra el intruso, reto visual, test de observación, acertijos, shorts"),
               nh_end="SUSCRÍBETE para Caza de Números {n} 👆", nh_pin="¿Cuál fue tu tiempo? ⏱️ Caza de Números {n} viene después.",
               desc=("¿Puedes encontrarlo antes de que se acabe el tiempo? La respuesta aparece al final. ¡Comenta tu tiempo!\n\n"
                     f"Nuevos retos cada semana. Suscríbete para no perderte el siguiente.\n\nLibros de acertijos para imprimir: {SHOP}\nLibros de actividades en Amazon (en inglés): {AMZ_URL}")),
    "pt": dict(level=("Nível {n}: Ache o {o}", 'Ache o diferente: o "{o}" entre os "{c}" | Nível {n} #shorts',
                      "ache o diferente, encontre o diferente, encontre a letra, desafio visual, teste de observação, quebra-cabeça, shorts"),
               spot=("Nível {n}: Ache o {o}", "Ache o emoji diferente: {on} entre {cn} | Nível {n} #shorts",
                     "ache o emoji diferente, encontre o diferente, desafio visual, teste de observação, jogos para crianças, quebra-cabeça, shorts"),
               nh=("Caça aos Números {n}: Ache o {o}", 'Encontre o número diferente: o "{o}" entre os {c} | Caça aos Números {n} #shorts',
                   "encontre o diferente, ache o diferente, encontre o número diferente, desafio visual, teste de observação, quebra-cabeça, shorts"),
               nh_end="INSCREVA-SE para Caça aos Números {n} 👆", nh_pin="Qual foi o seu tempo? ⏱️ Caça aos Números {n} vem a seguir.",
               desc=("Você consegue achar antes do tempo acabar? A resposta aparece no final. Comente seu tempo!\n\n"
                     f"Desafio novo toda semana. Inscreva-se para não perder o próximo.\n\nLivros de passatempos para imprimir (em inglês): {SHOP}\nLivros de atividades na Amazon (em inglês): {AMZ_URL}")),
}

# HARD / EXPERT: (lang, tier, n, odd, crowd, screen, title part, desc "what", cols, rows, bg, ink, seed)
B = [
    ("en", "hard", 8, "O", "Q", 'Find the "O"', 'Find the "O" among the "Q"s', 'the "O"', 13, 22, "#eaf4ff", "#14213d", 9401),
    ("en", "hard", 9, "🐻", "🐨", "Find the 🐻", "Find the Bear 🐻 among the Koalas 🐨", "the bear", 12, 20, "#f6f0e8", "#222222", 9402),
    ("en", "expert", 8, "S", "5", 'Find the 2 "S"s', 'Find the 2 "S"s among the "5"s', 'both "S"s', 15, 26, "#fff4e0", "#9d0208", 9433),
    ("es", "hard", 5, "d", "b", 'Encuentra la "d"', 'Encuentra la "d" entre las "b"', 'la "d"', 15, 26, "#f1fbef", "#1b4332", 9404),
    ("es", "hard", 6, "🚔", "🚓", "Encuentra la 🚔", "Encuentra la patrulla de frente 🚔 entre las 🚓", "la patrulla de frente", 13, 22, "#eef6ff", "#222222", 9405),
    ("pt", "hard", 5, "q", "p", 'Ache o "q"', 'Ache o "q" entre os "p"', 'o "q"', 14, 24, "#fdf0f5", "#5a189a", 9406),
]

# Regular 8 s puzzles: (lang, kind, n, odd, crowd, odd name, crowd name, cols, rows, bg, ink, seed)
REG = [
    ("en", "level", 127, "R", "P", "", "", 8, 12, "#fffbe6", "#7f4f24", 9411),
    ("en", "spot", 27, "🐌", "🐛", "Snail", "Caterpillars", 7, 10, "#f1fbef", "#222222", 9412),
    ("es", "level", 39, "m", "n", "", "", 9, 13, "#f3efff", "#3c096c", 9413),
    ("es", "spot", 40, "🌵", "🌴", "el cactus", "las palmeras", 7, 10, "#fff1e6", "#222222", 9444),
    ("pt", "level", 69, "G", "C", "", "", 8, 11, "#e9f5fb", "#003049", 9415),
    ("pt", "spot", 70, "🥝", "🍈", "o kiwi", "os melões", 7, 10, "#fdf3e7", "#222222", 9416),
]

# Number Hunt: (lang, n, odd, crowd, cols, rows, bg, ink, seed)
NH = [
    ("en", 19, "1", "7", 9, 14, "#f3faef", "#264653", 9421),
    ("en", 20, "9", "6", 10, 15, "#fbeff2", "#590d22", 9422),
    ("es", 19, "3", "8", 9, 14, "#eef6f8", "#14213d", 9423),
    ("es", 20, "0", "6", 10, 15, "#fff8e1", "#6a040f", 9424),
    ("es", 21, "4", "1", 10, 16, "#eaf4ff", "#023e8a", 9425),
    ("pt", 19, "2", "7", 9, 14, "#f6f0e8", "#5a189a", 9456),
    ("pt", 20, "8", "0", 10, 15, "#eef7f7", "#1d3557", 9427),
    ("pt", 21, "6", "5", 10, 16, "#fff4e0", "#7b2cbf", 9428),
]


def _write(name, proj, title, tags, desc, pin, index, **extra):
    assert len(title) <= 100, (name, len(title))
    shutil.copy(proj.path("build/final.mp4"), OUT / f"{name}.mp4")
    (OUT / f"{name}.txt").write_text(
        f"{title}\n{tags}\n{desc}\n\n---\nPINNED COMMENT (post it as a comment, then pin it):\n{pin}\n", encoding="utf-8")
    index.append(dict(file=name, project=proj.path("").name, title=title, **extra))
    print(name, "|", title)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    index = []
    for lang, tier, n, odd, crowd, screen, find, what, cols, rows, bg, ink, seed in B:
        t = L[lang]
        badge, secs = t[tier], (5 if tier == "hard" else 3)
        spec = PuzzleSpec(
            odd=odd, crowd=crowd, title=f"{t['lvl']} {n}: {screen}", cols=cols, rows=rows,
            search_seconds=secs, reveal_seconds=2.0, bg=bg, ink=ink, seed=seed, lang=lang,
            footer=t["footer"], reveal_text=t["reveal"], odd_count=1 if tier == "hard" else 2,
            badge=badge, badge_color=HARD_C if tier == "hard" else EXPERT_C,
            end_card=[t["end"].format(n=n + 1)], end_seconds=1.0,
            glyph_font=SERIF if {odd, crowd} == {"l", "I"} else "")
        proj = make_project(spec, "waaw-shorts", topic=f"ready wk3 {lang} {tier} {n}")
        _write(f"{t['file'][tier]}-{n}", proj, f"{badge} {t['lvl']} {n}: {find} #shorts", t["tags"],
               t["desc"].format(secs=secs, what=what), t["pin"].format(n=n + 1), index,
               kind=tier, odd=odd, crowd=crowd, grid=f"{cols}x{rows}", seed=seed)
    for lang, kind, n, o, c, on, cn, cols, rows, bg, ink, seed in REG:
        t, r = L[lang], R[lang]
        screen, ttl, tags = r[kind]
        if lang == "es" and kind == "level" and o.isdigit():
            screen = "Nivel {n}: Encuentra el {o}"
        spec = PuzzleSpec(odd=o, crowd=c, title=screen.format(n=n, o=o), cols=cols, rows=rows, bg=bg, ink=ink,
                          seed=seed, footer=t["footer"], reveal_text=t["reveal"], lang=lang,
                          search_seconds=6.0, reveal_seconds=2.0, end_card=[t["end"].format(n=n + 1)], end_seconds=1.0)
        proj = make_project(spec, "waaw-shorts", topic=f"ready wk3 {lang} {kind} {n}")
        series = {"level": {"en": "Level", "es": "Nivel", "pt": "Nivel"}[lang], "spot": "SpotIt"}[kind]
        _write(f"{lang.upper()}_{series}-{n}", proj, ttl.format(o=o, c=c, n=n, on=on, cn=cn), tags, r["desc"],
               t["pin"].format(n=n + 1), index, kind=kind, odd=o, crowd=c, grid=f"{cols}x{rows}", seed=seed)
    for lang, n, o, c, cols, rows, bg, ink, seed in NH:
        t, r = L[lang], R[lang]
        screen, ttl, tags = r["nh"]
        spec = PuzzleSpec(odd=o, crowd=c, title=screen.format(n=n, o=o), cols=cols, rows=rows, bg=bg, ink=ink,
                          seed=seed, footer=t["footer"], reveal_text=t["reveal"], lang=lang,
                          search_seconds=6.0, reveal_seconds=2.0, end_card=[r["nh_end"].format(n=n + 1)], end_seconds=1.0)
        proj = make_project(spec, "waaw-shorts", topic=f"ready wk3 {lang} numberhunt {n}")
        _write(f"{lang.upper()}_NumberHunt-{n}", proj, ttl.format(o=o, c=c, n=n), tags, r["desc"],
               r["nh_pin"].format(n=n + 1), index, kind="numberhunt", odd=o, crowd=c, grid=f"{cols}x{rows}", seed=seed)
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
