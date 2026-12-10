"""WaaW_Ready week 1 (made 2026-12-10): 20 unique 8 s Shorts in EN/ES/PT, delivered as MP4 + .txt to the
Google Drive folder WaaW_Ready. The owner uploads them by hand; this session no longer touches YouTube.

Owner's rules for this series (2026-12-08): EN/ES/PT only, ~20 a week, mostly 8 s Level and Spot It puzzles,
every Short truly different (no translated copies: each has its own pair, colours, grid and answer position).
Channel data (Nov 25 - Dec 9): look-alike letter/digit Levels lead (L1 10.3K, L5 7.7K, L4 6.4K); emoji Spot It
second (1-2.3K, hard look-alike pairs best); 17 s quizzes and shape/shadow/zoom quizzes trail.

Numbering continues after the highest number already on the channel (public or scheduled) on 2026-12-10:
EN "Level" 120 -> 121+, EN "Spot It! Level" 22 -> 23+, ES "Nivel" 30 -> 31+, PT "Nível" 60 -> 61+.
Pairs below were checked against every pair the channel has used (letters, digits, emoji); none repeat.
No music, no Gumroad link, no "1%" hooks, no people/pigs/holiday emoji, no AI labels.
Run from video_studio/:  python batches/waaw_ready_w1.py
"""

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "ready" / "w1"
SHOP = "https://learncolortraceprint.etsy.com"
AMZ_URL = "https://www.amazon.com/s?i=stripbooks&rh=p_27%3ALearnColorTracePrint%2BPress"

T = {
    "en": dict(
        level=dict(screen="Level {n}: Find the {o}", title='Find the Odd One Out: "{o}" Among the "{c}"s | Level {n} #shorts',
                   tags=["find the odd one out", "odd one out", "spot the odd one out", "find the letter",
                         "visual puzzle", "observation test", "brain test", "shorts"]),
        spot=dict(screen="Spot It! Level {n}: Find the {o}", title="Find the Odd Emoji: {on} Among the {cn} | Spot It! Level {n} #shorts",
                  tags=["find the odd emoji", "find the odd emoji out", "find the odd one out", "odd one out",
                        "visual puzzle", "observation test", "brain test", "shorts"]),
        footer="Comment your time ⏱️", reveal="Found it?",
        desc=("Can you find it before the timer ends? The answer is circled at the end. Comment your time!\n\n"
              "New puzzles every day. Subscribe so you don't miss the next level.\n\n"
              f"Printable puzzle books for kids: {SHOP}\nActivity books on Amazon: {AMZ_URL}")),
    "es": dict(
        level=dict(screen="Nivel {n}: Encuentra la {o}", title='Encuentra el diferente: la "{o}" entre las {c} | Nivel {n} #shorts',
                   tags=["encuentra el diferente", "encuentra el intruso", "encuentra la letra", "reto visual",
                         "test de observación", "acertijos", "shorts"]),
        spot=dict(screen="¡Encuéntralo! Nivel {n}: Busca el {o}", title="Encuentra el emoji diferente: {on} entre {cn} | Nivel {n} #shorts",
                  tags=["encuentra el emoji diferente", "encuentra el diferente", "encuéntralo", "reto visual",
                        "test de observación", "acertijos", "shorts"]),
        footer="Comenta tu tiempo ⏱️", reveal="¿Lo encontraste?",
        desc=("¿Puedes encontrarlo antes de que se acabe el tiempo? La respuesta aparece al final. ¡Comenta tu tiempo!\n\n"
              "Nuevos retos cada día. Suscríbete para no perderte el siguiente nivel.\n\n"
              f"Libros de acertijos para imprimir: {SHOP}\nLibros de actividades en Amazon (en inglés): {AMZ_URL}")),
    "pt": dict(
        level=dict(screen="Nível {n}: Ache o {o}", title='Ache o diferente: o "{o}" entre os "{c}" | Nível {n} #shorts',
                   tags=["ache o diferente", "encontre o diferente", "encontre a letra", "desafio visual",
                         "teste de observação", "quebra-cabeça", "shorts"]),
        spot=dict(screen="Nível {n}: Ache o {o}", title="Ache o emoji diferente: {on} entre {cn} | Nível {n} #shorts",
                  tags=["ache o emoji diferente", "encontre o diferente", "desafio visual", "teste de observação",
                        "jogos para crianças", "quebra-cabeça", "shorts"]),
        footer="Comente seu tempo ⏱️", reveal="Achou?",
        desc=("Você consegue achar antes do tempo acabar? A resposta aparece no final. Comente seu tempo!\n\n"
              "Desafio novo todo dia. Inscreva-se para não perder o próximo nível.\n\n"
              f"Livros de passatempos para imprimir (em inglês): {SHOP}\nLivros de atividades na Amazon (em inglês): {AMZ_URL}")),
}

