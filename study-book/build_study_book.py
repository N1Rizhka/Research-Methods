#!/usr/bin/env python3
"""Build the Research Methods study book: chapters, cheat sheet, practice exam Q&A."""

import io
import math
import re
from pathlib import Path

import pymupdf
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Flowable,
    Frame,
    Image,
    KeepInFrame,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.flowables import _listWrapOn

from content import CHAPTERS, CHEAT, COURSE_MAP, RESULTS_PAGES
from qa_content import QA, QA_INTRO, QA_LIST_SHORT

OUT = Path(__file__).resolve().parent / "Research-Methods-Study-Book.pdf"
FIG_DIR = Path(__file__).resolve().parent / "figures"
PAGE_W, PAGE_H = A4
MARGIN = 15 * mm
FRAME_BOTTOM = 14 * mm
FRAME_H = PAGE_H - 27 * mm
FRAME_PAD = 6
AVAIL_W = PAGE_W - 2 * MARGIN - 2 * FRAME_PAD
AVAIL_H = FRAME_H - 2 * FRAME_PAD

NAVY = colors.HexColor("#0f2744")
BLUE = colors.HexColor("#1e3a5f")
INK = colors.HexColor("#1f2937")
GREY = colors.HexColor("#64748b")
RULE = colors.HexColor("#94a3b8")
PALE = colors.HexColor("#eef3f8")

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")


def register_fonts():
    for name, file in [
        ("Serif", "LiberationSerif-Regular.ttf"),
        ("Serif-Bold", "LiberationSerif-Bold.ttf"),
        ("Serif-Italic", "LiberationSerif-Italic.ttf"),
        ("Serif-BoldItalic", "LiberationSerif-BoldItalic.ttf"),
        ("Sans", "LiberationSans-Regular.ttf"),
        ("Sans-Bold", "LiberationSans-Bold.ttf"),
        ("Sans-Italic", "LiberationSans-Italic.ttf"),
        ("Sans-BoldItalic", "LiberationSans-BoldItalic.ttf"),
    ]:
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
    pdfmetrics.registerFontFamily(
        "Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic", boldItalic="Serif-BoldItalic"
    )
    pdfmetrics.registerFontFamily(
        "Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic", boldItalic="Sans-BoldItalic"
    )


def styles():
    s = {}
    s["cover_title"] = ParagraphStyle(
        "cover_title", fontName="Serif-Bold", fontSize=24, leading=29,
        alignment=TA_CENTER, textColor=NAVY, spaceAfter=4,
    )
    s["cover_sub"] = ParagraphStyle(
        "cover_sub", fontName="Serif", fontSize=12, leading=16,
        alignment=TA_CENTER, textColor=BLUE, spaceAfter=4,
    )
    s["h1"] = ParagraphStyle(
        "h1", fontName="Serif-Bold", fontSize=15, leading=18.5, textColor=NAVY, spaceAfter=2, keepWithNext=1,
    )
    s["topics"] = ParagraphStyle(
        "topics", fontName="Serif-Italic", fontSize=9.6, leading=12.4, textColor=GREY, spaceAfter=7, keepWithNext=1,
    )
    s["h2"] = ParagraphStyle(
        "h2", fontName="Serif-Bold", fontSize=11.4, leading=14.2, textColor=BLUE,
        spaceBefore=6, spaceAfter=2.5, keepWithNext=1,
    )
    s["body"] = ParagraphStyle(
        "body", fontName="Serif", fontSize=10.6, leading=14.2, alignment=TA_JUSTIFY,
        textColor=INK, spaceAfter=5,
    )
    s["remember"] = ParagraphStyle(
        "remember", fontName="Serif", fontSize=10, leading=13.4, textColor=NAVY,
        backColor=PALE, borderColor=colors.HexColor("#c7d4e3"), borderWidth=0.6,
        borderPadding=(5, 6, 5, 6), spaceBefore=7, spaceAfter=2, leftIndent=6, rightIndent=6,
    )
    s["caption"] = ParagraphStyle(
        "caption", fontName="Serif-Bold", fontSize=10, leading=13, textColor=NAVY,
        spaceBefore=2, spaceAfter=4, keepWithNext=1,
    )
    s["note"] = ParagraphStyle(
        "note", fontName="Serif-Italic", fontSize=9.2, leading=12, textColor=GREY, spaceAfter=4,
    )
    s["figcap"] = ParagraphStyle(
        "figcap", fontName="Serif-Italic", fontSize=9.2, leading=12, textColor=GREY, spaceBefore=2, spaceAfter=8,
        leftIndent=8, rightIndent=8,
    )
    s["cell"] = ParagraphStyle("cell", fontName="Serif", fontSize=9.4, leading=11.8, textColor=INK)
    s["cell_c"] = ParagraphStyle("cell_c", parent=s["cell"], alignment=TA_CENTER)
    s["cell_b"] = ParagraphStyle("cell_b", parent=s["cell"], fontName="Serif-Bold", textColor=NAVY)
    s["cell_bc"] = ParagraphStyle("cell_bc", parent=s["cell_b"], alignment=TA_CENTER)
    return s


