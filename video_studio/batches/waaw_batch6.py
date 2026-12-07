"""WaaW Shorts batch 6 (made 2026-12-07): 8 languages, Easy/Medium/Hard 3-in-1 test, subscribe end card (0 credits).

Why (memory/research/waaw_demand_2026-12-07.md):
- "find the different number" = 21K searches/mo at competition 20 (+43%); digit look-alikes are also the
  channel's best format -> number-heavy mix, searched phrases in titles/tags.
- 3-in-1 "Easy, Medium & Hard" Shorts break out (593x on one channel) and hold viewers longer -> 4 tests.
- Search demand comes mostly from PK/IN/VN, plus LatAm/ES and BR -> new languages PT, HI, AR, VI, ID, FR,
  scheduled in new morning/midday UTC slots that fit Asia, the Gulf, Europe and Brazil.
- Every video ends with a 1.2 s "new level every day - subscribe" card (no music).
New languages start their own level count at 1. Run from video_studio/:  python batches/waaw_batch6.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

SHOP = "https://learncolortraceprint.etsy.com"
FREE = "https://aymanboom.gumroad.com/l/free-sampler"

# Per-language text. {o}=odd symbol, {c}=crowd symbol, {n}=level.
L = {
    "en": dict(screen="Level {n}: Find the {o}", footer="Comment your time ⏱️", reveal="Found it?",
               end=["New level every day!", "🔔 Subscribe"], emh=["🟢 EASY", "🟡 MEDIUM", "🔴 HARD"],
               emh_screen="{lab}: Find the {o}",
               title='Find the Different Number: "{o}" Among the {c}s | Level {n} #shorts',
               title_emh="Find the Different Number: Easy, Medium & Hard | Can You Beat All 3? #shorts",
               desc=("Can you find the different one before the timer ends? The answer is circled at the end. "
                     "Comment your time!\n\nNew puzzle levels every day. Subscribe so you don't miss the next one."
                     f"\n\nPrintable puzzle books for kids: {SHOP}\nFREE 10-page sampler: {FREE}"),
               tags=["find the different number", "find the odd one out", "odd one out", "number puzzle",
                     "visual puzzle", "observation test", "brain test", "shorts"]),
    "es": dict(screen="Nivel {n}: Encuentra el {o}", footer="Comenta tu tiempo ⏱️", reveal="¿Lo encontraste?",
               end=["¡Nuevo nivel cada día!", "🔔 Suscríbete"], emh=["🟢 FÁCIL", "🟡 MEDIO", "🔴 DIFÍCIL"],
               emh_screen="{lab}: Encuentra el {o}",
               title='Encuentra el número diferente: el "{o}" entre los {c} | Nivel {n} #shorts',
               title_emh="Encuentra el diferente: Fácil, Medio y Difícil | ¿Superas los 3? #shorts",
               desc=("¿Puedes encontrar el diferente antes de que se acabe el tiempo? La respuesta aparece al final. "
                     "¡Comenta tu tiempo!\n\nNuevos niveles cada día. Suscríbete para no perderte el siguiente."
                     f"\n\nLibros de acertijos para imprimir: {SHOP}\nMuestra GRATIS de 10 páginas: {FREE}"),
               tags=["encuentra el diferente", "encuentra el número diferente", "encuentra el intruso",
                     "reto visual", "test de observación", "acertijos", "shorts"]),
    "pt": dict(screen="Nível {n}: Ache o {o}", footer="Comente seu tempo ⏱️", reveal="Achou?",
               end=["Nível novo todo dia!", "🔔 Inscreva-se"], emh=["🟢 FÁCIL", "🟡 MÉDIO", "🔴 DIFÍCIL"],
               emh_screen="{lab}: Ache o {o}",
               title='Encontre o número diferente: o "{o}" entre os {c} | Nível {n} #shorts',
               title_emh="Encontre o diferente: Fácil, Médio e Difícil | Você passa nos 3? #shorts",
               desc=("Você consegue achar o diferente antes do tempo acabar? A resposta aparece no final. "
                     "Comente seu tempo!\n\nNível novo todo dia. Inscreva-se para não perder o próximo."
                     f"\n\nLivros de passatempos para imprimir (em inglês): {SHOP}\nAmostra GRÁTIS de 10 páginas: {FREE}"),
               tags=["encontre o diferente", "ache o diferente", "encontre o número diferente", "desafio visual",
                     "teste de observação", "quebra-cabeça", "shorts"]),
    "fr": dict(screen="Niveau {n} : Trouve le {o}", footer="Écris ton temps en commentaire ⏱️", reveal="Trouvé ?",
               end=["Un nouveau niveau chaque jour !", "🔔 Abonne-toi"], emh=["🟢 FACILE", "🟡 MOYEN", "🔴 DIFFICILE"],
               emh_screen="{lab} : Trouve le {o}",
               title='Trouve l\'intrus : le "{o}" parmi les {c} | Niveau {n} #shorts',
               title_emh="Trouve l'intrus : Facile, Moyen et Difficile | Tu réussis les 3 ? #shorts",
               desc=("Tu trouves l'intrus avant la fin du chrono ? La réponse est entourée à la fin. "
                     "Écris ton temps en commentaire !\n\nUn nouveau niveau chaque jour. Abonne-toi pour ne pas rater le suivant."
                     f"\n\nLivres de jeux à imprimer (en anglais) : {SHOP}\nÉchantillon GRATUIT de 10 pages : {FREE}"),
               tags=["trouve l'intrus", "trouver l'intrus", "jeu d'observation", "énigme visuelle", "casse-tête",
                     "test d'observation", "shorts"]),
    "id": dict(screen="Level {n}: Temukan {o}", footer="Tulis waktumu di komentar ⏱️", reveal="Ketemu?",
               end=["Level baru setiap hari!", "🔔 Subscribe"], emh=["🟢 MUDAH", "🟡 SEDANG", "🔴 SULIT"],
               emh_screen="{lab}: Temukan {o}",
               title='Temukan Angka yang Berbeda: "{o}" di Antara {c} | Level {n} #shorts',
               title_emh="Temukan yang Berbeda: Mudah, Sedang & Sulit | Bisa Lewati Ketiganya? #shorts",
               desc=("Bisakah kamu menemukan yang berbeda sebelum waktu habis? Jawabannya dilingkari di akhir. "
                     "Tulis waktumu di komentar!\n\nLevel baru setiap hari. Subscribe supaya tidak ketinggalan."
                     f"\n\nBuku teka-teki untuk dicetak (bahasa Inggris): {SHOP}\nContoh GRATIS 10 halaman: {FREE}"),
               tags=["temukan yang berbeda", "cari yang berbeda", "tes ketelitian", "teka teki", "asah otak",
                     "tebak angka", "shorts"]),
    "vi": dict(screen="Cấp {n}: Tìm số {o}", footer="Bình luận thời gian của bạn ⏱️", reveal="Bạn tìm thấy chưa?",
               end=["Cấp độ mới mỗi ngày!", "🔔 Đăng ký"], emh=["🟢 DỄ", "🟡 VỪA", "🔴 KHÓ"],
               emh_screen="{lab}: Tìm số {o}",
               title='Tìm số khác biệt: số "{o}" giữa các số {c} | Cấp {n} #shorts',
               title_emh="Tìm điểm khác biệt: Dễ, Vừa và Khó | Bạn vượt qua cả 3? #shorts",
               desc=("Bạn có tìm ra số khác biệt trước khi hết giờ không? Đáp án được khoanh tròn ở cuối. "
                     "Hãy bình luận thời gian của bạn!\n\nCấp độ mới mỗi ngày. Đăng ký để không bỏ lỡ."
                     f"\n\nSách đố vui in được (tiếng Anh): {SHOP}\nMẫu MIỄN PHÍ 10 trang: {FREE}"),
               tags=["tìm điểm khác biệt", "tìm số khác", "thử thách thị giác", "đố vui",
                     "kiểm tra khả năng quan sát", "shorts"]),
    "hi": dict(screen="लेवल {n}: {o} ढूंढो!", footer="अपना समय कमेंट करें ⏱️", reveal="मिला?",
               end=["रोज़ नया लेवल!", "🔔 सब्सक्राइब करें"], emh=["🟢 आसान", "🟡 मध्यम", "🔴 कठिन"],
               emh_screen="{lab}: {o} ढूंढो!",
               title='अलग नंबर ढूंढो: {c} में छुपा "{o}" | लेवल {n} #shorts',
               title_emh="अलग नंबर ढूंढो: आसान, मध्यम और कठिन | क्या आप तीनों पार कर पाएंगे? #shorts",
               desc=("क्या आप टाइमर खत्म होने से पहले अलग वाला ढूंढ सकते हैं? जवाब आखिर में गोले में दिखेगा। "
                     "अपना समय कमेंट करें!\n\nरोज़ नया लेवल। अगला लेवल मिस न हो, इसलिए सब्सक्राइब करें।"
                     f"\n\nप्रिंट करने वाली पहेली किताबें (अंग्रेज़ी में): {SHOP}\n10 पेज का फ्री सैंपल: {FREE}"),
               tags=["अलग ढूंढो", "find the odd one out", "पहेली", "दिमागी पहेली", "आंखों की परीक्षा",
                     "brain test", "shorts"]),
    "ar": dict(screen="المستوى {n}: ابحث عن {o}", footer="اكتب وقتك في التعليقات ⏱️", reveal="هل وجدته؟",
               end=["مستوى جديد كل يوم!", "🔔 اشترك"], emh=["🟢 سهل", "🟡 متوسط", "🔴 صعب"],
               emh_screen="{lab}: ابحث عن {o}",
               title='ابحث عن الرقم المختلف: "{o}" بين {c} | المستوى {n} #shorts',
               title_emh="ابحث عن المختلف: سهل ومتوسط وصعب | هل تنجح في الثلاثة؟ #shorts",
               desc=("هل تستطيع أن تجد المختلف قبل انتهاء الوقت؟ الإجابة محاطة بدائرة في النهاية. "
                     "اكتب وقتك في التعليقات!\n\nمستوى جديد كل يوم. اشترك حتى لا يفوتك المستوى التالي."
                     f"\n\nكتب ألغاز للطباعة (بالإنجليزية): {SHOP}\nعينة مجانية من 10 صفحات: {FREE}"),
               tags=["ابحث عن المختلف", "اوجد المختلف", "ألغاز", "اختبار الملاحظة", "لغز", "تحدي", "shorts"]),
}

# Singles: (lang, level, odd, crowd, bg, cols, rows)
SINGLES = [
    ("en", 29, "0", "8", "#fdf2e9", 8, 11), ("en", 30, "5", "2", "#eef6fd", 8, 12),
    ("es", 29, "0", "8", "#f0f9f2", 8, 11), ("es", 30, "5", "2", "#fff4f4", 8, 12),
    ("pt", 1, "9", "6", "#fff7e0", 7, 10), ("pt", 2, "8", "3", "#eef2fd", 8, 11),
    ("fr", 1, "9", "6", "#f4f0fd", 7, 10), ("fr", 2, "8", "3", "#fdf6ee", 8, 11),
    ("id", 1, "9", "6", "#eefaf0", 7, 10), ("id", 2, "8", "3", "#fdf2e9", 8, 11),
    ("vi", 1, "9", "6", "#e8f4ff", 7, 10), ("vi", 2, "8", "3", "#fff0f3", 8, 11),
    ("hi", 1, "9", "6", "#fffbe6", 7, 10), ("hi", 2, "8", "3", "#eefbe9", 8, 11),
    ("ar", 1, "9", "6", "#f4f0ff", 7, 10), ("ar", 2, "8", "3", "#fff7e0", 8, 11),
]
# Easy/Medium/Hard: lang -> three (odd, crowd) rounds
EMH = {
    "en": [("4", "1"), ("5", "6"), ("8", "B")],
    "es": [("7", "2"), ("3", "5"), ("0", "O")],
    "pt": [("3", "7"), ("6", "0"), ("5", "S")],
    "hi": [("9", "4"), ("6", "5"), ("B", "8")],
}
EMH_GRID = [(5, 7, 5.0, "#eefaf0"), (7, 10, 7.0, "#fffbe6"), (8, 12, 9.0, "#fff0f3")]


def publish_json(proj, lang, title):
    t = L[lang]
    proj.write_json("publish.json", {
        "title": title, "description": t["desc"], "tags": t["tags"], "language": lang,
        "ai_disclosure": False, "made_for_kids": "OWNER_DECIDES", "privacy": "private",
    })


def main() -> None:
    out = []
    for i, (lang, n, o, c, bg, cols, rows) in enumerate(SINGLES):
        t = L[lang]
        spec = PuzzleSpec(odd=o, crowd=c, title=t["screen"].format(n=n, o=o), cols=cols, rows=rows, bg=bg,
                          seed=6000 + i, footer=t["footer"], reveal_text=t["reveal"], lang=lang, end_card=t["end"],
                          search_seconds=7.0)
        proj = make_project(spec, "waaw-shorts", topic=f"{lang} level {n} find {o} b6")
        title = t["title"].format(o=o, c=c, n=n)
        publish_json(proj, lang, title)
        out.append((proj.root.name, lang, title))
    for j, (lang, rounds) in enumerate(EMH.items()):
        t = L[lang]
        specs = []
        for k, ((o, c), (cols, rows, secs, bg)) in enumerate(zip(rounds, EMH_GRID)):
            specs.append(PuzzleSpec(odd=o, crowd=c, title=t["emh_screen"].format(lab=t["emh"][k], o=o),
                                    cols=cols, rows=rows, bg=bg, seed=6100 + 10 * j + k, footer=t["footer"],
                                    reveal_text=t["reveal"], lang=lang, search_seconds=secs, reveal_seconds=1.5,
                                    end_card=t["end"] if k == 2 else []))
        proj = make_project(specs, "waaw-shorts", topic=f"{lang} easy medium hard b6")
        publish_json(proj, lang, t["title_emh"])
        out.append((proj.root.name, lang, t["title_emh"]))
    for name, lang, title in out:
        print(f"{name}\t{lang}\t{title}")


if __name__ == "__main__":
    main()
