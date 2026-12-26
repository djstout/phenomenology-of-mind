<p align="center">
  <img src="artwork/cover.jpg" alt="Cover of the Anamnesis Edition: G. W. F. Hegel, The Phenomenology of Mind, translated by J. B. Baillie" width="260">
</p>

<h1 align="center">The Phenomenology of Mind</h1>

<p align="center">
  <em>by G. W. F. Hegel · translated by J. B. Baillie · London: Swan Sonnenschein &amp; Co., 1910</em><br>
  An Anamnesis Edition for phones, e-readers and print
</p>

<p align="center">
  <a href="https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.epub"><b>Anamnesis Edition EPUB</b></a> ·
  <a href="https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.pdf"><b>Anamnesis Edition PDF</b></a> ·
  <a href="https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.mobi"><b>Kindle MOBI</b></a><br>
  <a href="https://archive.org/details/cu31924097557171">Original book, Vol. I (scan)</a> ·
  <a href="https://archive.org/details/phenomenologyofm02hege">Vol. II (scan)</a> ·
  <a href="https://github.com/djstout/phenomenology-of-mind/releases">All releases</a>
</p>

---

*The Phenomenology of Mind* (1807) follows consciousness from the bare certainty of the senses, through perception,
self-consciousness, reason, the ethical life of peoples, culture, morality and religion, to the absolute knowledge in
which mind knows itself. It is Hegel's first great work and the entrance to his system. J. B. Baillie's translation of
1910 was the first in English. This Anamnesis Edition rebuilds its two volumes from scans, so you can read it
comfortably on a phone or e-reader, or print it.

## Downloads

### The Anamnesis Edition

