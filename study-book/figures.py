#!/usr/bin/env python3
"""Draw the study book's figures (PNG files in figures/). Numbers marked illustrative in captions are made up."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent / "figures"
FONT_DIR = Path("/usr/share/fonts/truetype/liberation")

NAVY = "#0f2744"
BLUE = "#1e3a5f"
MID = "#3b6ea5"
LIGHT = "#dfe8f2"
PALE = "#eef3f8"
RED = "#b03a2e"
GREEN = "#2e7d4f"
GREY = "#64748b"
INK = "#1f2937"

for f in FONT_DIR.glob("LiberationSerif-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "Liberation Serif",
    "font.size": 10,
    "axes.edgecolor": GREY,
    "axes.labelcolor": INK,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "mathtext.fontset": "custom",
    "mathtext.rm": "Liberation Serif",
    "mathtext.it": "Liberation Serif:italic",
})

FIGURES = {}


def figure(name):
    def wrap(fn):
        FIGURES[name] = fn
        return fn
    return wrap


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=220, bbox_inches="tight", pad_inches=0.04, facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- diagram helpers

def canvas(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, text, w=1.6, h=0.6, fc=LIGHT, ec=BLUE, fs=10, bold=False, color=INK, round_=True):
    style = "round,pad=0.02,rounding_size=0.08" if round_ else "square,pad=0.0"
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=style, fc=fc, ec=ec, lw=1.1))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=color,
            fontweight="bold" if bold else "normal", wrap=True)
    return (x, y, w, h)


def oval(ax, x, y, text, w=1.5, h=0.75, fc=LIGHT, ec=BLUE, fs=10, dashed=False):
    ax.add_patch(Ellipse((x, y), w, h, fc=fc, ec=ec, lw=1.1, ls="--" if dashed else "-"))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=INK)


def arrow(ax, p1, p2, text=None, color=NAVY, lw=1.4, style="-|>", rad=0.0, ls="-", toff=(0, 0.13), fs=10,
          tcolor=None, shrink=0):
    a = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=13, color=color, lw=lw,
                        connectionstyle=f"arc3,rad={rad}", linestyle=ls, shrinkA=shrink, shrinkB=shrink)
    ax.add_patch(a)
    if text:
        mx, my = (p1[0] + p2[0]) / 2 + toff[0], (p1[1] + p2[1]) / 2 + toff[1]
        ax.text(mx, my, text, ha="center", va="center", fontsize=fs, color=tcolor or color,
                bbox=dict(fc="white", ec="none", pad=0.6))
    return a


def edge(b, side):
    x, y, w, h = b
    return {"l": (x - w / 2, y), "r": (x + w / 2, y), "t": (x, y + h / 2), "b": (x, y - h / 2)}[side]


# ---------------------------------------------------------------- Chapter R

@figure("r_slopes")
def r_slopes():
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    x = np.array([-1, 1])
    base = 0.85
    hi = base + 0.08 * 1 + 0.53 * x
    lo = base + 0.08 * -1 + 0.09 * x
    ax.plot(x, hi, color=NAVY, lw=2.2, marker="o", label="High autonomy (+1 SD): slope 0.31 + 0.22 = 0.53")
    ax.plot(x, lo, color=MID, lw=2.2, ls="--", marker="o", label="Low autonomy (−1 SD): slope 0.31 − 0.22 = 0.09")
    ax.set_xticks([-1, 1])
    ax.set_xticklabels(["Low training (−1 SD)", "High training (+1 SD)"])
    ax.set_ylabel("Predicted team performance")
    ax.set_yticks([])
    ax.legend(loc="upper left", fontsize=9)
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(0.3, 1.9)
    save(fig, "r_slopes")


# ---------------------------------------------------------------- Chapter 1

@figure("c1_constructs")
def c1_constructs():
    fig, ax = canvas(6.6, 2.6, (0, 10), (0, 4))
    ax.text(0.0, 3.25, "Theoretical\n(abstract) level", fontsize=9.5, color=GREY, va="center")
    ax.text(0.0, 0.85, "Empirical\n(measured) level", fontsize=9.5, color=GREY, va="center")
    ax.plot([0.1, 9.9], [2.05, 2.05], color=GREY, lw=0.6, ls=":")
    a = box(ax, 3.7, 3.25, "Construct A\nTraining quality", w=2.9, h=0.85)
    b = box(ax, 8.4, 3.25, "Construct B\nJob performance", w=2.9, h=0.85)
    c = box(ax, 3.7, 0.85, "Variable X\nTraining hours per year", w=2.9, h=0.85, fc="white")
    d = box(ax, 8.4, 0.85, "Variable Y\nSupervisor rating (1–7)", w=2.9, h=0.85, fc="white")
    arrow(ax, edge(a, "r"), edge(b, "l"), "proposition")
    arrow(ax, edge(c, "r"), edge(d, "l"), "hypothesis")
    arrow(ax, edge(a, "b"), edge(c, "t"), "operationalization", toff=(0, 0), fs=9, color=MID)
    arrow(ax, edge(b, "b"), edge(d, "t"), "operationalization", toff=(0, 0), fs=9, color=MID)
    save(fig, "c1_constructs")


# ---------------------------------------------------------------- Chapter 3

@figure("c3_targets")
def c3_targets():
    fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.35))
    rng = np.random.default_rng(4)
    cases = [
        ("Reliable, not valid", (0.55, 0.5), 0.09),
        ("Neither reliable nor valid", (0.0, 0.0), 0.5),
        ("Reliable and valid", (0.0, 0.0), 0.09),
    ]
    for ax, (t, centre, spread) in zip(axes, cases):
        for r, c in zip([1.0, 0.75, 0.5, 0.25], ["white", PALE, LIGHT, "#c7d4e3"]):
            ax.add_patch(Circle((0, 0), r, fc=c, ec=GREY, lw=0.7))
        if t.startswith("Neither"):
            pts = rng.uniform(-0.8, 0.8, (8, 2))
        else:
            pts = rng.normal(centre, spread, (8, 2))
        ax.plot(pts[:, 0], pts[:, 1], "o", color=RED, ms=5, mec="white", mew=0.6)
        ax.set_xlim(-1.05, 1.05)
        ax.set_ylim(-1.05, 1.05)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(t, fontsize=9.8)
    save(fig, "c3_targets")


@figure("c3_mediation")
def c3_mediation():
    fig, ax = canvas(6.6, 3.0, (0, 10), (0, 4.6))
    ax.text(0.1, 4.35, "(1) Total effect", fontsize=10, color=NAVY, fontweight="bold")
    x1 = box(ax, 2.0, 3.6, "X\nsocial support", w=2.0, h=0.75)
    y1 = box(ax, 8.0, 3.6, "Y\nwell-being", w=2.0, h=0.75)
    arrow(ax, edge(x1, "r"), edge(y1, "l"), "c = 0.50", fs=10)
    ax.text(0.1, 2.35, "(2) With the mediator", fontsize=10, color=NAVY, fontweight="bold")
    x2 = box(ax, 2.0, 0.6, "X\nsocial support", w=2.0, h=0.75)
    m = box(ax, 5.0, 1.95, "M\nhopefulness", w=2.0, h=0.75, fc=NAVY, color="white")
    y2 = box(ax, 8.0, 0.6, "Y\nwell-being", w=2.0, h=0.75)
    arrow(ax, edge(x2, "t"), edge(m, "l"), "a = 0.55", toff=(-0.35, 0.12))
    arrow(ax, edge(m, "r"), edge(y2, "t"), "b = 0.40", toff=(0.35, 0.12))
    arrow(ax, edge(x2, "r"), edge(y2, "l"), "c′ = 0.28 (direct)", fs=10)
    ax.text(5.0, 2.85, "indirect = a × b = 0.22;   c = c′ + a × b = 0.28 + 0.22 = 0.50", ha="center",
            fontsize=9.5, color=RED)
    save(fig, "c3_mediation")


@figure("c3_bootstrap")
def c3_bootstrap():
    rng = np.random.default_rng(7)
    a = rng.normal(0.55, 0.08, 5000)
    b = rng.normal(0.40, 0.09, 5000)
    ab = a * b
    lo, hi = np.percentile(ab, [2.5, 97.5])
    fig, ax = plt.subplots(figsize=(6.4, 2.4))
    ax.hist(ab, bins=60, color=LIGHT, edgecolor=MID, lw=0.4)
    ax.axvline(lo, color=NAVY, ls="--", lw=1.3)
    ax.axvline(hi, color=NAVY, ls="--", lw=1.3)
    ax.axvline(0, color=RED, lw=1.5)
    ymax = ax.get_ylim()[1]
    ax.text(0.005, ymax * 0.82, "zero", color=RED, fontsize=9.5)
    ax.annotate("", (lo, ymax * 0.93), (hi, ymax * 0.93),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.2))
    ax.text((lo + hi) / 2, ymax * 0.98, f"95% bootstrap CI [{lo:.2f}, {hi:.2f}] excludes zero → mediation",
            ha="center", fontsize=9.5, color=NAVY, va="bottom")
    ax.set_xlabel("Indirect effect a × b in each of 5,000 resamples (illustrative)")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-0.05, 0.45)
    save(fig, "c3_bootstrap")


@figure("c3_interaction")
def c3_interaction():
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    x = np.array([-1, 1])
    men = 5.0 + 0.25 * x
    women = 5.28 + 0.60 * x
    ax.plot(x, women, color=NAVY, lw=2.2, marker="o", label="Women: slope 0.25 + 0.35 = 0.60")
    ax.plot(x, men, color=MID, lw=2.2, ls="--", marker="o", label="Men (reference): slope 0.25")
    ax.annotate("rise 1.20", (1.02, 5.88), (1.08, 5.55), fontsize=9, color=NAVY)
    ax.annotate("rise 0.50", (1.02, 5.25), (1.08, 4.95), fontsize=9, color=MID)
    ax.set_xticks([-1, 1])
    ax.set_xticklabels(["Low unhelpful support (−1 SD)", "High unhelpful support (+1 SD)"])
    ax.set_ylabel("Predicted depression")
    ax.set_xlim(-1.3, 1.45)
    ax.set_ylim(4.4, 6.2)
    ax.legend(loc="upper left", fontsize=9)
    save(fig, "c3_interaction")


# ---------------------------------------------------------------- Chapter 4

@figure("c4_sem")
def c4_sem():
    fig, ax = canvas(6.6, 2.7, (0, 10), (0, 3.8))
    for (cx, name, items, lam) in [(2.4, "Self-esteem\n(ξ, latent)", ["x1", "x2", "x3"], [".80", ".75", ".70"]),
                                   (7.6, "Performance\n(η, latent)", ["y1", "y2", "y3"], [".85", ".72", ".78"])]:
        oval(ax, cx, 2.75, name, w=2.3, h=1.0)
        for i, (it, l) in enumerate(zip(items, lam)):
            bx = cx - 1.5 + i * 1.5
            b = box(ax, bx, 0.95, it, w=0.8, h=0.5, fc="white", round_=False)
            arrow(ax, (cx + (bx - cx) * 0.25, 2.27), edge(b, "t"))
            ax.text(bx + (0.32 if bx >= cx else -0.32), 1.45, l, ha="center", fontsize=9, color=NAVY)
            ax.add_patch(Circle((bx, 0.2), 0.17, fc=PALE, ec=GREY, lw=0.8))
            ax.text(bx, 0.2, "e", ha="center", va="center", fontsize=8.5, color=GREY)
            arrow(ax, (bx, 0.37), edge(b, "b"), color=GREY, lw=0.9)
    arrow(ax, (3.6, 2.75), (6.4, 2.75), "structural path γ", fs=9.5, color=RED, tcolor=RED)
    ax.text(5.0, 3.6, "Ovals = latent constructs · Rectangles = observed items · numbers = loadings λ · e = error",
            ha="center", fontsize=9, color=GREY)
    save(fig, "c4_sem")


@figure("c4_efa_cfa")
def c4_efa_cfa():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.5))
    for ax, title, cfa in zip(axes, ["EFA: every item may load on every factor",
                                     "CFA: each item loads only where theory says"], [False, True]):
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 3.4)
        ax.axis("off")
        ax.set_title(title, fontsize=9.8)
        fx = [1.8, 4.2]
        for f, x in enumerate(fx):
            oval(ax, x, 2.6, f"F{f + 1}", w=1.3, h=0.7)
        items = [0.5 + i * 1.0 for i in range(6)]
        for i, ix in enumerate(items):
            box(ax, ix, 0.6, f"i{i + 1}", w=0.7, h=0.45, fc="white", round_=False)
            for f, x in enumerate(fx):
                own = (i < 3 and f == 0) or (i >= 3 and f == 1)
                if cfa and not own:
                    continue
                ax.add_patch(FancyArrowPatch((x, 2.25), (ix, 0.83), arrowstyle="-|>", mutation_scale=8,
                                             color=NAVY if own else "#9fb3c8", lw=1.3 if own else 0.7))
        if cfa:
            ax.add_patch(FancyArrowPatch((2.4, 2.95), (3.6, 2.95), arrowstyle="<|-|>", mutation_scale=8,
                                         color=RED, lw=1.1, connectionstyle="arc3,rad=-0.4"))
            ax.text(3.0, 3.3, "factors may correlate", ha="center", fontsize=8.5, color=RED)
    save(fig, "c4_efa_cfa")


# ---------------------------------------------------------------- Chapter 5

@figure("c5_classic")
def c5_classic():
    fig, ax = canvas(6.6, 2.2, (0, 10.4), (0, 3.2))
    box(ax, 0.9, 1.6, "Random\nassignment", w=1.5, h=0.9, fc=NAVY, color="white")
    for y, name, x_txt in [(2.5, "Experimental group", "Treatment X\n(training)"), (0.7, "Control group", "No treatment")]:
        ax.text(2.0, y + 0.42, name, fontsize=9.5, color=NAVY, fontweight="bold")
        p = box(ax, 3.0, y, "Pretest O₁", w=1.6, h=0.55, fc="white")
        t = box(ax, 5.3, y, x_txt, w=1.9, h=0.62 if "\n" in x_txt else 0.55,
                fc=LIGHT if "Treat" in x_txt else PALE)
        q = box(ax, 7.6, y, "Posttest O₂", w=1.6, h=0.55, fc="white")
        arrow(ax, (1.66, 1.6), edge(p, "l"), lw=1.0)
        arrow(ax, edge(p, "r"), edge(t, "l"), lw=1.0)
        arrow(ax, edge(t, "r"), edge(q, "l"), lw=1.0)
    ax.text(9.3, 1.6, "Effect =\n(O₂ − O₁)exp\n− (O₂ − O₁)ctrl", ha="center", va="center", fontsize=9.5, color=RED)
    save(fig, "c5_classic")


# ---------------------------------------------------------------- Chapter 6

@figure("c6_within")
def c6_within():
    rng = np.random.default_rng(1)
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    colors = [NAVY, MID, GREEN, "#8a5a00"]
    xs_all, ys_all = [], []
    for k, (x0, a) in enumerate([(1, 1.0), (3, 2.2), (5, 3.4), (7, 4.6)]):
        x = x0 + rng.uniform(0, 1.6, 8)
        y = a + 0.3 * (x - x0) + rng.normal(0, 0.08, 8)
        xs_all += list(x)
        ys_all += list(y)
        ax.scatter(x, y, s=16, color=colors[k])
        xx = np.array([x0, x0 + 1.6])
        ax.plot(xx, a + 0.3 * (xx - x0), color=colors[k], lw=1.6)
        ax.text(x0 + 0.1, a + 0.75, f"Country {k + 1}", fontsize=8.5, color=colors[k])
    p = np.polyfit(xs_all, ys_all, 1)
    xx = np.array([0.6, 9])
    ax.plot(xx, np.polyval(p, xx), color=RED, lw=1.8, ls="--")
    ax.text(5.0, 1.55, f"pooled OLS (dashed): slope ≈ {p[0]:.2f}", color=RED, fontsize=9)
    ax.text(5.0, 1.15, "fixed effects (solid): within-country slope = 0.30", color=NAVY, fontsize=9)
    ax.set_xlabel("ln(trade)  (illustrative)")
    ax.set_ylabel("ln(GDP per capita)")
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "c6_within")


# ---------------------------------------------------------------- Chapter 7

@figure("c7_iv")
def c7_iv():
    fig, ax = canvas(6.6, 2.3, (0, 10.4), (0, 3.3))
    z = box(ax, 1.2, 0.8, "Z (instrument)\nfirst child is a boy", w=2.2, h=0.85, fc=NAVY, color="white", fs=9.5)
    x = box(ax, 5.0, 0.8, "X\nfamily CEO", w=2.0, h=0.85)
    y = box(ax, 8.9, 0.8, "Y\nperformance", w=2.0, h=0.85)
    u = box(ax, 7.0, 2.7, "U (unobserved)", w=2.2, h=0.55, fc="white", ec=RED, color=RED)
    arrow(ax, edge(z, "r"), edge(x, "l"), "relevance:\nZ moves X", fs=9, toff=(0, 0.38), color=GREEN, tcolor=GREEN)
    arrow(ax, edge(x, "r"), edge(y, "l"))
    arrow(ax, (6.3, 2.45), edge(x, "t"), color=RED, ls="--")
    arrow(ax, (7.7, 2.45), edge(y, "t"), color=RED, ls="--")
    arrow(ax, (1.2, 0.37), (8.9, 0.37), color=GREY, ls=":", rad=0.25)
    ax.plot([4.85, 5.25], [-0.75, -0.45], color=RED, lw=1.8)
    ax.plot([4.85, 5.25], [-0.45, -0.75], color=RED, lw=1.8)
    ax.text(5.05, -1.2, "exclusion: no path from Z to Y except through X (and Z unrelated to U)", ha="center",
            fontsize=9, color=GREY)
    ax.set_ylim(-1.45, 3.3)
    save(fig, "c7_iv")


# ---------------------------------------------------------------- Chapter 8

@figure("c8_did")
def c8_did():
    fig, ax = plt.subplots(figsize=(5.8, 3.0))
    t = [0, 1]
    ctrl = [4.0, 4.6]
    treat = [5.0, 6.6]
    cf = [5.0, 5.6]
    ax.plot(t, ctrl, "o-", color=MID, lw=2, label="Control group")
    ax.plot(t, treat, "o-", color=NAVY, lw=2, label="Treated group")
    ax.plot(t, cf, "o--", color=GREY, lw=1.6, label="Counterfactual (parallel to control)")
    ax.annotate("", (1.04, 6.6), (1.04, 5.6), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.5))
    ax.text(1.07, 6.1, "treatment effect\nΔΔY = β₃", color=RED, fontsize=9.5, va="center")
    ax.annotate("", (-0.04, 5.0), (-0.04, 4.0), arrowprops=dict(arrowstyle="<->", color=GREY, lw=1))
    ax.text(-0.07, 4.5, "β₁", color=GREY, fontsize=9.5, ha="right", va="center")
    ax.text(0.5, 3.8, "common change β₂", color=MID, fontsize=9, ha="center")
    ax.axvline(0.5, color=GREY, lw=0.6, ls=":")
    ax.text(0.5, 6.85, "intervention", fontsize=9, color=GREY, ha="center")
    ax.set_xticks(t)
    ax.set_xticklabels(["Before (t₁)", "After (t₂)"])
    ax.set_xlim(-0.35, 1.45)
    ax.set_ylim(3.6, 7.0)
    ax.set_ylabel("Outcome Y")
    ax.set_yticks([])
    ax.legend(loc="upper left", fontsize=8.8)
    save(fig, "c8_did")


@figure("c8_eventplot")
def c8_eventplot():
    k = np.arange(-5, 7)
    b = np.array([0.06, -0.07, 0.05, -0.04, 0.0, 0.25, 0.45, 0.6, 0.72, 0.8, 0.86, 0.9])
    se = np.array([0.12, 0.11, 0.1, 0.1, 0.0, 0.1, 0.11, 0.12, 0.13, 0.14, 0.15, 0.16])
    fig, ax = plt.subplots(figsize=(6.2, 2.7))
    ax.fill_between(k, b - 1.96 * se, b + 1.96 * se, color=LIGHT)
    ax.plot(k, b, "o-", color=NAVY, lw=1.6)
    ax.axhline(0, color=GREY, lw=0.9)
    ax.axvline(-0.5, color=RED, lw=1, ls="--")
    ax.text(-3, 1.02, "leads: ≈ 0\n(parallel trends plausible)", ha="center", fontsize=9, color=BLUE)
    ax.text(3.2, 1.25, "lags: effect appears and grows", ha="center", fontsize=9, color=NAVY)
    ax.annotate("reference year −1\n(set to 0)", (-1, 0), (-1.4, -0.75), fontsize=8.5, color=GREY, ha="center",
                arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xticks(k)
    ax.set_xticklabels([("≤−5" if v == -5 else ("≥6" if v == 6 else str(v))) for v in k])
    ax.set_xlabel("Years relative to the event (illustrative)")
    ax.set_ylabel("Coefficient, 95% CI")
    ax.set_ylim(-1.0, 1.5)
    save(fig, "c8_eventplot")


# ---------------------------------------------------------------- Chapter 9

@figure("c9_sharp_fuzzy")
def c9_sharp_fuzzy():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.3), sharey=True)
    x = np.linspace(-1, 1, 400)
    axes[0].plot(x[x < 0], np.zeros((x < 0).sum()), color=NAVY, lw=2.2)
    axes[0].plot(x[x >= 0], np.ones((x >= 0).sum()), color=NAVY, lw=2.2)
    axes[0].set_title("Sharp RDD: treatment jumps 0 → 1")
    p = np.where(x < 0, 0.1 + 0.1 * (x + 1), 0.65 + 0.15 * x)
    axes[1].plot(x[x < 0], p[x < 0], color=MID, lw=2.2)
    axes[1].plot(x[x >= 0], p[x >= 0], color=MID, lw=2.2)
    axes[1].set_title("Fuzzy RDD: probability jumps")
    axes[1].annotate("", (0.03, 0.65), (0.03, 0.2), arrowprops=dict(arrowstyle="<->", color=RED))
    axes[1].text(0.07, 0.42, "jump in\nP(treated)", color=RED, fontsize=9)
    for ax in axes:
        ax.axvline(0, color=GREY, ls=":", lw=1)
        ax.set_xlabel("Running variable (cutoff = 0)")
        ax.set_xticks([0])
    axes[0].set_ylabel("P(treated)")
    axes[0].set_yticks([0, 0.5, 1])
    save(fig, "c9_sharp_fuzzy")


@figure("c9_rdplot")
def c9_rdplot():
    rng = np.random.default_rng(2)
    fig, ax = plt.subplots(figsize=(5.8, 2.8))
    edges = np.linspace(-1, 1, 41)
    mids = (edges[:-1] + edges[1:]) / 2
    y = 0.4 + 0.25 * mids + 0.12 * (mids >= 0) + rng.normal(0, 0.025, mids.size)
    ax.scatter(mids, y, s=14, color=GREY)
    for side in (mids < 0, mids >= 0):
        p = np.polyfit(mids[side], y[side], 1)
        xx = np.linspace(mids[side].min(), 0 if side[0] else mids[side].max(), 50)
        xx = np.linspace(-1, 0, 50) if side[0] else np.linspace(0, 1, 50)
        ax.plot(xx, np.polyval(p, xx), color=NAVY, lw=2)
    ax.axvline(0, color=RED, ls="--", lw=1)
    ax.annotate("", (0.02, 0.52), (0.02, 0.40), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4))
    ax.text(0.06, 0.45, "jump ≈ 0.12\n= RD estimate", color=RED, fontsize=9)
    ax.set_xlabel("Running variable (e.g. vote share − 50%)")
    ax.set_ylabel("Outcome (bin averages)")
    ax.set_yticks([])
    save(fig, "c9_rdplot")


# ---------------------------------------------------------------- Chapter 10

@figure("c10_timeline")
def c10_timeline():
    fig, ax = canvas(6.6, 1.5, (0, 10), (0, 2))
    ax.plot([0.2, 9.8], [0.9, 0.9], color=INK, lw=1.2)
    segs = [(0.5, 5.2, "Estimation window (L₁)\nestimate normal returns", LIGHT),
            (5.2, 7.0, "Event window\n(around day 0)", NAVY),
            (7.0, 9.5, "Post-event window", PALE)]
    for a, b, t, c in segs:
        ax.add_patch(Rectangle((a, 0.7), b - a, 0.4, fc=c, ec=BLUE, lw=0.8))
        ax.text((a + b) / 2, 1.5, t, ha="center", va="center", fontsize=9, color=NAVY)
    for x, t in [(0.5, "T₀"), (5.2, "T₁"), (7.0, "T₂"), (9.5, "T₃")]:
        ax.text(x, 0.4, t, ha="center", fontsize=9.5)
    ax.plot([6.1, 6.1], [0.6, 1.2], color=RED, lw=2)
    ax.text(6.1, 0.4, "day 0", ha="center", fontsize=9.5, color=RED)
    save(fig, "c10_timeline")


if __name__ == "__main__":
    for name, fn in FIGURES.items():
        fn()
    print(f"Wrote {len(FIGURES)} figures to {OUT}")
