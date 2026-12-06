# =============================================================================
# kueri.py — Kueri pencarian SLR berdasarkan Kata Kunci Abstrak Proposal BBC News
# Kata Kunci Asli: Klasifikasi Teks, BBC News, TF-IDF, Support Vector Machine,
#                  Multinomial Naive Bayes, SMOTE
# =============================================================================

TAHUN_MULAI = 2016
TAHUN_AKHIR = 2026

# --- Scopus (LIMIT-TO tidak berlaku di API; pakai DOCTYPE() dan LANGUAGE()) ---
SCOPUS = (
    'TITLE-ABS-KEY('
    '("text classification" OR "news classification") '
    'AND "TF-IDF" '
    'AND ("Support Vector Machine" OR "SVM" OR "Multinomial Naive Bayes" OR "Naive Bayes") '
    'AND ("BBC News" OR "SMOTE")'
    ') AND (DOCTYPE(ar) OR DOCTYPE(cp)) AND LANGUAGE(english)'
)

# --- Web of Science (TS = Topic) ---
WOS = (
    'TS=("text classification" OR "news classification") '
    'AND TS="TF-IDF" '
    'AND TS=("Support Vector Machine" OR SVM OR "Multinomial Naive Bayes" OR "Naive Bayes") '
    'AND TS=("BBC News" OR SMOTE)'
)

# --- ScienceDirect: field "title" (judul) AND "qs" (isi lengkap), masing-masing maks 250 karakter ---
SCIENCEDIRECT = [
    {
        "title": '"text classification" OR "news classification" OR "BBC News"',
        "qs": (
            '"TF-IDF" AND ("Support Vector Machine" OR "SVM" OR "Naive Bayes") '
            'AND ("BBC News" OR "SMOTE")'
        ),
    },
]
