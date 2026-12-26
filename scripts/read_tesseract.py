#!/usr/bin/env python3
"""Tesseract's reading of Volume I's scan, as a third vote for scripts/reconcile.py.

    python3 scripts/read_tesseract.py            # every leaf of Volume I without a reading yet
    python3 scripts/read_tesseract.py 30-40      # these leaves (--redo: again)

Only one copy of the 1910 Volume I has been scanned (Cornell's, cu31924097557171): the 1931 second edition is a revised
translation, reset, and cannot vote. So Volume I's page is read by three engines instead of six readings: the Internet
Archive's OCR (its hOCR), Apple Vision (read_scan.py) and Tesseract, here. Writes
proofreading/readings/vision-tess/LLLL.tsv in the form read_witnesses.py writes: each line Tesseract reads on leaf
LLLL, with its box (x0 y0 x1 y1, fractions of the page). reconcile.py treats it as a copy of Volume I with no OCR of
its own ("tess" in VOLUME_OF).

Needs `brew install tesseract` and Volume I's page images (original/…Vol. I (1910) - page images.zip).
"""
import csv
import io
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIP = ROOT / "original" / "The Phenomenology of Mind, Vol. I (1910) - page images.zip"
OUT = ROOT / "proofreading" / "readings" / "vision-tess"


def read_leaf(z, name, leaf, tmp):
    img = Path(tmp) / f"{leaf}.jp2"
    img.write_bytes(z)
    png = Path(tmp) / f"{leaf}.png"
    if subprocess.run(["sips", "-s", "format", "png", str(img), "--out", str(png)], capture_output=True).returncode:
        subprocess.run(["opj_decompress", "-i", str(img), "-o", str(png)], capture_output=True, check=True)
    tsv = subprocess.run(["tesseract", str(png), "-", "-l", "eng", "--psm", "3", "tsv"],
                         capture_output=True, text=True, check=True).stdout
    img.unlink()
    png.unlink()
    rows = list(csv.DictReader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE))
    page = next((r for r in rows if r["level"] == "1"), None)
    if page is None:
        return ""
    W, H = int(page["width"]), int(page["height"])
    lines = {}
    for r in rows:
        if r["level"] != "5" or not r["text"].strip():
            continue
        k = (int(r["block_num"]), int(r["par_num"]), int(r["line_num"]))
        x, y, w, h = (int(r[c]) for c in ("left", "top", "width", "height"))
        words, box = lines.setdefault(k, ([], [x, y, x + w, y + h]))
        words.append(r["text"])
        box[0], box[1], box[2], box[3] = min(box[0], x), min(box[1], y), max(box[2], x + w), max(box[3], y + h)
    out = []
    for words, b in sorted(lines.values(), key=lambda v: (v[1][1], v[1][0])):
        out.append(f"{b[0] / W:.4f} {b[1] / H:.4f} {b[2] / W:.4f} {b[3] / H:.4f}\t" + " ".join(words))
    return "\n".join(out) + "\n"


def main():
    args = [a for a in sys.argv[1:] if a != "--redo"]
    redo = "--redo" in sys.argv
    z = zipfile.ZipFile(ZIP)
    names = sorted(n for n in z.namelist() if n.endswith(".jp2"))      # leaf 0 first
    todo = []
    for a in args or [f"0-{len(names) - 1}"]:
        lo, _, hi = a.partition("-")
        todo += range(int(lo), int(hi or lo) + 1)
    OUT.mkdir(parents=True, exist_ok=True)
    todo = [l for l in todo if redo or not (OUT / f"{l:04d}.tsv").exists()]
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as pool:
        def one(leaf):
            (OUT / f"{leaf:04d}.tsv").write_text(read_leaf(z.read(names[leaf]), names[leaf], leaf, tmp), encoding="utf-8")
        for n, _ in enumerate(pool.map(one, todo), 1):
            if n % 50 == 0 or n == len(todo):
                print(f"tess: {n}/{len(todo)} leaves", flush=True)


if __name__ == "__main__":
    main()
