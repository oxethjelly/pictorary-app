#!/usr/bin/env python3
"""Pictorary expansion driver: copy a Gemini PDF into the app dir and extract its text.

Usage (run with the PyMuPDF venv -- /tmp is a small tmpfs, never put venvs there):
    ~/.venvs/pdfvenv/bin/python extract_driver_pdf.py <src_pdf> <dest_stem>
Example:
    ~/.venvs/pdfvenv/bin/python extract_driver_pdf.py \
      /home/hatch/workspace/.hatch-browser/outputs/.../browser-page-....pdf \
      gemini-grade-pre2plus-prefix-run1
Produces in ~/workspace/pictogram-vocab-app/:
    <dest_stem>.pdf  and  <dest_stem>-pymupdf.txt
Exits non-zero on any failure (missing source, empty extraction).
"""
import shutil
import sys
from pathlib import Path

APP_DIR = Path("/home/hatch/workspace/pictogram-vocab-app")


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: extract_driver_pdf.py <src_pdf> <dest_stem>", file=sys.stderr)
        return 2
    src = Path(sys.argv[1])
    stem = sys.argv[2]
    if not src.is_file():
        print(f"error: source PDF not found: {src}", file=sys.stderr)
        return 1
    dest_pdf = APP_DIR / f"{stem}.pdf"
    dest_txt = APP_DIR / f"{stem}-pymupdf.txt"
    shutil.copyfile(src, dest_pdf)
    import fitz  # PyMuPDF (from ~/.venvs/pdfvenv)

    doc = fitz.open(dest_pdf)
    text = "\n".join(page.get_text() for page in doc)
    pages = len(doc)
    doc.close()
    if len(text.strip()) < 500:
        print(f"error: extraction too short ({len(text)} chars, {pages} pages)", file=sys.stderr)
        return 1
    dest_txt.write_text(text, encoding="utf-8")
    words = text.count('"word"')
    print(f"ok: {dest_pdf} ({pages} pages, {len(text)} chars, {words} \"word\" occurrences)")
    print(f"ok: {dest_txt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