def P(text, style):
    return Paragraph(text, style)


def grid_table(rows, col_widths, S, header=True, center_from=None):
    data = []
    for r, row in enumerate(rows):
        cells = []
        for c, txt in enumerate(row):
            centered = center_from is not None and c >= center_from
            if header and r == 0:
                st = S["cell_bc"] if centered else S["cell_b"]
            else:
                st = S["cell_c"] if centered else S["cell"]
            cells.append(P(txt, st))
        data.append(cells)
    t = Table(data, colWidths=col_widths, repeatRows=1 if header else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dfe8f2")))
    t.setStyle(TableStyle(cmds))
    t.spaceBefore = 3
    t.spaceAfter = 6
    return t


def terms_table(terms, S):
    rows = [["Key term", "What it means in plain words"]] + [[f"<b>{a}</b>", b] for a, b in terms]
    return grid_table(rows, [36 * mm, AVAIL_W - 36 * mm], S)


def figure_block(name, width_mm, caption, S):
    path = FIG_DIR / f"{name}.png"
    w, h = PILImage.open(path).size
    width = min(width_mm * mm, AVAIL_W)
    img = Image(str(path), width=width, height=width * h / w)
    img.spaceBefore = 4
    return KeepTogether([img, P(caption, S["figcap"])])


def render_blocks(blocks, S):
    out = []
    for kind, value in blocks:
        if kind == "p":
            out.append(P(value, S["body"]))
        elif kind == "h2":
            out.append(P(value, S["h2"]))
        elif kind == "terms":
            out.append(terms_table(value, S))
        elif kind == "table":
            rows, widths_mm, center_from = value
            out.append(grid_table(rows, [w * mm for w in widths_mm], S, center_from=center_from))
        elif kind == "caption":
            out.append(P(value, S["caption"]))
        elif kind == "note":
            out.append(P(value, S["note"]))
        elif kind == "figure":
            out.append(figure_block(*value, S))
        elif kind == "remember":
            out.append(P(f"<b>Remember.</b> {value}", S["remember"]))
        else:
            raise ValueError(kind)
    return out


_MEASURE_CANVAS = Canvas(io.BytesIO(), pagesize=A4)


def content_height(flowables):
    _, h = _listWrapOn(flowables, AVAIL_W, _MEASURE_CANVAS)
    return h


FILL_REPORT = []


def fit_page(name, flowables):
    """Spread spare space across paragraph gaps so the page is full, then lock it to one frame."""
    natural = content_height(flowables)
    target = AVAIL_H - 3
    gaps = [
        i for i, f in enumerate(flowables[:-1])
        if not (isinstance(f, Paragraph) and f.style.name in ("h1", "h2", "caption"))
    ]
    stretched = list(flowables)
    if natural < target and gaps:
        extra = (target - natural) / len(gaps)
        for _ in range(3):
            stretched = []
            for i, f in enumerate(flowables):
                stretched.append(f)
                if i in gaps:
                    stretched.append(Spacer(1, extra))
            diff = target - content_height(stretched)
            if abs(diff) < 0.5:
                break
            extra += diff / len(gaps)
        per_gap = extra
    else:
        per_gap = 0.0
    FILL_REPORT.append((name, natural / target, per_gap))
    return [KeepInFrame(AVAIL_W, AVAIL_H, stretched, mode="shrink"), PageBreak()]


CHAPTER_PAGES = {}


class ChapterMark(Flowable):
    """Zero-size marker that records the page a chapter starts on and adds a PDF bookmark."""

    def __init__(self, key, title, level=0):
        super().__init__()
        self.key, self.title, self.level = key, title, level
        self.width = self.height = 0

    def draw(self):
        page = self.canv.getPageNumber()
        CHAPTER_PAGES[self.key] = page
        self.canv.bookmarkPage(self.key)
        self.canv.addOutlineEntry(self.title, self.key, level=self.level)


class SectionHeading(Paragraph):
    """An h2 heading that records its page and adds a second-level PDF bookmark when drawn."""

    def __init__(self, text, style, key):
        super().__init__(text, style)
        self.key, self.title = key, text

    def draw(self):
        CHAPTER_PAGES[self.key] = self.canv.getPageNumber()
        self.canv.bookmarkPage(self.key)
        self.canv.addOutlineEntry(re.sub("<[^>]+>", "", self.title), self.key, level=1)
        super().draw()


def chapter_flow(S, key, title, topics, blocks):
    """A chapter flows over as many pages as it needs; it starts on a fresh page only when little room is left."""
    out = [
        CondPageBreak(AVAIL_H * 0.3),
        Spacer(1, 4 * mm),
        ChapterMark(key, title),
        P(title, S["h1"]),
        P(topics, S["topics"]),
    ]
    section = 0
    for block, flow in zip(blocks, render_blocks(blocks, S)):
        if block[0] == "h2":
            section += 1
            flow = SectionHeading(block[1], flow.style, f"{key}:{section}")
        out.append(flow)
    return out


STOP = set("""the and for with that this from are not but its into than then when what which who how why all any
can has have was were will one two use used each more most only also both very per via vs""".split())


def _tokens(text):
    text = re.sub(r"<[^>]+>|&\w+;", " ", text).lower()
    return [w for w in re.findall(r"[a-zα-ωχ²0-9]+(?:[-–][a-z0-9]+)?", text) if len(w) > 2 and w not in STOP]


CHEAT_REF_OVERRIDES = {
    (0, 2): "Step 3 · Uncertainty: standard error, t-value and p-value",
    (0, 7): "Interaction terms and simple slopes",
    (0, 9): "How to write a Results section step by step",
    (1, 2): "Constructs and variables",
    (6, 2): "The fixed-effects model",
    (7, 1): "Source 1: omitted variables",
    (8, 0): "The 2 × 2 logic: table, graph and regression",
    (10, 3): "Normal returns: four models",
    (11, 3): "Three-stage coding",
    (12, 1): "What a case study is and when to use it",
}


def cheat_refs():
    """For every cheat-sheet bullet, the chapter section (key "chX:n") whose text best matches its words."""
    chapters = [("chR", RESULTS_PAGES[0])] + [(f"ch{i}", c) for i, c in enumerate(CHAPTERS, 1)]
    refs = {}
    for ci, (title, lines) in enumerate(CHEAT):
        if ci >= len(chapters):
            continue
        key, ch = chapters[ci]
        sections, current = [[]], 0
        for kind, value in ch["blocks"]:
            if kind == "h2":
                sections.append([value, value])
                current += 1
                continue
            texts = [value] if isinstance(value, str) else []
            if kind == "table":
                texts = [c for row in value[0] for c in row]
            elif kind == "terms":
                texts = [a + " " + b for a, b in value]
            elif kind == "figure":
                texts = [value[2]]
            sections[current] += texts
        bags = [set(_tokens(" ".join(t))) for t in sections]
        heads = [set(_tokens(t[0])) if t else set() for t in sections]
        df = {}
        for bag in bags:
            for w in bag:
                df[w] = df.get(w, 0) + 1
        for li, line in enumerate(lines):
            m = re.match(r"<b>(.*?)</b>(.*)", line)
            label, rest = (m.group(1), m.group(2)) if m else ("", line)
            weights = {}
            for w in _tokens(rest):
                weights[w] = weights.get(w, 0) + 1
            for w in _tokens(label):
                weights[w] = weights.get(w, 0) + 3
            best, best_score = 0, -1
            forced = CHEAT_REF_OVERRIDES.get((ci, li))
            for n, bag in enumerate(bags):
                if forced:
                    if n and sections[n][0] == forced:
                        best, best_score = n, 1
                    continue
                score = sum(v * math.log((len(bags) + 1) / df[w]) for w, v in weights.items() if w in bag)
                score += sum(v for w, v in weights.items() if w in heads[n])
                if score > best_score:
                    best, best_score = n, score
            refs[(ci, li)] = f"{key}:{best}" if best else key
    return refs


def cover_page(S):
    flow = [
        P("Research Methods in Management", S["cover_title"]),
        P("A Simple Study Book That Covers Every Course Week", S["cover_sub"]),
        P(
            "Tongji University, School of Economics and Management · Dr. Shouming Chen<br/>"
            "Built from the weekly lecture slides (Sessions 1–13) and the course syllabus",
            S["cover_sub"],
        ),
        P("How this book works", S["h2"]),
        P(
            "Each chapter covers one lecture week and is written as learning material: every idea is defined, "
            "explained step by step and shown with an example, so you can learn the topic from the text alone "
            "and shorten it into an exam answer. Chapter 3 (mediation and moderation) is the longest, because "
            "it is the most important topic. Each chapter ends with key terms and a <b>Remember</b> box.",
            S["body"],
        ),
        P(
            "Chapter R comes first because reading a table of model results is needed in almost every week. "
            "After the chapters come a one-page cheat sheet (also an index with page numbers), a one-page list "
            "of all practice questions, and the questions with model answers.",
            S["body"],
        ),
        P("Course map: sessions, chapters and assigned papers", S["h2"]),
        grid_table(COURSE_MAP, [19.5 * mm, 9 * mm, 66.5 * mm, AVAIL_W - 95 * mm], S),
        P(
            "Sessions 14–15 are research proposal presentations by groups of seven (10 minutes each plus "
            "10 minutes of questions). Session 16 is the final exam. Grade weights: attendance 10%, group "
            "work 20%, individual assignment 30%, final exam 40%.",
            S["note"],
        ),
        P("Contents", S["h2"]),
        contents_table(S),
    ]
    return fit_page("Cover", flow)


CONTENTS_NAMES = [
    "Chapter R · Reading results of the models",
    "Chapter 1 · Introduction to empirical research",
    "Chapter 2 · Theory development and research design",
    "Chapter 3 · Surveys, measurement, mediation, moderation",
    "Chapter 4 · Structural equation modeling, EFA and CFA",
    "Chapter 5 · Experiments and validity threats",
    "Chapter 6 · Longitudinal research and panel data",
    "Chapter 7 · Endogeneity and instrumental variables",
    "Chapter 8 · Difference-in-differences (DiD)",
    "Chapter 9 · Regression discontinuity design (RDD)",
    "Chapter 10 · Event studies",
    "Chapter 11 · Qualitative methods and grounded theory",
    "Chapter 12 · Case study research",
    "Chapter 13 · LLM-based research methods",
]


def contents_table(S):
    keys = ["chR"] + [f"ch{i}" for i in range(1, len(CHAPTERS) + 1)] + ["cheat"]
    names = CONTENTS_NAMES + ["Cheat sheet (all chapters)"]
    entries = [(n, f"p. {CHAPTER_PAGES.get(k, '?')}") for n, k in zip(names, keys)]
    qa = CHAPTER_PAGES.get("qa", "?")
    entries.append(("List of practice questions (no answers)", f"p. {CHAPTER_PAGES.get('qalist', '?')}"))
    entries.append(("Practice exam questions with model answers", f"pp. {qa}–{QA_LAST_PAGE}"))
    half = (len(entries) + 1) // 2
    left, right = entries[:half], entries[half:] + [("", "")] * (2 * half - len(entries))
    rows = [[a, b, c, d] for (a, b), (c, d) in zip(left, right)]
    w = AVAIL_W / 2
    return grid_table(rows, [w - 17 * mm, 17 * mm, w - 17 * mm, 17 * mm], S, header=False)


QA_LAST_PAGE = "end"


class QuestionHeading(Paragraph):
    """A practice question that records the page it is printed on, for the question list."""

    def __init__(self, text, style, key):
        super().__init__(text, style)
        self.key = key

    def draw(self):
        CHAPTER_PAGES[self.key] = self.canv.getPageNumber()
        super().draw()


def qa_list_flowables(size):
    lead = size * 1.2
    head = ParagraphStyle(
        "ql_h", fontName="Sans-Bold", fontSize=size + 0.8, leading=lead + 1.0, textColor=colors.white,
        backColor=colors.HexColor("#0b3d5c"), borderPadding=(1.2, 2, 1.4, 2),
        spaceBefore=lead * 0.7, spaceAfter=lead * 0.4,
    )
    num = ParagraphStyle("ql_n", fontName="Sans-Bold", fontSize=size, leading=lead, textColor=NAVY)
    text = ParagraphStyle("ql_t", parent=num, fontName="Sans", textColor=INK)
    page = ParagraphStyle("ql_p", parent=num, fontName="Sans", textColor=colors.HexColor("#3b6ea5"),
                          alignment=TA_RIGHT)
    _, col_w, _ = cheat_frames()
    num_w, page_w = size * 3.6, size * 1.9
    out = [ChapterMark("qalist", "List of practice questions")]
    for c, (title, items) in enumerate(QA):
        label = "R" if c == 0 else str(c)
        out.append(P(title, head))
        for q, (qtext, _, past) in enumerate(items, 1):
            tag = " <font color='#b03a2e'>[past exam]</font>" if past else ""
            qtext = QA_LIST_SHORT.get(f"{c}.{q}", qtext)
            t = Table([[P(f"{label}.{q}", num), P(qtext + tag, text),
                        P(str(CHAPTER_PAGES.get(f"q:{label}.{q}", "?")), page)]],
                      colWidths=[num_w, col_w - num_w - page_w, page_w])
            t.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))
            t.spaceAfter = lead * 0.25
            out.append(t)
    return out


