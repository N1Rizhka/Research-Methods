#!/usr/bin/env python3
"""Build Research Methods Course Study Book (target 16–20 A4 pages)."""

from pathlib import Path

import pymupdf
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

OUT = Path(__file__).resolve().parent / "Research-Methods-Study-Book.pdf"
PAGE_W, PAGE_H = A4
MARGIN = 15 * mm


def styles():
    base = getSampleStyleSheet()
    s = {}
    s["cover_title"] = ParagraphStyle(
        "cover_title", parent=base["Title"], fontName="Times-Bold",
        fontSize=20, leading=24, alignment=TA_CENTER, spaceAfter=6,
        textColor=colors.HexColor("#1a2332"),
    )
    s["cover_sub"] = ParagraphStyle(
        "cover_sub", parent=base["Normal"], fontName="Times-Roman",
        fontSize=10.5, leading=14, alignment=TA_CENTER,
        textColor=colors.HexColor("#334155"), spaceAfter=3,
    )
    s["h1"] = ParagraphStyle(
        "h1", parent=base["Heading1"], fontName="Times-Bold",
        fontSize=12.5, leading=15, spaceBefore=2, spaceAfter=5,
        textColor=colors.HexColor("#0f2744"),
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=base["Heading2"], fontName="Times-Bold",
        fontSize=10.5, leading=13, spaceBefore=6, spaceAfter=3,
        textColor=colors.HexColor("#1e3a5f"),
    )
    s["body"] = ParagraphStyle(
        "body", parent=base["Normal"], fontName="Times-Roman",
        fontSize=10, leading=13.2, alignment=TA_JUSTIFY, spaceAfter=5.5,
        textColor=colors.HexColor("#1f2937"),
    )
    s["note"] = ParagraphStyle(
        "note", parent=base["Normal"], fontName="Times-Italic",
        fontSize=9, leading=11.5, textColor=colors.HexColor("#475569"),
        spaceAfter=5, alignment=TA_JUSTIFY,
    )
    s["remember"] = ParagraphStyle(
        "remember", parent=base["Normal"], fontName="Times-Roman",
        fontSize=9.2, leading=12, textColor=colors.HexColor("#0f2744"),
        spaceBefore=2, spaceAfter=4, leftIndent=4, borderPadding=3,
        backColor=colors.HexColor("#f1f5f9"),
    )
    s["toc"] = ParagraphStyle(
        "toc", parent=base["Normal"], fontName="Times-Roman",
        fontSize=9.5, leading=12.5, spaceAfter=1.8,
    )
    s["caption"] = ParagraphStyle(
        "caption", parent=base["Normal"], fontName="Times-Bold",
        fontSize=9, leading=11.5, spaceBefore=3, spaceAfter=3,
        textColor=colors.HexColor("#0f2744"),
    )
    s["table_cell"] = ParagraphStyle(
        "table_cell", parent=base["Normal"], fontName="Times-Roman",
        fontSize=8.2, leading=10.2, alignment=TA_CENTER,
    )
    s["table_left"] = ParagraphStyle(
        "table_left", parent=base["Normal"], fontName="Times-Roman",
        fontSize=8.2, leading=10.2, alignment=TA_LEFT,
    )
    s["cheat_h"] = ParagraphStyle(
        "cheat_h", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=6.3, leading=7.5, textColor=colors.HexColor("#0b3d5c"),
        spaceBefore=1.6, spaceAfter=0.5,
    )
    s["cheat_b"] = ParagraphStyle(
        "cheat_b", parent=base["Normal"], fontName="Helvetica",
        fontSize=5.35, leading=6.4, textColor=colors.HexColor("#111827"),
        spaceAfter=0.35,
    )
    return s


def P(text, style):
    return Paragraph(text.replace("\n", "<br/>"), style)


def rem(text, S):
    return P(f"<b>Remember:</b> {text}", S["remember"])


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#94a3b8"))
    canvas.setLineWidth(0.4)
    canvas.line(MARGIN, PAGE_H - 9.5 * mm, PAGE_W - MARGIN, PAGE_H - 9.5 * mm)
    canvas.setFont("Times-Roman", 7.5)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(MARGIN, PAGE_H - 8 * mm, "Research Methods in Management · Study Book")
    canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 8 * mm, "Tongji SEM")
    canvas.line(MARGIN, 11 * mm, PAGE_W - MARGIN, 11 * mm)
    canvas.drawCentredString(PAGE_W / 2, 7 * mm, str(doc.page))
    canvas.restoreState()


def cheat_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#0b3d5c"))
    canvas.rect(0, PAGE_H - 10 * mm, PAGE_W, 10 * mm, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawCentredString(
        PAGE_W / 2, PAGE_H - 6.2 * mm,
        "CHEAT SHEET · Research Methods in Management · every chapter · full A4 · small type",
    )
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.setFont("Helvetica", 6.5)
    canvas.drawCentredString(
        PAGE_W / 2, 4.5 * mm,
        f"Page {doc.page} · study aid · synthetic table numbers are practice only",
    )
    canvas.restoreState()


def synth_table(S):
    cell, left = S["table_cell"], S["table_left"]
    data = [
        [P("<b>Predictor</b>", left), P("<b>Model 1</b>", cell),
         P("<b>Model 2</b>", cell), P("<b>Model 3</b>", cell)],
        [P("Training hours", left), P("", cell),
         P("0.38*** (0.10)", cell), P("0.31** (0.10)", cell)],
        [P("Team autonomy", left), P("0.12 (0.08)", cell),
         P("0.09 (0.08)", cell), P("0.08 (0.08)", cell)],
        [P("Training × Autonomy", left), P("", cell), P("", cell),
         P("0.22** (0.07)", cell)],
        [P("Firm size (control)", left), P("0.06 (0.05)", cell),
         P("0.04 (0.05)", cell), P("0.04 (0.05)", cell)],
        [P("Constant", left), P("1.10*** (0.22)", cell),
         P("0.88*** (0.21)", cell), P("0.85*** (0.21)", cell)],
        [P("Firm FE / Year FE", left), P("Yes / Yes", cell),
         P("Yes / Yes", cell), P("Yes / Yes", cell)],
        [P("N / Within R²", left), P("640 / 0.09", cell),
         P("640 / 0.16", cell), P("640 / 0.19", cell)],
    ]
    t = Table(data, colWidths=[48 * mm, 38 * mm, 38 * mm, 38 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef5")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#94a3b8")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8),
        ("BACKGROUND", (0, -2), (-1, -1), colors.HexColor("#f8fafc")),
    ]))
    return t