# (lang, kind, number, odd, crowd, odd name, crowd name, bg, ink, cols, rows, seed)
# Names are only used in Spot It titles. Grids, colours and answer positions differ for every Short.
W1 = [
    ("en", "level", 121, "rn", "m", "", "", "#fff4e0", "#222222", 6, 9, 9101),
    ("en", "level", 122, "9", "g", "", "", "#eaf4ff", "#1d3557", 8, 12, 9102),
    ("en", "level", 123, "6", "b", "", "", "#f1fbef", "#2d6a4f", 9, 13, 9103),
    ("en", "level", 124, "j", "i", "", "", "#fdf0f5", "#5a189a", 9, 14, 9104),
    ("en", "level", 125, "C", "O", "", "", "#fffbe6", "#7f4f24", 8, 11, 9105),
    ("en", "spot", 23, "🙃", "🙂", "Upside-Down Face", "Smiling Faces", "#eef7f7", "#222222", 7, 10, 9106),
    ("en", "spot", 24, "🐠", "🐟", "Tropical Fish", "Fish", "#e8f3ff", "#222222", 6, 9, 9107),
    ("en", "spot", 25, "🌝", "🌕", "Moon Face", "Full Moons", "#e9ecf5", "#222222", 7, 10, 9108),
    ("es", "level", 31, "e", "c", "", "", "#fff1e6", "#9c2c2c", 9, 13, 9109),
    ("es", "level", 32, "t", "f", "", "", "#eef6ee", "#1b4332", 8, 12, 9110),
    ("es", "level", 33, "k", "h", "", "", "#f3efff", "#3c096c", 9, 14, 9111),
    ("es", "level", 34, "V", "U", "", "", "#e9f5fb", "#023e8a", 7, 10, 9112),
    ("es", "spot", 35, "😃", "😄", "la cara de ojos grandes", "las caras sonrientes", "#fff8e1", "#222222", 7, 10, 9113),
    ("es", "spot", 36, "🍠", "🥔", "el camote", "las papas", "#f6f0e8", "#222222", 6, 9, 9114),
    ("pt", "level", 61, "g", "q", "", "", "#eef4fb", "#14213d", 8, 12, 9115),
    ("pt", "level", 62, "7", "T", "", "", "#fdf3e7", "#6f1d1b", 8, 11, 9116),
    ("pt", "level", 63, "P", "F", "", "", "#f0f8f1", "#264653", 9, 13, 9117),
    ("pt", "level", 64, "c", "o", "", "", "#fbeff2", "#590d22", 9, 14, 9118),
    ("pt", "spot", 65, "🌲", "🌳", "o pinheiro", "as árvores", "#f3faef", "#222222", 7, 10, 9119),
    ("pt", "spot", 66, "🐙", "🦑", "o polvo", "as lulas", "#eaf6fb", "#222222", 6, 9, 9120),
]

# Spanish/Portuguese articles in on-screen text for letters: ES uses "la" for letters ("la e"),
# digits take "el"; PT uses "o" for both.
ES_DIGIT = "Nivel {n}: Encuentra el {o}"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for lang, kind, n, o, c, on, cn, bg, ink, cols, nrows, seed in W1:
        t, k = T[lang], T[lang][kind]
        screen = k["screen"]
        if lang == "es" and kind == "level" and o.isdigit():
            screen = ES_DIGIT
        spec = PuzzleSpec(odd=o, crowd=c, title=screen.format(n=n, o=o), cols=cols, rows=nrows, bg=bg, ink=ink,
                          seed=seed, footer=t["footer"], reveal_text=t["reveal"], lang=lang,
                          search_seconds=6.0, reveal_seconds=2.0)
        proj = make_project(spec, "waaw-shorts", topic=f"ready w1 {lang} {kind} {n}")
        title = k["title"].format(o=o, c=c, n=n, on=on, cn=cn)
        tags = k["tags"]
        proj.write_json("publish.json", {"title": title, "description": t["desc"], "tags": tags, "language": lang,
                                         "ai_disclosure": False, "made_for_kids": "OWNER_DECIDES",
                                         "privacy": "owner uploads by hand (WaaW_Ready)"})
        series = {"level": {"en": "Level", "es": "Nivel", "pt": "Nivel"}[lang], "spot": "SpotIt"}[kind]
        name = f"{lang.upper()}_{series}-{n}"
        shutil.copy(proj.root / "build" / "final.mp4", OUT / f"{name}.mp4")
        (OUT / f"{name}.txt").write_text(
            f"TITLE:\n{title}\n\nTAGS:\n{', '.join(tags)}\n\nDESCRIPTION:\n{t['desc']}\n", encoding="utf-8")
        rows.append({"name": name, "project": proj.root.name, "title": title})
        print(f"{name}\t{len(title)}\t{title}")
    (OUT / "index.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