def qa_flowables(S):
    question = ParagraphStyle(
        "qa_q", parent=S["body"], fontName="Serif-Bold", textColor=NAVY, alignment=TA_LEFT,
        spaceBefore=6, spaceAfter=3, keepWithNext=1,
    )
    section = ParagraphStyle(
        "qa_section", parent=S["h2"], fontSize=12.4, leading=15.5, textColor=colors.white,
        backColor=BLUE, borderPadding=(2.5, 4, 3, 4), spaceBefore=12, spaceAfter=6, keepWithNext=1,
    )
    out = [
        ChapterMark("qa", "Practice exam questions with model answers"),
        P("Practice exam questions with model answers", S["h1"]),
        P("Essay questions in the style of past final exams, six to nine per chapter", S["topics"]),
        P(QA_INTRO, S["body"]),
    ]
    for c, (title, items) in enumerate(QA):
        label = "R" if c == 0 else str(c)
        out.append(P(title, section))
        for q, (text, blocks, past) in enumerate(items, 1):
            tag = " <font color='#b03a2e'>[past exam]</font>" if past else ""
            out.append(QuestionHeading(f"Q{label}.{q}. {text}{tag}", question, f"q:{label}.{q}"))
            group = []
            for block, flow in zip(blocks, render_blocks(blocks, S)):
                if block[0] in ("caption", "table", "note"):
                    group.append(flow)
                    continue
                if group:
                    out.append(KeepTogether(group))
                    group = []
                out.append(flow)
            if group:
                out.append(KeepTogether(group))
    return out


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.translate(getattr(doc, "shift", 0), 0)
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(MARGIN, PAGE_H - 9.5 * mm, PAGE_W - MARGIN, PAGE_H - 9.5 * mm)
    canvas.setFont("Serif", 7.8)
    canvas.setFillColor(GREY)
    canvas.drawString(MARGIN, PAGE_H - 8 * mm, "Research Methods in Management · Study Book")
    canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 8 * mm, "Tongji SEM")
    canvas.line(MARGIN, 11 * mm, PAGE_W - MARGIN, 11 * mm)
    canvas.drawCentredString(PAGE_W / 2, 7 * mm, str(doc.page))
    canvas.restoreState()


