"""WaaW Shorts batch 13 (made 2026-12-08): "Number Hunt" 15-16 in 8 languages, 8 s, 0 credits.

Why: the channel's Dec 7 data shows 8-second numbered puzzles win (Level 1 ~10K views, Level 12 3.5K) and 17 s+
videos stall. Batch 6 singles ran 11 s with an end card; these are 6 s search + 2 s reveal, no end card.

Coordination with the other WaaW session (2026-12-07 notes):
- Do not reuse "Level"/"Nivel"/"Nível"/"Niveau"/"लेवल" numbers: the main series owns them. Digit puzzles run as
  their own localized series "Number Hunt" (batch 6 = 1-2, batch 7 = 3-4, batch 8 = 5-6, batch 9 = 7-8, batch 10 = 9-10, batch 11 = 11-12, batch 12 = 13-14), so this batch is 15-16.
  Pairs not used before by either session: 9-among-3s and 5-among-9s.
- No Gumroad link (it shows the owner's name), no "1%/99%" hooks, no music, no people/animals/holiday emoji:
  digits and letters only. FR/IT/HI Spot It emoji series belong to the other session; this is a different format.
Run from video_studio/:  python batches/waaw_batch13.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.puzzle import PuzzleSpec, make_project  # noqa: E402

SHOP = "https://learncolortraceprint.etsy.com"
# Amazon KDP books, filtered to the publisher name so only our own books show (added 2026-12-08).
AMZ_URL = "https://www.amazon.com/s?i=stripbooks&rh=p_27%3ALearnColorTracePrint%2BPress"
AMZ = {"en": "Activity books on Amazon", "es": "Libros de actividades en Amazon (en inglés)", "pt": "Livros de atividades na Amazon (em inglês)", "fr": "Livres d'activités sur Amazon (en anglais)", "id": "Buku aktivitas di Amazon (bahasa Inggris)", "vi": "Sách hoạt động trên Amazon (tiếng Anh)", "hi": "Amazon पर एक्टिविटी किताबें (अंग्रेज़ी में)", "ar": "كتب أنشطة على أمازون (بالإنجليزية)"}
AMZ_SEP = {"fr": " : "}

# Per language: series name, on-screen line, footer, reveal word, title, description, tags.
L = {
    "en": dict(s="Number Hunt", screen="Number Hunt {n}: Find the {o}", footer="Comment your time ⏱️",
               reveal="Found it?", title='Find the Different Number: "{o}" Among the {c}s | Number Hunt {n} #shorts',
               desc=("Can you find the different number before the timer ends? The answer is circled at the end. "
                     "Comment your time!\n\nNew puzzles every day. Subscribe so you don't miss the next one."
                     f"\n\nPrintable puzzle books for kids: {SHOP}"),
               tags=["find the different number", "find the odd one out", "odd one out", "number puzzle",
                     "visual puzzle", "observation test", "brain test", "shorts"]),
    "es": dict(s="Caza de Números", screen="Caza de Números {n}: Encuentra el {o}", footer="Comenta tu tiempo ⏱️",
               reveal="¿Lo encontraste?",
               title='Encuentra el número diferente: el "{o}" entre los {c} | Caza de Números {n} #shorts',
               desc=("¿Puedes encontrar el número diferente antes de que se acabe el tiempo? La respuesta aparece al "
                     "final. ¡Comenta tu tiempo!\n\nNuevos retos cada día. Suscríbete para no perderte el siguiente."
                     f"\n\nLibros de acertijos para imprimir: {SHOP}"),
               tags=["encuentra el diferente", "encuentra el número diferente", "encuentra el intruso",
                     "reto visual", "test de observación", "acertijos", "shorts"]),
    "pt": dict(s="Caça aos Números", screen="Caça aos Números {n}: Ache o {o}", footer="Comente seu tempo ⏱️",
               reveal="Achou?",
               title='Encontre o número diferente: o "{o}" entre os {c} | Caça aos Números {n} #shorts',
               desc=("Você consegue achar o número diferente antes do tempo acabar? A resposta aparece no final. "
                     "Comente seu tempo!\n\nDesafio novo todo dia. Inscreva-se para não perder o próximo."
                     f"\n\nLivros de passatempos para imprimir (em inglês): {SHOP}"),
               tags=["encontre o diferente", "ache o diferente", "encontre o número diferente", "desafio visual",
                     "teste de observação", "quebra-cabeça", "shorts"]),
    "fr": dict(s="Chasse aux Chiffres", screen="Chasse aux Chiffres {n} : Trouve le {o}",
               footer="Écris ton temps en commentaire ⏱️", reveal="Trouvé ?",
               title='Trouve l\'intrus : le "{o}" parmi les {c} | Chasse aux Chiffres {n} #shorts',
               desc=("Tu trouves le chiffre intrus avant la fin du chrono ? La réponse est entourée à la fin. "
                     "Écris ton temps en commentaire !\n\nUn nouveau défi chaque jour. Abonne-toi pour ne pas rater "
                     f"le suivant.\n\nLivres de jeux à imprimer (en anglais) : {SHOP}"),
               tags=["trouve l'intrus", "trouver l'intrus", "jeu d'observation", "énigme visuelle", "casse-tête",
                     "test d'observation", "shorts"]),
    "id": dict(s="Berburu Angka", screen="Berburu Angka {n}: Temukan {o}", footer="Tulis waktumu di komentar ⏱️",
               reveal="Ketemu?",
               title='Temukan Angka yang Berbeda: "{o}" di Antara {c} | Berburu Angka {n} #shorts',
               desc=("Bisakah kamu menemukan angka yang berbeda sebelum waktu habis? Jawabannya dilingkari di akhir. "
                     "Tulis waktumu di komentar!\n\nTantangan baru setiap hari. Subscribe supaya tidak ketinggalan."
                     f"\n\nBuku teka-teki untuk dicetak (bahasa Inggris): {SHOP}"),
               tags=["temukan yang berbeda", "cari yang berbeda", "tes ketelitian", "teka teki", "asah otak",
                     "tebak angka", "shorts"]),
    "vi": dict(s="Săn Số", screen="Săn Số {n}: Tìm số {o}", footer="Bình luận thời gian của bạn ⏱️",
               reveal="Bạn tìm thấy chưa?", title='Tìm số khác biệt: số "{o}" giữa các số {c} | Săn Số {n} #shorts',
               desc=("Bạn có tìm ra số khác biệt trước khi hết giờ không? Đáp án được khoanh tròn ở cuối. "
                     "Hãy bình luận thời gian của bạn!\n\nThử thách mới mỗi ngày. Đăng ký để không bỏ lỡ."
                     f"\n\nSách đố vui in được (tiếng Anh): {SHOP}"),
               tags=["tìm điểm khác biệt", "tìm số khác", "thử thách thị giác", "đố vui",
                     "kiểm tra khả năng quan sát", "shorts"]),
    "hi": dict(s="नंबर खोज", screen="नंबर खोज {n}: {o} ढूंढो!", footer="अपना समय कमेंट करें ⏱️", reveal="मिला?",
               title='अलग नंबर ढूंढो: {c} में छुपा "{o}" | नंबर खोज {n} #shorts',
               desc=("क्या आप टाइमर खत्म होने से पहले अलग नंबर ढूंढ सकते हैं? जवाब आखिर में गोले में दिखेगा। "
                     "अपना समय कमेंट करें!\n\nरोज़ नई पहेली। अगली मिस न हो, इसलिए सब्सक्राइब करें।"
                     f"\n\nप्रिंट करने वाली पहेली किताबें (अंग्रेज़ी में): {SHOP}"),
               tags=["अलग ढूंढो", "find the odd one out", "पहेली", "दिमागी पहेली", "आंखों की परीक्षा",
                     "brain test", "shorts"]),
    "ar": dict(s="صيد الأرقام", screen="صيد الأرقام {n}: ابحث عن {o}", footer="اكتب وقتك في التعليقات ⏱️",
               reveal="هل وجدته؟", title='ابحث عن الرقم المختلف: "{o}" بين {c} | صيد الأرقام {n} #shorts',
               desc=("هل تستطيع أن تجد الرقم المختلف قبل انتهاء الوقت؟ الإجابة محاطة بدائرة في النهاية. "
                     "اكتب وقتك في التعليقات!\n\nتحدٍ جديد كل يوم. اشترك حتى لا يفوتك التالي."
                     f"\n\nكتب ألغاز للطباعة (بالإنجليزية): {SHOP}"),
               tags=["ابحث عن المختلف", "اوجد المختلف", "ألغاز", "اختبار الملاحظة", "لغز", "تحدي", "shorts"]),
}

# Number Hunt 13 and 14: (odd, crowd, bg, cols, rows). Same pair per number across languages.
ROUNDS = {15: ("9", "3", "#eef6f8", 9, 14), 16: ("5", "9", "#fbf1ec", 9, 14)}
LANGS = ["en", "es", "pt", "fr", "id", "vi", "hi", "ar"]


def main() -> None:
    i = 0
    for n, (o, c, bg, cols, rows) in ROUNDS.items():
        for lang in LANGS:
            t = L[lang]
            spec = PuzzleSpec(odd=o, crowd=c, title=t["screen"].format(n=n, o=o), cols=cols, rows=rows, bg=bg,
                              seed=8300 + i, footer=t["footer"], reveal_text=t["reveal"], lang=lang,
                              search_seconds=6.0, reveal_seconds=2.0)
            proj = make_project(spec, "waaw-shorts", topic=f"{lang} number hunt {n} find {o} b13")
            title = t["title"].format(o=o, c=c, n=n)
            proj.write_json("publish.json", {
                "title": title, "description": t["desc"] + "\n" + AMZ[lang] + AMZ_SEP.get(lang, ": ") + AMZ_URL, "tags": t["tags"], "language": lang,
                "ai_disclosure": False, "made_for_kids": "OWNER_DECIDES", "privacy": "private",
            })
            print(f"{proj.root.name}\t{lang}\t{len(title)}\t{title}")
            i += 1


if __name__ == "__main__":
    main()