| File | Description |
|---|---|
| [**EPUB**](https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.epub) | For a phone, tablet or e-reader: Apple Books, KOReader, Kobo, Moon+ Reader, ReadEra, Thorium and others. This is the edition at its best. |
| [**PDF**](https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.pdf) | For a computer, or for printing: 666 pages at 6 × 9 inches, with every link working. |
| [**MOBI**](https://github.com/djstout/phenomenology-of-mind/releases/latest/download/The.Phenomenology.of.Mind.mobi) | For a Kindle: its web browser downloads this file straight to the Kindle (a Kindle's browser will not download an EPUB). It reads like the EPUB. |

### The original book

| File | Description |
|---|---|
| [**Volume I (scan)**](https://archive.org/details/cu31924097557171) | Cornell University's copy, scanned for the Internet Archive. |
| [**Volume II (scan)**](https://archive.org/details/phenomenologyofm02hege) | The University of Illinois's copy, scanned for the Internet Archive. |
| [**Volume II, second copies**](https://archive.org/details/cu31924091023832) | Cornell's copy and [the Pontifical Institute of Mediaeval Studies, Toronto](https://archive.org/details/phenomenologyof02hege), read beside it. |

Use them to check anything in this edition.

## Why this edition

The *Phenomenology* is not on Project Gutenberg or Standard Ebooks, and Wikisource's transcription of Baillie's
translation is incomplete. Otherwise it is free only as scans with their raw OCR, which lose the italics, run the notes
into the text and break the words hyphenated across lines.

## What the edition adds

- **Baillie's bracketed summaries**, printed in small type before many sections, kept at their places.
- **All 219 notes**, Baillie's and Hegel's, each tied to its mark and giving its page.
- **The book's headings in the Contents**, from the parts (AA) to (DD) down to the lettered sections, so you can find
  your place by them.
- **The italics.** None of the readings keeps them. They were recovered by measuring the slant of every word on the
  scan and checked by eye.
- **Both volumes in one book**, with the printed page numbers (the volumes are paged continuously), so "go to page"
  in your reader uses the 1910 pages.
- **A layout that adapts.** Your reader's font, size and day, sepia and dark modes are respected.

## How accurate is it?

No paid OCR was used. Volume II was read by the Internet Archive's OCR and Apple Vision, and two further copies of it
were read beside it. Volume I survives in only one scan, so it was read three ways: the Internet Archive's OCR, Apple
Vision and Tesseract. Where the readings differ, the reading most of them share was taken, and every place that did
not settle it was checked on the scan.

- The corrections live in [`scripts/proofreading.py`](scripts/proofreading.py),
  [`proofreading/word-fixes.tsv`](proofreading/word-fixes.tsv) and the places decided by eye in
  [`scripts/settled.py`](scripts/settled.py), each checked against the scan. The book's few obvious misprints, and
  the letters supplied where Cornell's copy of Volume I failed to print, are listed in
  [`proofreading/book-errors.md`](proofreading/book-errors.md).
- Baillie's revision of 1931 is not used: this edition follows the first edition of 1910.

A misreading that all the readings share can still slip through. Before you quote the book, check the scan: every
page is marked.

### Found a mistake?

[Open an issue](https://github.com/djstout/phenomenology-of-mind/issues) with the page number, what the edition
says, and what the scan says. Corrections confirmed against the scan go into the next release.

## Building it yourself

Everything is built from the readings of the scans in `proofreading/readings/` and `original/`, which are never
edited. All corrections live in the scripts and the lists in `proofreading/`, so every change to the text can be
traced.

You'll need Python 3 and Pillow. The PDF needs [WeasyPrint](https://weasyprint.org), and checking needs
[EPUBCheck](https://www.w3.org/publishing/epubcheck/). Remaking the readings of the scans needs macOS (for Apple
Vision), Tesseract and the scans' page images (see `scripts/read_scan.py`).

```sh
python3 scripts/reconcile.py     # the readings compared and settled
python3 scripts/layout.py        # the text laid out from the settled readings and the line geometry
python3 scripts/notes.py         # the notes, tied to their marks
python3 scripts/find_italics.py  # the italics, from the slant of each word, and the quotation marks
python3 scripts/build_epub.py    # the EPUB, in a few seconds
python3 scripts/check_epub.py    # XML errors, broken links and leftovers
python3 scripts/build_pdf.py     # the PDF (brew install weasyprint)
epubcheck "build/The Phenomenology of Mind.epub"   # the official validator (brew install epubcheck)
```

### What's where

```
original/        the scans of both volumes, their OCR (the Internet Archive's hOCR) and page numbers;
                 the second copies of Volume II in witnesses/
artwork/         the cover
scripts/
  read_scan.py         the Apple Vision reading of every page
  read_tesseract.py    Tesseract's reading of Volume I, its third reading
  read_witnesses.py    the Apple Vision reading of the second copies of Volume II
  reconcile.py         the readings compared and settled, word by word (settled.py: the places decided by eye)
  proofreading.py      every correction, checked against the scan
  text.py              the settled text with those corrections, which the other scripts read
  layout.py            paragraphs, headings and summaries, from the position and size of each line
  notes.py             ties each note to its mark
  read_slant.py        measures how much every word on the scan leans (index_draft.py: the hOCR word boxes)
  find_italics.py      turns that into the italics; also sets the quotation marks
  build_epub.py        turns all that into the EPUB
  build_pdf.py         typesets the EPUB as a PDF
  check_epub.py        checks a build and counts known problems
  make_release.py      builds, checks and publishes a GitHub release
proofreading/    the readings, the settled text, the italics, the book's own mistakes, and the note on the text
docs/            the plan
build/           the EPUB (the PDF is attached to releases instead)
```

## Copyright and sources

**This edition is in the public domain**: the translation was published in 1910, and J. B. Baillie died in 1940.

The scans are on the Internet Archive: Volume I, Cornell University's copy,
[cu31924097557171](https://archive.org/details/cu31924097557171); Volume II, the University of Illinois's copy,
[phenomenologyofm02hege](https://archive.org/details/phenomenologyofm02hege). The second copies of Volume II read
beside it are Cornell's, [cu31924091023832](https://archive.org/details/cu31924091023832), and the Pontifical Institute of
Mediaeval Studies, Toronto, [phenomenologyof02hege](https://archive.org/details/phenomenologyof02hege).