def build_story(S):
    story = []

    # ========== COVER ==========
    story.append(Spacer(1, 12 * mm))
    story.append(P("Research Methods in Management", S["cover_title"]))
    story.append(P("A Simple Study Book Covering Every Course Week", S["cover_sub"]))
    story.append(Spacer(1, 3 * mm))
    story.append(P(
        "Tongji University · School of Economics and Management<br/>"
        "Instructor: Dr. Shouming Chen<br/>"
        "Built from weekly lecture slides (Sessions 1–13) and the course syllabus",
        S["cover_sub"],
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(P(
        "This book walks through the course week by week. Each chapter is written like a short "
        "story: what problem researchers face, which method answers that problem, and what you "
        "should keep in mind for exams and for your own proposal. The language stays plain and "
        "direct. There is one extra chapter on reading model results. The final page is a dense "
        "cheat sheet that packs the whole course onto one A4 sheet.",
        S["body"],
    ))
    story.append(P("<b>Contents</b>", S["h2"]))
    for line in [
        "Ch. R — Reading results of the models (coefficients, p-values, stars)",
        "Ch. 1 — Introduction to empirical research in management",
        "Ch. 2 — Theory development and research design",
        "Ch. 3 — Survey research, measurement, mediation and moderation",
        "Ch. 4 — Structural equation modeling (SEM), EFA and CFA",
        "Ch. 5 — Experiments (true, quasi, natural, naturalistic)",
        "Ch. 6 — Longitudinal research and panel data",
        "Ch. 7 — Endogeneity and instrumental variables (IV / 2SLS)",
        "Ch. 8 — Difference-in-differences (DiD)",
        "Ch. 9 — Regression discontinuity design (RDD)",
        "Ch. 10 — Event studies",
        "Ch. 11 — Qualitative methods and grounded theory",
        "Ch. 12 — Case study research",
        "Ch. 13 — Large language model (LLM) based methods",
        "Last page — Cheat sheet (all chapters, small font, full A4)",
    ]:
        story.append(P(line, S["toc"]))
    story.append(Spacer(1, 3 * mm))
    story.append(P(
        "Syllabus assessment: attendance 10%, group work 20%, individual assignment 30%, final exam 40%. "
        "Read the paper assigned to each session.",
        S["note"],
    ))
    story.append(PageBreak())

    # ========== CHAPTER R ==========
    story.append(P("Chapter R · Reading results of the models", S["h1"]))
    story.append(P(
        "You open a paper and meet a large table of numbers. The authors claim that training "
        "raises performance, or that a policy changes firm value. The table is their evidence. "
        "You do not need to memorize every cell. You need to read the story the numbers tell: "
        "direction, size, uncertainty, and whether that story matches the hypothesis.",
        S["body"],
    ))
    story.append(P("The pieces of a typical regression table", S["h2"]))
    story.append(P(
        "Begin with the <b>dependent variable</b> (DV). It usually sits in the title or a note. "
        "It is the outcome the model explains. Then look at the rows. Each row is a predictor: "
        "the main independent variable X, a moderator, an interaction, or a control. The number "
        "beside a predictor is the <b>coefficient</b> (β or b). Positive means: when X rises, Y "
        "tends to rise. Negative means the opposite. Size also matters, but only when scales are "
        "comparable: 0.40 is larger than 0.05 on the same scale.",
        S["body"],
    ))
    story.append(P(
        "Under the coefficient you often see a number in parentheses. That is usually the "
        "<b>standard error (SE)</b>. It shows how noisy the estimate is. A simple guide is "
        "<b>t ≈ coefficient / SE</b>. When |t| is large (often above about 1.96), the estimate "
        "is far from zero relative to its noise. Software turns that into a <b>p-value</b>: if "
        "the true effect were zero, how often would you see a result at least this extreme? "
        "A small p means stronger evidence against “no effect.”",
        S["body"],
    ))
    story.append(P(
        "Authors rarely print every p-value. They use <b>stars</b>. Always read the table note, "
        "because rules can differ. A common convention is: * p &lt; .05, ** p &lt; .01, "
        "*** p &lt; .001. Sometimes † means p &lt; .10 (weak / marginal). No star usually means "
        "“not statistically significant” at the paper’s cutoff. Also check <b>R²</b> or "
        "<b>within R²</b> (variance explained), <b>N</b> (sample size), and notes about "
        "<b>fixed effects</b> and <b>clustered standard errors</b>. Model columns usually build "
        "from controls-only toward the full test. Compare carefully across columns.",
        S["body"],
    ))
    story.append(P("Supported or not supported?", S["h2"]))
    story.append(P(
        "Match three things: the predicted <b>sign</b>, the stars under the paper’s rule, and "
        "the correct coefficient (main effect versus interaction). If H1 says “positive relation,” "
        "you need a positive and significant key coefficient. Wrong sign, or no stars, means "
        "not supported. Say that plainly. For moderation that “strengthens” a positive effect, "
        "the interaction is often positive too. For “weakens,” the interaction often has the "
        "opposite sign.",
        S["body"],
    ))
    story.append(P(
        "Special rows appear in other designs. Mediation needs paths a, b, c, and c′, plus Sobel "
        "or a bootstrap confidence interval for the indirect effect. CFA/SEM tables add loadings "
        "and fit indices. DiD event-study leads should be near zero before treatment if parallel "
        "trends look credible. RDD reports the jump at the cutoff plus balance and density checks.",
        S["body"],
    ))
    story.append(PageBreak())

    story.append(P("Chapter R · continued — a synthetic practice table", S["h1"]))
    story.append(P(
        "<b>Synthetic Table S1 — Team performance</b> (made-up numbers for practice only). "
        "H1: Training hours positively relate to team performance. "
        "H2: Team autonomy strengthens that positive link. "
        "Stars: * p&lt;.05; ** p&lt;.01; *** p&lt;.001. Standard errors in parentheses.",
        S["caption"],
    ))
    story.append(synth_table(S))
    story.append(Spacer(1, 2 * mm))
    story.append(P(
        "How to read Table S1. Model 1 is mostly controls: autonomy and firm size are not "
        "significant. Model 2 adds training: 0.38*** is positive and highly significant, so "
        "<b>H1 is supported</b>. Within R² rises from 0.09 to 0.16, which fits the idea that "
        "training helps explain performance. Model 3 adds Training × Autonomy = 0.22**. That "
        "positive interaction means the training–performance link is stronger when autonomy is "
        "higher, so <b>H2 is supported</b>. Firm size stays insignificant in every model: do not "
        "invent a firm-size story. N stays 640 with firm and year fixed effects, so identification "
        "comes from within-firm change over time, not from a simple cross-section of different firms.",
        S["body"],
    ))
    story.append(P(
        "A reusable Results sentence: “In Model 2, the coefficient on training hours is 0.38 "
        "(SE = 0.10, p &lt; .001), supporting H1. In Model 3, the interaction with autonomy is "
        "0.22 (p &lt; .01), supporting H2. N = 640; firm and year fixed effects are included.”",
        S["note"],
    ))
    story.append(P(
        "Try a second mental check. Suppose a paper predicted a <b>negative</b> effect of "
        "bureaucracy on creativity, and the table showed −0.05 (0.06) with no stars. That "
        "hypothesis is not supported: the sign matches, but the estimate is not distinguishable "
        "from zero. If the table showed +0.25**, the hypothesis is also not supported, because "
        "the sign is wrong. Stars without the right sign are not a win.",
        S["body"],
    ))
    story.append(rem(
        "Read sign + stars + the right row. Check N, R², FE, and clustering. Write support or "
        "non-support in plain sentences.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 1 ==========
    story.append(P("Chapter 1 · Introduction to empirical research in management", S["h1"]))
    story.append(P(
        "Session 1 opens the door. Management research is not only personal opinion about firms. "
        "It is a public craft. You ask a clear question, define constructs, measure variables, "
        "choose a design, and show evidence that other people can check. That is why quantitative "
        "work uses standardized methods. In theory, another researcher should be able to follow "
        "your steps and get a similar answer. Thinking carefully about measurement is not extra "
        "work. It is the work.",
        S["body"],
    ))
    story.append(P(
        "The slides begin with where good papers live. Top outlets include Academy of Management "
        "Journal, Academy of Management Review, Administrative Science Quarterly, Strategic "
        "Management Journal, Organization Science, Journal of International Business Studies, "
        "and related A and A-/B+ journals. Finding papers means library databases, Google Scholar, "
        "and working-paper sites such as SSRN and NBER. Reading those papers teaches the language "
        "of the field: how claims are framed, how methods are justified, and how results are written.",
        S["body"],
    ))
    story.append(P("Strategies of inquiry", S["h2"]))
    story.append(P(
        "Inquiry comes in families. <b>Qualitative</b> approaches—ethnography, case study, "
        "narrative—go deep into meaning and process. <b>Quantitative</b> approaches—surveys, "
        "experiments, archival models—use instruments and statistics. <b>Mixed methods</b> "
        "combine both. Method choice should follow the research question, not fashion. If you "
        "need prevalence in a population, a survey may fit. If you need cause under controlled "
        "conditions, an experiment may fit. If you need how and why in context, qualitative "
        "work may fit.",
        S["body"],
    ))
    story.append(P(
        "A shared vocabulary helps every later week. A <b>construct</b> is an abstract idea "
        "(for example “academic ability”). A <b>variable</b> is something you can measure and "
        "assign a number. Hypotheses are testable statements about relations among variables. "
        "Independent variables are predictors or supposed causes. The dependent variable is the "
        "outcome. Controls are other factors you hold constant so the main link is clearer. "
        "The lecture’s simple model—socioeconomic status, ability, achievement—shows how "
        "theoretical boxes become measured variables in a path diagram.",
        S["body"],
    ))
    story.append(rem(
        "Write the question, name the constructs, and say how each construct becomes data. "
        "That habit travels through the whole course.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 2 ==========
    story.append(P("Chapter 2 · Theory development and research design", S["h1"]))
    story.append(P(
        "Session 2 asks a quieter question: what are we trying to build? Science seeks truth "
        "and creates knowledge through logic plus evidence. The ultimate hope is to improve "
        "understanding of the human and organizational world. Research has three common purposes. "
        "<b>Exploration</b> satisfies curiosity, checks whether a larger study is feasible, and "
        "develops methods. <b>Description</b> carefully reports what, where, when, and how. "
        "<b>Explanation</b> goes further and asks why. Scientific research is systematic, "
        "controlled, empirical, and critical. It is guided by theory and hypotheses, or it ends "
        "by proposing theory and propositions.",
        S["body"],
    ))
    story.append(P(
        "Karl Popper’s idea of <b>falsification</b> sits at the center. We cannot prove a theory "
        "true forever. We can try to show it is wrong under clear tests. Testing improves theories. "
        "Theories that cannot be tested, re-tested, and revised do not belong in science. Theory "
        "is about what is, not about moral wishes for what should be. Belief and philosophy may "
        "inspire questions, but they are not substitutes for testable explanation.",
        S["body"],
    ))
    story.append(P("Building blocks and contribution", S["h2"]))
    story.append(P(
        "Whetten (1989) gives four building blocks of a complete theory. <b>What</b>: which factors "
        "belong in the explanation—complete enough, but not bloated. <b>How</b>: how the factors "
        "relate. <b>Why</b>: the deeper psychological, economic, or social logic that justifies "
        "those links. <b>Who / where / when</b>: boundary conditions. A real contribution can "
        "change the core what/how logic, challenge the why assumptions, or add moderators for "
        "who/when/where. When you judge a conceptual paper, ask what is new and whether the new "
        "piece earns its place.",
        S["body"],
    ))
    story.append(P(
        "Sutton and Staw remind us what theory is <b>not</b>: lists of references, data alone, "
        "lists of variables, diagrams without logic, or hypotheses without reasons. Weick adds "
        "that theorizing is a process, not only a finished product. Davis’s “That’s interesting” "
        "and Tihanyi’s move toward “That’s important” push you to care about both surprise and "
        "real stakes. Design follows theory: once you know the claim, you can choose survey, "
        "experiment, panel, or qualitative tools that can actually test or build that claim.",
        S["body"],
    ))
    story.append(rem(
        "A design is only as clear as the theoretical claim behind it. State what, how, why, "
        "and the boundaries before you pick software.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 3 ==========
    story.append(P(
        "Chapter 3 · Survey research, measurement, mediation and moderation", S["h1"],
    ))
    story.append(P(
        "Session 3 is about turning a research question into trustworthy, generalizable evidence "
        "from people’s answers. A survey is a standardized procedure: the same questions, a "
        "defined population, a sample, and self-reports of attitudes, behavior, or attributes. "
        "It is built for measurement and estimation. It is not a deep open-ended conversation, "
        "not automatic proof of actual behavior, and not a substitute for experiments when the "
        "main goal is cause.",
        S["body"],
    ))
    story.append(P(
        "Quality is built step by step: research question → instrument → sampling → fieldwork → "
        "data preparation → analysis. Each stage can introduce error, so fix problems at the "
        "source when you can. Sampling has three links. The <b>population</b> is everyone the "
        "question is about. The <b>sampling frame</b> is the reachable list from which you draw. "
        "The <b>sample</b> is who you actually measure. A perfect random draw from a weak frame "
        "still fails. Probability sampling supports statistical inference. Non-probability "
        "samples (convenience, snowball, quota) are useful for pilots and hard-to-reach groups, "
        "not for population claims. Larger N reduces random sampling error, but it does not "
        "repair bad questions, incomplete frames, or self-selection.",
        S["body"],
    ))
    story.append(P("Reliability, validity, mediation, moderation", S["h2"]))
    story.append(P(
        "<b>Reliability</b> means consistency—for example test–retest or Cronbach’s alpha for "
        "internal consistency. <b>Validity</b> means you measure what you claim to measure "
        "(face, content, criterion, and related checks). Reliability comes first: an unstable "
        "measure cannot be valid.",
        S["body"],
    ))
    story.append(P(
        "Mediation and moderation answer different questions. A <b>mediator</b> sits on the path "
        "from X to Y and answers how or why. Classic teaching uses Baron and Kenny steps; Sobel’s "
        "test asks whether the X–Y link shrinks after the mediator enters; modern practice often "
        "adds a bootstrap confidence interval for the indirect effect. A <b>moderator</b> answers "
        "when or for whom: the X→Y link changes across levels of Z. In regression you usually "
        "include X, Z, and the interaction X×Z, then interpret the interaction at meaningful "
        "levels of the moderator. The Li and Tang hubris paper is the session’s assigned example "
        "of moderation in a management setting.",
        S["body"],
    ))
    story.append(rem(
        "Surveys estimate and compare. Experiments (and later quasi-experiments) carry more of "
        "the causal load. Keep mediation (how/why) separate from moderation (when/for whom).",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 4 ==========
    story.append(P("Chapter 4 · Structural equation modeling (SEM), EFA and CFA", S["h1"]))
    story.append(P(
        "Session 4 introduces SEM as a family of tools with many names: covariance structure "
        "analysis, path analysis, confirmatory factor analysis, latent variable modeling. The "
        "shared idea is simple to say and careful to do. You specify a model that explains "
        "relations among variables with relatively few parameters. You estimate those parameters "
        "(often with maximum likelihood). Then you ask whether the covariance matrix implied by "
        "your model is close to the covariance matrix in the sample.",
        S["body"],
    ))
    story.append(P(
        "Diagrams use boxes for measured variables, ovals for latent variables, single arrows "
        "for loadings or regressions, and double arrows for covariances. SEM has two parts. The "
        "<b>measurement model</b> links observed items to latent constructs—this is the "
        "factor-analytic heart. The <b>structural model</b> links constructs (or observed "
        "variables) to one another. Before trusting paths, check identification. A common rule "
        "for a single factor is at least three indicators with non-zero loadings, no free "
        "correlated errors that break identification, and a scale constraint (fix the factor "
        "variance or one loading to 1).",
        S["body"],
    ))
    story.append(P(
        "Model evaluation compares sample covariances S with model-implied covariances Σ(θ). "
        "Fit indices help you judge overall fit. Comparative fit index (CFI) values above about "
        ".90 are often called good, with .95 seen as stronger. Root mean square error of "
        "approximation (RMSEA) is widely used; lower values are better. Even a well-fitting "
        "model still needs significant and sensible path estimates: divide each parameter by "
        "its SE and interpret like other coefficients.",
        S["body"],
    ))
    story.append(P(
        "People mix up EFA and CFA. <b>Exploratory factor analysis (EFA)</b> lets the data "
        "suggest how many factors and which items load where. It helps early, when measurement "
        "structure is unclear. <b>Confirmatory factor analysis (CFA)</b> tests a pre-specified "
        "structure: you state which items belong to which construct, then check whether that "
        "story fits. In management papers, CFA often comes before structural tests. Software "
        "such as AMOS appears in this session because SEM is hands-on: draw the model, estimate, "
        "read fit, then read paths the same way you read regression output.",
        S["body"],
    ))
    story.append(rem(
        "Separate measurement fit from structural claims. A pretty path diagram is not evidence "
        "until identification, fit, and path tests are in place.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 5 ==========
    story.append(P("Chapter 5 · Experiments", S["h1"]))
    story.append(P(
        "Session 5 is about cause. If you can assign the treatment, you get closer to answering "
        "“does X change Y?” The slides distinguish four kinds of experiments, and the differences "
        "matter when you write methods sections.",
        S["body"],
    ))
    story.append(P(
        "A <b>true experiment</b> may happen in a lab or in the field. Five steps appear in the "
        "lecture: (1) at least two groups—experimental and control; (2) random assignment of "
        "individuals to groups; (3) pretest measurement of dependent variables; (4) introduction "
        "of the intervention; (5) posttest measurement. Randomization is the key that makes "
        "groups comparable in expectation. Larger groups make that balance more trustworthy.",
        S["body"],
    ))
    story.append(P(
        "A <b>quasi-experiment</b> looks similar but lacks full random assignment. Management "
        "policy studies often sit here. One branch office receives a new TQM method; another "
        "keeps the old method. At year end, quality is higher in the TQM branch. Is that a "
        "quasi-experiment? Usually yes: without random assignment, the offices may already "
        "differ, and other factors may confound the result.",
        S["body"],
    ))
    story.append(P(
        "A <b>natural experiment</b> is not conducted by the researcher. An event happens in the "
        "world; the researcher evaluates it and does not control who receives treatment. A "
        "<b>naturalistic experiment</b> is arranged to happen under natural conditions—you make "
        "the data occur in the field—but group membership is still not randomly assigned and "
        "outside factors remain hard to control. The difference: natural experiments just happen; "
        "naturalistic ones are contrived to happen outside the lab.",
        S["body"],
    ))
    story.append(P(
        "When you write about experiments, name the design honestly. Say what was randomized, "
        "what was measured, and which threats remain (selection, history, demand effects, "
        "artificial settings). Experiments are strong on internal validity. Surveys and archival "
        "studies may be stronger on realism or scale. Later weeks—IV, DiD, RDD—are tools for "
        "causal claims when true randomization is missing. The Jia et al. AI-and-creativity "
        "paper is the syllabus experimental-style reading.",
        S["body"],
    ))
    story.append(rem(
        "Random assignment is the cleanest story for cause. If you did not randomize, say so "
        "and name the remaining threats.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 6 ==========
    story.append(P("Chapter 6 · Longitudinal research and panel data", S["h1"]))
    story.append(P(
        "A cross-section is one photograph. Longitudinal data is a film. Session 6 focuses on "
        "following units over time and analyzing those data in Stata-style panel tools. Three "
        "cousins appear in the slides. <b>Time series</b>: many periods, few units (for example "
        "one country’s macro series). <b>Pooled cross sections</b>: different samples each period. "
        "<b>Panel data</b>: the same entities observed multiple times—firms across years, people "
        "across survey waves, regions across decades. Panels help describe change, improve trend "
        "estimates, and support stronger designs than one-shot associations, including policy "
        "evaluation ideas.",
        S["body"],
    ))
    story.append(P(
        "Practically, data should be in <b>long form</b>: entity and time in rows, variables in "
        "columns. Wide data must be reshaped. In Stata you set the panel structure with xtset "
        "before commands such as xtreg. Entities can be states, companies, families, individuals, "
        "or countries. The dataset looks like repeated rows for entity 1 in years 1, 2, 3, then "
        "entity 2, and so on.",
        S["body"],
    ))
    story.append(P("Fixed effects and random effects", S["h2"]))
    story.append(P(
        "Write the error as uit = ci + eit. The term ci captures unobserved, time-invariant "
        "traits of the entity. If ci correlates with predictors X, call it a fixed effect and "
        "worry about endogeneity. <b>Fixed effects (FE)</b> allow that correlation; they "
        "difference out time-invariant confounders and focus on within-entity change. "
        "<b>Random effects (RE)</b> assume ci is uncorrelated with X. RE can be more efficient "
        "and can keep time-invariant regressors, but the assumption is strong. If the correlation "
        "is present, FE is safer for that class of omitted variables. Either way, compute "
        "standard errors carefully, often with clustering.",
        S["body"],
    ))
    story.append(P(
        "When you read a panel table, look for firm FE, year FE, within R², and clustered SE. "
        "Those notes tell you which variation identifies the coefficient. The Chatterjee and "
        "Hambrick narcissism paper is the session’s archival-style example: repeated firm "
        "observations and careful measurement of an executive trait linked to strategy and "
        "performance.",
        S["body"],
    ))
    story.append(rem(
        "Panels buy time variation. FE uses within change and absorbs stable confounders. RE "
        "needs a stronger independence assumption.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 7 ==========
    story.append(P("Chapter 7 · Endogeneity and instrumental variables", S["h1"]))
    story.append(P(
        "Session 7 names a quiet threat behind many regressions. <b>Endogeneity</b> means an "
        "explanatory variable is correlated with the error term. Then OLS coefficients are biased "
        "and inconsistent: the number on the page may not be the causal effect you want, and "
        "reliable inference becomes almost impossible. The first practical step is to say which "
        "variables are endogenous and why.",
        S["body"],
    ))
    story.append(P(
        "Three classic sources appear in the slides. <b>Omitted variables</b>: a factor that "
        "belongs in the model is missing and correlates with included X. Example: CEO pay rises "
        "with firm size, but ability is hard to observe; ability sits in the error, correlates "
        "with size, and contaminates the size coefficient. <b>Simultaneity</b>: X and Y cause "
        "each other in equilibrium—for example antitakeover provisions and firm value. "
        "<b>Measurement error</b>: proxies differ from the true construct, and that difference "
        "enters the error.",
        S["body"],
    ))
    story.append(P("Instruments and 2SLS", S["h2"]))
    story.append(P(
        "One cure is an <b>instrumental variable (IV)</b>. An instrument z must be "
        "<b>relevant</b>: after controls, it still correlates with the endogenous X (the first-"
        "stage coefficient on z is not zero). It must also satisfy <b>exclusion</b>: cov(z, u) = 0, "
        "so z affects Y only through X. <b>Two-stage least squares (2SLS)</b> first predicts "
        "endogenous X from controls and instruments, then regresses Y on that predicted X and "
        "controls. Do this with proper software so standard errors account for the generated "
        "regressor. More instruments can help asymptotically, but in finite samples they can "
        "worsen 2SLS bias.",
        S["body"],
    ))
    story.append(P(
        "Good instruments come from institutional knowledge, not from fishing. Bennedsen et al. "
        "(2007) study whether family CEO succession hurts performance. They use the gender of "
        "the first-born child of a departing CEO as an instrument: relevant for family succession "
        "choices, argued not to affect performance except through succession. First-stage results "
        "support relevance; second-stage IV estimates of the negative succession effect are larger "
        "than OLS. Other answers to endogeneity in this course include DiD, RDD, and panel "
        "methods discussed nearby.",
        S["body"],
    ))
    story.append(rem(
        "Name the endogeneity story first. An instrument needs both relevance and exclusion. "
        "Without a real institutional reason, “IV” is only a label.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 8 ==========
    story.append(P("Chapter 8 · Difference-in-differences (DiD)", S["h1"]))
    story.append(P(
        "Session 8 shows a popular way to mimic an experiment with observational data. One group "
        "receives a treatment—a law, a policy, a program. Another group does not. You observe "
        "both before and after. If you only look at the treated group’s before–after change, "
        "you cannot separate the treatment from general time trends. DiD borrows the control "
        "group’s change as the stand-in for what would have happened without the intervention.",
        S["body"],
    ))
    story.append(P(
        "In a table, the estimate is (Y_treat,after − Y_treat,before) − (Y_control,after − "
        "Y_control,before). Levels can differ between groups. What must line up is the "
        "<b>parallel trends</b> assumption: without treatment, the two groups would have moved "
        "in parallel. If the treated group was already on a steeper path, DiD will misstate the "
        "effect. The lecture shows this both in numbers and in graphs: wrong trends produce "
        "wrong “treatment effects.”",
        S["body"],
    ))
    story.append(P(
        "In a two-period regression you often see Y = β0 + β1 Treat + β2 After + β3 (Treat×After) "
        "+ ε, where <b>β3 is the DiD estimate</b>. With many periods, two-way fixed effects "
        "(unit FE + time FE) and event-time leads and lags are common. Pre-treatment leads should "
        "be near zero if parallel trends look credible. Cluster standard errors at the level "
        "where treatment is assigned. Staggered adoption needs extra care; simple TWFE is not "
        "always enough, but the course’s core message remains: identify the contrast, defend "
        "parallel trends, and show pre-trends when you can.",
        S["body"],
    ))
    story.append(P(
        "When you explain DiD in an essay, write the formula, name parallel trends, identify β3, "
        "and say how you would check pre-trends. The Bai and Ru carbon trading paper is the "
        "syllabus example for this quasi-experimental family.",
        S["body"],
    ))
    story.append(rem(
        "DiD is not magic. It is a parallel-trends story told with a double difference. Show "
        "the assumption and the β3 clearly.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 9 ==========
    story.append(P("Chapter 9 · Regression discontinuity design (RDD)", S["h1"]))
    story.append(P(
        "Session 9 starts from a hard truth in strategy research: firm choices are endogenous. "
        "OLS of performance on strategy often mixes cause with selection. Talented firms may "
        "choose “good” strategies and also perform well. RDD looks for a cutoff where treatment "
        "status jumps, while other factors should change smoothly. Near the cutoff, assignment "
        "is almost like local randomization—the sharpest quasi-experimental cousin of a true "
        "experiment when the design is clean.",
        S["body"],
    ))
    story.append(P(
        "In a <b>sharp RDD</b>, treatment is determined by whether a running variable crosses "
        "cutoff c. In a <b>fuzzy RDD</b>, the cutoff changes the probability of treatment; "
        "estimation has an IV flavor and recovers a local average treatment effect for compliers. "
        "Flammer-style close-call shareholder votes make the intuition concrete: a proposal that "
        "passes with 50.1% versus fails with 49.9% creates a jump in policy with almost no "
        "systematic firm difference at the threshold. Far from the cutoff, firms may differ a "
        "lot; near the cutoff, they look alike except for the discrete policy change.",
        S["body"],
    ))
    story.append(P(
        "Validity work matters as much as the point estimate. Check density continuity (no "
        "manipulation of the running variable), covariate balance around the cutoff, the RD "
        "plot for a visible jump, and robustness to bandwidth and polynomial choices. Report "
        "the local effect honestly: RDD speaks clearly near the cutoff, not as a global claim "
        "about all firms far from the threshold. Place the method next to IV and DiD in your "
        "causal toolkit, and say why the discontinuity is credible in your setting.",
        S["body"],
    ))
    story.append(rem(
        "RDD needs a real cutoff plus smoothness of confounders. Prove the jump, test "
        "manipulation and balance, and keep claims local.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 10 ==========
    story.append(P("Chapter 10 · Event studies", S["h1"]))
    story.append(P(
        "Session 10 studies how markets react when news becomes public. An <b>event</b> is an "
        "announcement: merger, earnings release, product launch, privacy policy change, and so "
        "on. An <b>event study</b> isolates the stock-price impact of that news beyond what was "
        "expected. Classic references include Fama, Fisher, Jensen, and Roll (1969) and review "
        "pieces such as MacKinlay (1997). The method is econometric, but the story is simple: "
        "separate the surprise from the normal path of returns.",
        S["body"],
    ))
    story.append(P(
        "Seven practical steps appear in the slides: define the event and the event window; "
        "select firms with usable data; measure abnormal returns; estimate normal performance "
        "in a pre-event estimation window; define tests; run diagnostics; interpret. Abnormal "
        "return is actual return minus expected return. A common expected-return model is the "
        "market model Rit = αi + βi Rmt + εit. Then ARi,τ = Ri,τ − α̂i − β̂i Rm,τ. Researchers "
        "often sum abnormal returns into <b>CAR</b> (cumulative abnormal return) over a short "
        "window such as (0, +1) or (−1, +1).",
        S["body"],
    ))
    story.append(P(
        "Power rises when timing is precise and anticipation is low. If rumors leak early, the "
        "price may move before your official day 0. If many other events hit the same window, "
        "interpretation gets muddy. Voluntary events can carry more managerial information; "
        "events that trigger later events (antitrust fights after mergers, competing bids) "
        "complicate the story. Efficient-market ideas sit in the background: prices absorb "
        "public information quickly, which is why short windows are popular. When you write "
        "results, say which normal model you used, which window, mean CAR, and whether the "
        "null of zero abnormal return is rejected. The Martin et al. privacy paper is the "
        "syllabus reading for this week.",
        S["body"],
    ))
    story.append(rem(
        "AR = actual − expected. Choose the window with care. Precise, unanticipated events "
        "give cleaner tests.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 11 ==========
    story.append(P("Chapter 11 · Qualitative methods and grounded theory", S["h1"]))
    story.append(P(
        "Session 11 changes the camera angle. Qualitative research—often called interpretive—"
        "relies on thick verbal description of people in their own territory and language. It "
        "is useful when you need why and how in context, or when little is known and you cannot "
        "yet write a tight survey. Quantitative work answers “how many?” with designs fixed in "
        "advance. Qualitative work often lets design emerge, samples theoretically, and reasons "
        "inductively. Data are rich and slow to analyze; that is a feature when meaning matters.",
        S["body"],
    ))
    story.append(P(
        "The two approaches are not enemies. Research questions and situations guide the choice. "
        "Many projects become more complete when both are used. Both still care about quality. "
        "Quantitative reliability stresses replicable stability. Qualitative work stresses a "
        "true and full picture of the constructs under study—trustworthiness and coherence—"
        "because the researcher is part of the instrument.",
        S["body"],
    ))
    story.append(P(
        "Method families include ethnography, historical research, action research, case study, "
        "and grounded theory. <b>Grounded theory</b> builds middle-range theory from data. "
        "Collection and analysis run together. You sample theoretically, compare constantly, "
        "write memos, and stop around theoretical saturation. Coding languages differ by school: "
        "Strauss and Corbin use open → axial → selective; Glaser stays more emergent; Charmaz "
        "offers a constructivist path where theory is co-constructed and researcher stance is "
        "acknowledged. Use grounded theory for process questions and thin existing theory. Do "
        "not pretend it is a shortcut for testing a fixed hypothesis on a population. The Bednar "
        "and Brown “organizational ghosts” paper is the assigned qualitative reading.",
        S["body"],
    ))
    story.append(rem(
        "Qualitative rigor is systematic work with meaning, not soft decoration. Say your "
        "tradition, sampling logic, and coding path out loud.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 12 ==========
    story.append(P("Chapter 12 · Case study research", S["h1"]))
    story.append(P(
        "Session 12 follows Yin’s loop: plan, design, collect, analyze, share. A case study is "
        "an empirical inquiry into a contemporary phenomenon in its real-life context, especially "
        "when boundaries between phenomenon and context are blurred, using multiple sources of "
        "evidence. It preserves a holistic view of people, teams, organizations, decisions, and "
        "processes. Choose it for how/why questions, contemporary settings, and situations where "
        "you cannot assign treatments as in an experiment.",
        S["body"],
    ))
    story.append(P(
        "Compared with experiments (researcher control), surveys (attitudes and frequencies), or "
        "archival traces, case studies aim at a holistic account of a contemporary how/why. "
        "Designs may be exploratory (map the ground), descriptive (full portrait), or explanatory "
        "(causal and process links). Traditions differ. Yin’s more positivist protocol emphasizes "
        "construct, internal, and external validity plus reliability. Eisenhardt’s inductive "
        "theory building iterates within- and cross-case analysis toward novel, testable theory. "
        "Stake’s interpretivist focus understands the particular case—intrinsic, instrumental, "
        "or collective.",
        S["body"],
    ))
    story.append(P(
        "Design components include study questions, propositions, unit(s) of analysis, the logic "
        "linking data to propositions, and criteria for interpreting findings. The unit of "
        "analysis defines the case: person, team, firm, decision, or process. Case selection is "
        "purposive, not random; you choose cases that fit the question and framework. Single "
        "cases can be powerful for unusual or revelatory settings. Multiple cases support "
        "comparison and stronger analytic generalization. Triangulation across interviews, "
        "documents, and observation is a practical quality habit. The usual goal is analytic "
        "generalization to theory, not statistical generalization to a population. The Su, Gao, "
        "and Tan optimal-distinctiveness paper is the syllabus case-style reading.",
        S["body"],
    ))
    story.append(rem(
        "Case study = how/why in real context with multiple evidence sources. Select cases on "
        "purpose; generalize to theory, not to a census.",
        S,
    ))
    story.append(PageBreak())

    # ========== CH 13 ==========
    story.append(P("Chapter 13 · Large language model (LLM) based methods", S["h1"]))
    story.append(P(
        "The last methods session brings a new tool into an old craft. An LLM is a generative "
        "model pretrained on large text corpora. It predicts the next token; researchers assign "
        "tasks through prompts; the model returns text, labels, or structured outputs. It learns "
        "language and some domain knowledge at scale, handles zero-shot and few-shot tasks "
        "without full retraining, and can classify, summarize, rewrite, and extract. Management "
        "research needs this because unstructured text keeps growing: reviews, interviews, "
        "emails, reports, social media, meeting notes. Keyword matching misses negation, irony, "
        "and context; LLMs can capture more of that meaning and lower the entry cost of coding.",
        S["body"],
    ))
    story.append(P(
        "The method landscape in the slides includes text classification and coding, sentiment "
        "and tone, topic and concept extraction, qualitative analysis support, literature "
        "summarization, and expert-judgment or synthetic-data uses. A careful classification "
        "prompt has a role and task statement, clear categories with edge cases, optional "
        "few-shot examples, the text to code, and a fixed output format such as label plus a "
        "one-sentence rationale. Keep an “uncertain” category. Zero-shot gives definitions only; "
        "few-shot adds labeled examples to align judgments. Before a full run, fill every "
        "bracket in the template, freeze the scheme, save the prompt and model version, and "
        "pilot on a sample with manual review.",
        S["body"],
    ))
    story.append(P(
        "For qualitative assistance, the model may organize passages and propose themes, but "
        "the researcher must stay in contact with original quotes and locations. Theme names "
        "should stay grounded in the data. Literature tools can summarize and extract claims, "
        "yet disagreements and primary sources still need human judgment. New speed does not "
        "remove old duties. Reliability, validity, reproducibility, bias, privacy, and ethics "
        "still apply. Treat LLM output as evidence that needs audit, not as automatic truth. "
        "Used well, LLMs widen feasible questions; used carelessly, they only automate mistakes. "
        "The Yang et al. geopolitical supply-chain paper is the assigned reading for this session.",
        S["body"],
    ))
    story.append(rem(
        "Prompt clearly, fix the scheme, save the version, and check by hand. An LLM is a "
        "research assistant, not a substitute for validity and ethics.",
        S,
    ))
    story.append(Spacer(1, 3 * mm))
    story.append(P(
        "You now have one chapter for each weekly methods theme, plus Chapter R for reading "
        "tables. The next page compresses the whole course into one dense A4 cheat sheet.",
        S["note"],
    ))
    story.append(NextPageTemplate("cheat"))
    story.append(PageBreak())
    return story


def cheat_columns(S):
    h, b = S["cheat_h"], S["cheat_b"]
    blocks = []

    def add(title, lines):
        blocks.append(P(title, h))
        for line in lines:
            blocks.append(P(line, b))

    add("R · READING RESULTS", [
        "Table = claim in numbers. Check sign, size, uncertainty, match to H.",
        "DV title · rows=predictors · coef +/− · SE ( ) · t≈b/SE · p · stars.",
        "Stars often: * .05 ** .01 *** .001 († .10). Always read the note.",
        "Also: R²/within R² · N · FE · clustered SE · model columns left→right.",
        "H positive → sig + · H negative → sig − · wrong sign/no stars → not supported.",
        "Stronger moderation → interaction often same sign; weaker → opposite.",
        "Mediation: a,b,c,c′ + Sobel/bootstrap CI. DiD leads≈0 pre. RDD: jump+balance.",
        "Results line: b=__ (SE=__, stars). Supports/not H#. Interaction=__.",
        "SYNTHETIC S1: Training 0.38*** → H1 yes; Train×Autonomy 0.22** → H2 yes; size n.s.",
    ])
    add("1 · EMPIRICAL INTRO", [
        "Public craft: question → constructs → measures → design → checkable evidence.",
        "Quant standardized & replicable; forces clear measurement.",
        "Qual / quant / mixed — method follows the question.",
        "Construct (abstract) vs variable (measurable). IV predicts; DV outcome; controls.",
        "Find papers: AMJ/AMR/ASQ/SMJ… · Scholar · SSRN/NBER.",
    ])
    add("2 · THEORY & DESIGN", [
        "Science = logic + evidence. Purposes: explore, describe, explain.",
        "Popper: falsify, do not prove forever. Untestable → dismiss.",
        "Theory = what is (not should be). Testable links among variables.",
        "Whetten: What · How · Why · Who/Where/When.",
        "Contribute by changing what/how, challenging why, or adding moderators.",
        "Not theory: citation lists, data alone, variable lists, empty diagrams.",
    ])
    add("3 · SURVEY / MED–MOD", [
        "Survey: standardized self-report to estimate a population. Weak as pure causal proof.",
        "Workflow: question→instrument→sampling→field→clean→analyze.",
        "Population→frame→sample. Probability for inference; convenience for pilots.",
        "Bigger N ≠ fix bad frame/questions/nonresponse.",
        "Reliability (consistency) before validity (correctness).",
        "Mediator=how/why; moderator=when/for whom (include X, Z, X×Z).",
        "Baron–Kenny, Sobel, bootstrap CI for indirect effects.",
    ])
    add("4 · SEM / EFA / CFA", [
        "SEM = measurement (items→latents) + structure (latents→paths).",
        "Fit Σ(θ) to S. Identify (≥3 indicators; fix scale).",
        "CFI ≳.90/.95 · RMSEA lower better · still test path signs/SEs.",
        "EFA explores; CFA confirms a pre-specified measurement model (AMOS).",
    ])
    add("5 · EXPERIMENTS", [
        "True: ≥2 groups, random assignment, pretest, treatment, posttest.",
        "Quasi: limited/no randomization (common in policy) → confounding risk.",
        "Natural: evaluate an event that happened. Naturalistic: arranged in field, not fully controlled.",
        "Name design + threats (selection, history, demand, artificiality).",
    ])
    add("6 · PANEL / LONGITUDINAL", [
        "Cross-section=photo; panel=same entities over time. Also time series & pooled CS.",
        "Long form + xtset. FE allows corr(ci,X); within variation; absorbs stable confounders.",
        "RE assumes no corr(ci,X); can keep time-invariant X. Read FE notes, within R², clusters.",
    ])
    add("7 · ENDOGENEITY / IV", [
        "Endogeneity: corr(X,error) → biased/inconsistent OLS.",
        "Sources: omitted variables, simultaneity, measurement error.",
        "IV z: relevance (corr with X) + exclusion (affects Y only via X).",
        "2SLS: X̂ from controls+z; Y on X̂+controls (proper SEs). Need institutional logic.",
        "Example: first-born gender → family CEO succession (Bennedsen et al.).",
    ])
    add("8 · DiD", [
        "Effect=(YT,after−YT,before)−(YC,after−YC,before). Control path=counterfactual trend.",
        "Parallel trends key (levels may differ). β3 on Treat×After is DiD.",
        "Many periods: TWFE / event-time; pre-leads≈0. Cluster at treatment level.",
    ])
    add("9 · RDD", [
        "Cutoff c: treatment jumps; confounders smooth → local randomization near c.",
        "Sharp: treat if running≥c. Fuzzy: shifts P(treat); LATE/IV-style.",
        "Checks: density continuity, covariate balance, RD plot, bandwidth robustness.",
        "Local external validity. Close votes (50.1 vs 49.9) = classic intuition.",
    ])
    add("10 · EVENT STUDY", [
        "Event=public announcement; isolate price impact vs expected return.",
        "Steps: window·sample·AR=actual−expected·estimate normal·test·diagnose·interpret.",
        "Market model Rit=α+βRmt+ε; CAR over short window; H0 mean AR=0.",
        "Threats: confounders, leakage, outliers, wide windows. Precise timing ↑ power.",
    ])
    add("11 · QUAL / GROUNDED THEORY", [
        "Thick description; why/how in context; little known. Researcher as instrument.",
        "vs Quant: inductive, emergent design, theoretical sampling, rich/slow data.",
        "GT: theory from data; collect↔analyze; constant comparison; memos; saturation.",
        "Coding open→axial→selective (S&C). Schools: Glaser / Strauss&Corbin / Charmaz.",
    ])
    add("12 · CASE STUDY", [
        "Yin: contemporary phenomenon in real context; blurred boundaries; multi-evidence.",
        "How/why; no treatment control; holistic. Purposive cases, not random samples.",
        "Design: questions, propositions, unit of analysis, linking logic, interpret criteria.",
        "Single vs multiple; Yin / Eisenhardt / Stake. Analytic (not statistical) generalization.",
    ])
    add("13 · LLM METHODS", [
        "LLM: prompt→labels/text. Coding, sentiment, themes, lit summary, qual assist.",
        "Prompt: role·categories+edges·few-shots·text·fixed output·uncertain bin.",
        "Save model+prompt; pilot+human check; keep quotes. Audit validity, bias, ethics.",
    ])
    add("TOOLKIT · EXAM MOVES · GRADES", [
        "Causal ladder (rough): true experiment → clean RDD → good IV → DiD → FE panel → OLS association.",
        "Always: assumption · identifying variation · sign+SE/stars · supported or not.",
        "Essay habit: define → why used → key assumption/threat → how to read estimate → one example.",
        "Grades: attendance 10 · group 20 · individual 30 · final 40. Read each week’s paper.",
    ])
    return blocks


def build():
    S = styles()
    doc = BaseDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=13 * mm, bottomMargin=14 * mm,
        title="Research Methods Study Book",
        author="Tongji SEM course summary",
    )
    normal_frame = Frame(
        MARGIN, 14 * mm, PAGE_W - 2 * MARGIN, PAGE_H - 27 * mm, id="normal",
    )
    cheat_top, cheat_bottom, gap = 11 * mm, 8 * mm, 3 * mm
    usable_w = PAGE_W - 2 * (9 * mm)
    col_w = (usable_w - 2 * gap) / 3
    left0 = 9 * mm
    height = PAGE_H - cheat_top - cheat_bottom
    frames_cheat = [
        Frame(left0, cheat_bottom, col_w, height - 1 * mm, id="c1"),
        Frame(left0 + col_w + gap, cheat_bottom, col_w, height - 1 * mm, id="c2"),
        Frame(left0 + 2 * (col_w + gap), cheat_bottom, col_w, height - 1 * mm, id="c3"),
    ]
    doc.addPageTemplates([
        PageTemplate(id="main", frames=[normal_frame], onPage=header_footer),
        PageTemplate(id="cheat", frames=frames_cheat, onPage=cheat_footer),
    ])
    story = build_story(S)
    story.extend(cheat_columns(S))
    doc.build(story)

    pdf = pymupdf.open(OUT)
    n = pdf.page_count
    print(f"Wrote {OUT} with {n} pages")
    if not (16 <= n <= 20):
        raise SystemExit(f"Page count {n} outside 16–20 target")
    print("Cheat sheet starts with:", pdf[-1].get_text()[:200].replace("\n", " | "))
    return n


if __name__ == "__main__":
    build()
