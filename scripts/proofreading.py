"""Corrections to the reconciled text (proofreading/reconciled.md), each checked on the scan.

PROOFREADING: (PDF page, text as reconciled, text as printed). Each old text must occur exactly once on its page,
and a correction must keep the page's count of lines: the lines' geometry, the headings (layout.STRUCTURE) and the
hand-set lines are found by their place on the page. A line to drop becomes empty; a signature or date set at the right
of a line stays on it (layout.split_signatures sets it on a line of its own).

These are words every reading got wrong the same way, so the vote could not see them, and the book's obvious
misprints (listed in proofreading/book-errors.md and in the note on the text).
"""

PROOFREADING = [
    (30, "the movel\n", "the move-\n"),                         # a speck at the hyphen
    (255, "this arapagia of", "this ἀταραξία of"),              # the Greek, read as Latin letters
    # letters lost in the Cornell copy's print, supplied
    (256, "at anot.. time", "at another time"),
    (262, "that itsel is", "that itself is"),
    # the book's misprints (proofreading/book-errors.md)
    (479, "too, tutur on", "too, turn out"),
    (316, "ccrtainly be open", "certainly be open"),
    (444, "prove inadeqnate and give", "prove inadequate and give"),
    (1017, "essential spirtual being", "essential spiritual being"),
    (1252, "qua knowedge viewed", "qua knowledge viewed"),
    (1397, "content conceptualy compre-", "content conceptually compre-"),
    # the right ends of the first lines of p. 98, lost in the Cornell copy of Vol. I, supplied
    (258, "ar itself is both", "and itself is both"),
    (156, "relation: the Now\n", "relation: the Now is\n"),
    (156, "point to the No\n", "point to the Now\n"),
    (156, "relation is the trut\n", "relation is the truth\n"),
    (24, "at all. Hegel |", "at all. Hegel"),
    (261, "§. e. the philosophical observer", "§ i.e. the philosophical observer"),
    (1227, "II.—Q", ""),
    (409, "o ‘erthrown", "o’erthrown"),
    (1326, "“drama.” + The Epic", "“drama.” † The Epic"),
    # OCR-dropped first period in i.e. (verified against 1910 print)
    (97, "comes about, ie. the way", "comes about, i.e. the way"),
    (170, "“intending,” ie. it has", "“intending,” i.e. it has"),
    (178, "opposite, ie.", "opposite, i.e."),
    (186, "this medium; ie. this universal", "this medium; i.e. this universal"),
    (308, "to an other, ie. its relation", "to an other, i.e. its relation"),
    (370, "the real man, ie. his", "the real man, i.e. his"),
    (450, "individuality, ie. individuality", "individuality, i.e. individuality"),
    (451, "richer nature, ie.", "richer nature, i.e."),
    (479, "“share,” ie. fair", "“share,” i.e. fair"),
    (1401, "by an external, ie. alien", "by an external, i.e. alien"),
]

DATES_ON_PAGE = []

CORRECTIONS_1927 = []      # (none here)
