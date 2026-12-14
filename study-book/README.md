# Research Methods Study Book

Printable summary of **Research Methods in Management** (Tongji SEM, Dr. Shouming Chen).

## Deliverable

- `Research-Methods-Study-Book.pdf` — 35 A4 pages
  - Cover with course map and contents (with page numbers)
  - Chapter **Reading results of the models** (2 pages: coefficients, SE, p-values, stars, synthetic practice table)
  - Chapters for lecture weeks 1–13: one full page each, two or three for the densest weeks (3 surveys/measurement/mediation/moderation: 3 pages; 4 SEM, 6 panel data, 8 DiD: 2 pages)
  - Dense full-A4 **Cheat Sheet** (p. 23)
  - **Practice exam questions with model answers** (pp. 24–35): 3–4 essay questions per chapter in the style of past finals, answered with new examples rather than repeating the chapters; includes the three visible 2025–26 past-exam questions with exact wording and model answers (Baron & Kenny/Sobel/bootstrap; EFA vs CFA; write Results for the ESG geopolitics paper using the published estimates); Question 4 was not in the photo

## Files

- `content.py` — all text (chapters, synthetic table, cheat sheet); each `("newpage", None)` block starts a new page within a chapter
- `qa_content.py` — practice exam questions and model answers
- `build_study_book.py` — layout; fills every chapter page to full height and prints a fill report

## Rebuild

```bash
pip install reportlab pymupdf
python3 build_study_book.py
```

Uses the Liberation Serif/Sans fonts (`/usr/share/fonts/truetype/liberation`) so symbols such as β, ≈ and → render.

Source lectures: weekly PPT PDFs on branch `Final-Research-Paper` (`PPTs 1.pdf` … `PPT 13.pdf`) plus `Syllabus.pdf`.