CHEAT_MARGIN = 10 * mm
CHEAT_TOP = 11.5 * mm
CHEAT_BOTTOM = 8 * mm
CHEAT_GAP = 3 * mm
CHEAT_COLS = 3


def cheat_banner(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#0b3d5c"))
    canvas.rect(0, PAGE_H - 10 * mm, PAGE_W, 10 * mm, fill=1, stroke=0)
    canvas.translate(getattr(doc, "shift", 0), 0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Sans-Bold", 9)
    canvas.drawCentredString(
        PAGE_W / 2, PAGE_H - 6.4 * mm,
        "CHEAT SHEET · Research Methods in Management · every chapter on one A4 page",
    )
    canvas.setFillColor(GREY)
    canvas.setFont("Sans", 6.5)
    canvas.drawCentredString(
        PAGE_W / 2, 4.2 * mm, f"Page {doc.page} · bold = topic · number on the right = page where it is explained · synthetic numbers are for practice only"
    )
    canvas.restoreState()


def qlist_banner(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#0b3d5c"))
    canvas.rect(0, PAGE_H - 10 * mm, PAGE_W, 10 * mm, fill=1, stroke=0)
    canvas.translate(getattr(doc, "shift", 0), 0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Sans-Bold", 9)
    canvas.drawCentredString(
        PAGE_W / 2, PAGE_H - 6.4 * mm,
        "LIST OF PRACTICE QUESTIONS · all questions in this book, without answers",
    )
    canvas.setFillColor(GREY)
    canvas.setFont("Sans", 6.5)
    canvas.drawCentredString(
        PAGE_W / 2, 4.2 * mm,
        f"Page {doc.page} · number on the right = page of the model answer · a question that is not listed "
        "has no ready-made answer: build it from the chapter",
    )
    canvas.restoreState()


def cheat_frames():
    usable_w = PAGE_W - 2 * CHEAT_MARGIN
    col_w = (usable_w - (CHEAT_COLS - 1) * CHEAT_GAP) / CHEAT_COLS
    height = PAGE_H - CHEAT_TOP - CHEAT_BOTTOM
    frames = []
    for c in range(CHEAT_COLS):
        x = CHEAT_MARGIN + c * (col_w + CHEAT_GAP)
        frames.append(
            Frame(x, CHEAT_BOTTOM, col_w, height, id=f"c{c}", leftPadding=2, rightPadding=2,
                  topPadding=2, bottomPadding=2)
        )
    return frames, col_w - 4, height - 4


def cheat_flowables(size):
    lead = size * 1.2
    head = ParagraphStyle(
        "cheat_h", fontName="Sans-Bold", fontSize=size + 1.0, leading=lead + 1.2,
        textColor=colors.white, backColor=colors.HexColor("#0b3d5c"),
        borderPadding=(1.2, 2, 1.4, 2), spaceBefore=lead * 0.75, spaceAfter=lead * 0.45,
    )
    body = ParagraphStyle(
        "cheat_b", fontName="Sans", fontSize=size, leading=lead, textColor=INK,
        leftIndent=size * 0.9, firstLineIndent=-size * 0.9, spaceAfter=lead * 0.12,
    )
    page_style = ParagraphStyle("cheat_pg", parent=body, leftIndent=0, firstLineIndent=0, alignment=TA_RIGHT,
                                textColor=colors.HexColor("#3b6ea5"))
    head_pg = ParagraphStyle("cheat_hpg", parent=head, alignment=TA_RIGHT, backColor=None, borderPadding=0,
                             spaceBefore=0, spaceAfter=0)
    head_tx = ParagraphStyle("cheat_htx", parent=head_pg, alignment=TA_LEFT)
    _, col_w, _ = cheat_frames()
    num_w = size * 1.7
    keys = ["chR"] + [f"ch{i}" for i in range(1, len(CHAPTERS) + 1)]

    def row(left, right, style_l, style_r, band=False):
        w = num_w * 2.6 if band else num_w
        t = Table([[P(left, style_l), P(right, style_r)]], colWidths=[col_w - w, w])
        cmds = [("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]
        if band:
            cmds += [("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0b3d5c")),
                     ("LEFTPADDING", (0, 0), (0, 0), 2), ("RIGHTPADDING", (1, 0), (1, 0), 2),
                     ("TOPPADDING", (0, 0), (-1, -1), 1.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6)]
            t.spaceBefore, t.spaceAfter = lead * 0.75, lead * 0.45
        else:
            t.spaceAfter = lead * 0.12
        t.setStyle(TableStyle(cmds))
        return t

    out = []
    for ci, (title, lines) in enumerate(CHEAT):
        if ci < len(keys):
            out.append(row(title, f"p.&nbsp;{CHAPTER_PAGES.get(keys[ci], '?')}", head_tx, head_pg, band=True))
        else:
            out.append(P(title, head))
        for li, line in enumerate(lines):
            ref = CHEAT_REFS.get((ci, li))
            if ref:
                out.append(row(f"• {line}", str(CHAPTER_PAGES.get(ref, "?")), body, page_style))
            else:
                out.append(P(f"• {line}", body))
    return out


CHEAT_REFS = {}


def cheat_fits(size, make=None):
    frames, col_w, col_h = cheat_frames()
    remaining = (make or cheat_flowables)(size)
    for _ in range(CHEAT_COLS):
        used = 0.0
        while remaining:
            f = remaining[0]
            _, h = f.wrap(col_w, col_h)
            h += f.getSpaceBefore() if used else 0
            h += f.getSpaceAfter()
            if used + h > col_h:
                break
            used += h
            remaining.pop(0)
    return not remaining


def best_cheat_size(make=None):
    lo, hi = 4.0, 9.0
    for _ in range(25):
        mid = (lo + hi) / 2
        if cheat_fits(mid, make):
            lo = mid
        else:
            hi = mid
    return lo * 0.985


MAIN_BIND_SHIFT = 5 * mm
CHEAT_BIND_SHIFT = 3 * mm


class BookDoc(BaseDocTemplate):
    """Mirrored margins for double-sided, left-stapled printing: odd pages shift right, even pages shift left."""

    def handle_pageBegin(self):
        sign = 1 if (self.page + 1) % 2 else -1
        self.shift = sign * getattr(self.pageTemplate, "bind_shift", 0)
        for f in self.pageTemplate.frames:
            if not hasattr(f, "base_x1"):
                f.base_x1 = f.x1
            f.x1 = f.base_x1 + self.shift
        super().handle_pageBegin()


def build():
    register_fonts()
    S = styles()
    doc = BookDoc(
        str(OUT), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=13 * mm, bottomMargin=FRAME_BOTTOM,
        title="Research Methods in Management · Study Book",
        author="Tongji SEM course summary",
    )
    main_frame = Frame(MARGIN, FRAME_BOTTOM, PAGE_W - 2 * MARGIN, FRAME_H, id="main")
    frames, _, _ = cheat_frames()
    templates = [
        PageTemplate(id="main", frames=[main_frame], onPage=header_footer),
        PageTemplate(id="cheat", frames=frames, onPage=cheat_banner),
        PageTemplate(id="qlist", frames=cheat_frames()[0], onPage=qlist_banner),
    ]
    for t in templates:
        t.bind_shift = MAIN_BIND_SHIFT if t.id == "main" else CHEAT_BIND_SHIFT
    doc.addPageTemplates(templates)

    global QA_LAST_PAGE
    CHEAT_REFS.update(cheat_refs())
    for _ in range(2):
        size = best_cheat_size()
        FILL_REPORT.clear()
        story = cover_page(S)
        for page in RESULTS_PAGES:
            story += chapter_flow(S, "chR", page["title"], page["topics"], page["blocks"])
        for i, ch in enumerate(CHAPTERS, 1):
            story += chapter_flow(S, f"ch{i}", ch["title"], ch["topics"], ch["blocks"])
        story += [NextPageTemplate("cheat"), PageBreak(), ChapterMark("cheat", "Cheat sheet")]
        story += cheat_flowables(size)
        qsize = best_cheat_size(qa_list_flowables)
        story += [NextPageTemplate("qlist"), PageBreak()] + qa_list_flowables(qsize)
        story += [NextPageTemplate("main"), PageBreak()] + qa_flowables(S)
        doc.build(story)
        QA_LAST_PAGE = pymupdf.open(OUT).page_count

    print(f"{'page':40s} natural-fill  extra-gap(pt)")
    for name, ratio, gap in FILL_REPORT:
        flag = "  <-- overflow, shrunk" if ratio > 1 else ("  <-- thin, add text" if gap > 9 else "")
        print(f"{name[:40]:40s} {ratio:6.2f}       {gap:5.1f}{flag}")
    print(f"cheat sheet font size: {size:.2f} pt; question list font size: {qsize:.2f} pt")

    pdf = pymupdf.open(OUT)
    n = pdf.page_count
    print(f"Wrote {OUT} with {n} pages")


if __name__ == "__main__":
    build()
