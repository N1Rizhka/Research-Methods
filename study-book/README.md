# Research Methods Study Book

Printable summary of **Research Methods in Management** (Tongji SEM, Dr. Shouming Chen).

## Deliverable

- `Research-Methods-Study-Book.pdf` — 17 A4 pages
  - Chapters for lecture weeks 1–13
  - Extra chapter **Reading results of the models** (coefficients, SE, p-values, stars, synthetic practice table)
  - Final page: dense full-A4 **Cheat Sheet**

## Rebuild

```bash
pip install reportlab pymupdf
python3 build_study_book.py
```

Source lectures: weekly PPT PDFs on branch `Final-Research-Paper` (`PPTs 1.pdf` … `PPT 13.pdf`) plus `Syllabus.pdf`.
