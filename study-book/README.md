# Research Methods Study Book

Printable summary of **Research Methods in Management** (Tongji SEM, Dr. Shouming Chen).

## Deliverable

- `Research-Methods-Study-Book.pdf` — 17 A4 pages
  - Cover with course map and contents
  - Chapter **Reading results of the models** (2 pages: coefficients, SE, p-values, stars, synthetic practice table)
  - Chapters for lecture weeks 1–13, exactly one full page each
  - Final page: dense full-A4 **Cheat Sheet**

## Files

- `content.py` — all text (chapters, synthetic table, cheat sheet)
- `build_study_book.py` — layout; fits every chapter to one full page and prints a fill report

## Rebuild

```bash
pip install reportlab pymupdf
python3 build_study_book.py
```

Uses the Liberation Serif/Sans fonts (`/usr/share/fonts/truetype/liberation`) so symbols such as β, ≈ and → render.

Source lectures: weekly PPT PDFs on branch `Final-Research-Paper` (`PPTs 1.pdf` … `PPT 13.pdf`) plus `Syllabus.pdf`.
