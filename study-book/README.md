# Research Methods Study Book

Printable summary of **Research Methods in Management** (Tongji SEM, Dr. Shouming Chen).

## Deliverable

- `Research-Methods-Study-Book.pdf` — 71 A4 pages
  - Cover with course map and contents (with page numbers; the PDF also has bookmarks for every chapter)
  - Learning chapters (pp. 2–57, about 37,500 words): every concept is defined, explained step by step, read from real output and illustrated, so exam answers can be written by shortening the text
    - Chapter **Reading results of the models** (coefficients, SE, t, p-values, stars, CIs, R², fixed effects, interactions, writing a Results section with a fill-in template for any Results section; synthetic practice table)
    - Chapters for lecture weeks 1–13; Chapter 3 (surveys, measurement, mediation, moderation) is the longest (about 7 pages)
    - Chapters flow continuously; a new chapter starts on a fresh page only when less than a third of the page is left
  - Dense full-A4 **Cheat Sheet** (p. 58)
  - **Practice exam questions with model answers** (pp. 59–71): 3–5 essay questions per chapter in the style of past finals, answered with new examples rather than repeating the chapters; includes the three visible 2025–26 past-exam questions with exact wording and model answers (Baron & Kenny/Sobel/bootstrap; EFA vs CFA; write Results for the ESG geopolitics paper using the published estimates); Question 4 was not in the photo

## Files

- `chapters/` — chapter text, one module per group of chapters (each defines `CHAPTERS_OUT`)
- `content.py` — course map, chapter order and the cheat sheet
- `qa_content.py` — practice exam questions and model answers
- `build_study_book.py` — layout (chapters, cheat sheet sized to fill one page, Q&A)

## Rebuild

```bash
pip install reportlab pymupdf
python3 build_study_book.py
```

Uses the Liberation Serif/Sans fonts (`/usr/share/fonts/truetype/liberation`) so symbols such as β, ≈ and → render.

Source lectures: weekly PPT PDFs on branch `Final-Research-Paper` (`PPTs 1.pdf` … `PPT 13.pdf`) plus `Syllabus.pdf`.
