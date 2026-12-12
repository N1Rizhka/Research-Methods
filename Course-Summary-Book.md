---
title: "Research Methods Course Summary Book"
subtitle: "Exam-focused printable guide for Nini — Tongji SEM"
course: "Research Methods in Management (Dr. Shouming Chen)"
branch: "Final-Research-Paper"
---

# Research Methods Course Summary Book

**For:** Nini · Tongji SEM · Research Methods in Management  
**Exam format:** 4 essay questions × 25 points (final paper).  
**How to use this revision:** Start with **Part A** (exam-critical). Use **Part B** for other methods. On exam night, start from the **last page cheatsheet**.

**Rule:** Ideas come from syllabus, lecture PDFs, assignment slides, and the reading archive. Where materials are thin, the book says so. Do not invent paper results you were not given.

---

## Exam map (from the visible final paper)

| Q | What the paper asks | Go to |
|---|---|---|
| 1 | Baron & Kenny mediation + Sobel + bootstrapping | **A1** |
| 2 | Differences between EFA and CFA | **A2** |
| 3 | Write a Results section (ESG / geopolitical tension MNEs; image cuts off) | **A3** |
| 4 | Not fully visible in the photo | Use cheatsheet + Part B as needed |

Professor also expects you to **evaluate model results** (read tables, say if hypotheses are supported). That skill is in **A3**.

---

# PART A — Exam-critical chapters

---

# A1. Mediation testing: Baron & Kenny, Sobel, bootstrapping

*Source: Session 3 slides (`PPT3.pdf`). This matches Question 1 almost word for word.*

## A1.1 The story in one minute

A simple question is: “Does X predict Y?”  
Mediation asks a deeper question: **how / why** does X affect Y?

You propose a middle variable **Me** (the mediator):

X → Me → Y

Example from class: social support → **hopefulness** → well-being in adolescents.

Without a causal story and timing (X first, then Me, then Y), the three regressions are only regressions — not a strong mediation claim.

## A1.2 Baron & Kenny (1986): the three-equation method

Write three regressions (Judd & Kenny / Baron & Kenny style in the slides):

1. **Total effect of X on Y**  
   \(Y = i_1 + cX + e_1\)  
   Path **c**: X should significantly predict Y. (Slides say: only test mediation if this link exists; otherwise there is “no relationship to mediate.”)

2. **Effect of X on the mediator**  
   \(Me = i_2 + aX + e_2\)  
   Path **a**: X should significantly predict Me.

3. **Y on X and Me together**  
   \(Y = i_3 + c'X + b\,Me + e_3\)  
   Path **b**: Me should significantly predict Y.  
   Path **c'**: the direct X→Y link should become **smaller / less significant** than path **c**.

**What “mediation present” means in Baron & Kenny steps**

- a is significant  
- b is significant  
- c' is weaker than c (partial mediation) or becomes non-significant (often called full mediation in this older language)

**Important assumption in the slides:** the outcome should not be treated as predicting the mediator in this logic (direction matters).

### Mini answer skeleton for Q1 (Baron & Kenny part)

“To test mediation with Baron & Kenny (1986), I estimate three regressions. First, regress Y on X to get path c. Second, regress the mediator on X to get path a. Third, regress Y on both X and the mediator to get paths b and c′. Mediation is supported when a and b are significant and c′ is reduced relative to c.”

<div class="rev">

**Revision box — Baron & Kenny**

- Mediator answers *how/why*.
- Need paths **a**, **b**, and a reduced **c′** vs **c**.
- Three equations; timing/causal logic matters.
- Older rule in slides: start only if X→Y (c) is significant.

</div>

## A1.3 Sobel’s test — what it adds

Baron & Kenny steps show a *pattern*. They do not directly give one clean p-value for the **indirect effect** \(a \times b\).

**Sobel’s test** checks whether the X→Y relation is **significantly reduced** after the mediator enters — in other words, whether the mediation / indirect effect is statistically significant.

Slides’ points:

- Sobel is often seen as **more accurate than only looking at the three steps**.
- Key assumption: **normality** of the sampling distribution of the indirect effect.
- **Low statistical power**, especially for small samples / small effects.
- Rule of thumb cited (MacKinnon et al., 2002): rough n needed ≈ 1000 (small effect), 100 (medium), 50 (large).

### Mini answer skeleton (Sobel)

“Sobel’s test evaluates whether the indirect effect is significant — that is, whether including the mediator significantly reduces the X–Y link. It assumes normality and can have low power in small samples.”

## A1.4 Bootstrapping (Preacher & Hayes, 2004) — what it adds

Bootstrapping repeatedly **resamples the data with replacement** many times (hundreds/thousands). Each resample computes the indirect effect. That builds an **empirical sampling distribution**.

Why slides prefer it over Sobel:

- **Higher power**
- Does not rely on the same normality assumption in the same way
- Gives a **point estimate** and a **confidence interval** for the indirect effect

**Decision rule in the slides:** if **zero is not inside** the bootstrap confidence interval, the mediation effect is significant.

(Hayes tools in SPSS are mentioned in class as a practical way to get these CIs.)

### Mini answer skeleton (bootstrap)

“Bootstrapping resamples the data many times to build a confidence interval for the indirect effect. If 0 is outside that CI, mediation is significant. It usually has more power than Sobel and is widely used today.”

## A1.5 One exam paragraph that combines all three

Use this structure in the answer booklet:

1. Define mediation (X→Me→Y; how/why).  
2. Baron & Kenny three steps (a, b, c, c′).  
3. Limit of steps alone → need a test of the indirect effect.  
4. Sobel: tests significance of reduction / indirect effect; normality; power issue.  
5. Bootstrap: resample; CI; if 0 ∉ CI → significant; usually better power.

<div class="rev">

**Revision box — Sobel vs bootstrap**

- Both test whether mediation (indirect effect) is significant.
- Sobel = normal-theory test; weaker in small samples.
- Bootstrap = resample → CI; prefer when 0 is outside CI.
- Report: indirect effect size + CI (or Sobel z/p) + whether H_mediation is supported.

</div>

---

# A2. EFA vs CFA

*Source: Session 4 SEM slides (`PPT4.pdf`). This matches Question 2.*

## A2.1 The story

Factor analysis asks: “Do many survey items really measure a smaller number of latent ideas?”

Two moods:

- **EFA (exploratory):** you are still searching. You let the data suggest how items group.  
- **CFA (confirmatory):** you already have a theory (or strong prior evidence). You **pre-specify** the structure and test whether the data fit it.

## A2.2 Clear differences (exam table)

| Point | EFA | CFA |
|---|---|---|
| Purpose | Search for structure; data reduction | Test a hypothesized measurement structure |
| Constraints | Few a priori constraints; “takes what the data give you” | Strong a priori constraints from theory/prior research |
| You specify in advance? | Usually not the exact loading pattern | Yes: number of factors; which items load on which factor; often whether factors correlate |
| Typical use stage | Early scale development / exploration | Measurement model before SEM; construct validation when theory is clear |
| Fit testing | More descriptive / exploratory extraction | Overall model fit (χ², CFI, RMSEA, etc.) + loading tests |
| Role in SEM | Not the SEM measurement default | CFA **is** the measurement part of SEM |

## A2.3 CFA process (enough detail to sound trained)

From the slides, CFA when theory is strong:

- Specify relations a priori (number of factors; free vs fixed loadings).  
- Observed items load on latents; errors are leftovers.  
- Estimate (often ML); judge **overall fit** and **individual loadings**.  
- Identification needs enough information (e.g., one-factor often needs ≥3 indicators and a scaling constraint).

Fit reminders from class:

- χ²: ideally non-significant (hard with large N)  
- CFI: >.90 good; .95 great  
- RMSEA: <.08 good; <.05 better  

If fit is bad: report and stop, or carefully modify (Lagrange / Wald) — SEM is still a **confirmatory** approach first.

## A2.4 One exam paragraph

“EFA explores how items group without forcing a preset structure. CFA tests whether data match a theory-based structure you specify in advance (which items load on which factors). CFA is used when theory or prior evidence is strong and is the measurement model inside SEM. EFA is better early, when you are still discovering structure.”

<div class="rev">

**Revision box — EFA vs CFA**

- EFA = discover structure.
- CFA = confirm hypothesized structure.
- CFA needs theory + fit indices + significant loadings.
- In SEM: measurement model ≈ CFA; structural model = paths among latents.
- SEM/CFA ≠ automatic proof of causation.

</div>

---

# A3. Writing Results & reading tables (exam skill)

*Question 3 on the visible paper asks you to write a Results section for an ESG / geopolitical-tension MNE study. The photo cuts off before full tables. Even so, the professor wants you to know **how to read model results** and write a clean Results narrative.*

## A3.1 What Question 3 gives you (from the visible text)

Paper theme: **ESG as a nonmarket strategy under geopolitical tension** (MNE subsidiaries).

- **H1 (main effect):** When media-reported interstate tension between home and host rises, the foreign MNE’s host-country subsidiary **enhances ESG performance**.  
- **H2 (strengthening moderator):** If home and host have a **history of conflict**, the tension→ESG link is **even stronger**.  
- **H3 (weakening moderator):** If home and host are **already in interstate conflict**, the tension→ESG link **diminishes**.  
- **Data (start of sample text):** main source **Refinitiv Eikon** (organizational, financial, ESG) for publicly traded firms — text continues off-screen.

You may get more sample details and regression tables on the real screen. Use the method below on whatever table you see.

## A3.2 How to read a results table (left → right)

Most management regression tables look like this story:

1. **Dependent variable** (column title or table note): what is being explained (here: ESG performance).  
2. **Rows = predictors:** main X, moderators, interactions, controls.  
3. **Coefficient (β or b):** direction and size of the association.  
   - Positive + : X up → Y up  
   - Negative − : X up → Y down  
4. **Standard error (SE)** often in parentheses under the coefficient.  
5. **t (or z) ≈ coefficient / SE.** Large |t| → more evidence against zero.  
6. **p-value / stars:** conventional stars in many papers:  
   - \* p < .05  
   - \*\* p < .01  
   - \*\*\* p < .001  
   (Always check the table note; some papers also mark † p < .10.)  
7. **R² / Adj. R² / Within R²:** share of variance explained (panel models may show within R²).  
8. **N (or firm-years):** sample size used in that model.  
9. **Fixed effects / clustering notes:** e.g., firm FE, year FE, host-country FE; SE clustered by firm. These tell you what is held constant and how inference is adjusted.  
10. **Model columns:** Model 1 controls only; Model 2 adds X; Model 3 adds interaction; etc. Compare across columns.

### Supported vs not supported

Match the **sign** and **significance** to the hypothesis wording:

- H says “positive / enhance” → need significant **positive** coefficient on the key term.  
- H says “diminish / weaken” for a moderation → usually a significant interaction with the **opposite** sign of the main effect (or a pattern that shows a smaller simple slope).  
- If coefficient has the wrong sign, or is insignificant → hypothesis **not supported** (say that plainly).  
- “Marginally significant” only if the paper’s note allows p < .10 — do not invent a softer standard.

## A3.3 Special rows you must recognize

**Main effect (H1-type):** look at the coefficient on *media-reported interstate tension*.

**Moderation / interaction (H2, H3-type):** look at the **product term** (Tension × History of conflict; Tension × Ongoing conflict).  
From Session 3 slides: enter predictors first, then the interaction; a significant interaction (and ΔR²) supports moderation; then describe the direction (enhancing vs buffering).

**Mediation table (if present in other questions):** report a, b, c, c′, plus Sobel or bootstrap CI for the indirect effect.

**SEM/CFA table:** loadings, factor correlations, and fit indices (CFI, RMSEA, χ²) — different from a regression “H supported” table, but same honesty rule: say what meets the cutoff.

## A3.4 Short template: one Results paragraph from a table

Copy this structure; fill brackets from the table in front of you:

> Table [X] reports regression results for [DV]. Model [k] includes [FE / controls]. The coefficient on [X] is [b] (SE = [.], [t/p or stars]). This [supports / does not support] H1, which predicted a [positive/negative] effect.  
> For H2, the interaction [X × Mod+] is [b_int] ([stars]). The sign indicates that [moderator] [strengthens/weakens] the main relationship, so H2 is [supported / not supported].  
> For H3, the interaction [X × Mod−] is [b_int] ([stars]), consistent with a [weaker/stronger] effect when [condition], so H3 is [supported / not supported].  
> The model explains [R²] of the variance (N = [ ]). [Any FE/cluster note in one short clause.]

## A3.5 Worked “exam style” Results draft for the visible ESG hypotheses

*Use only when the real table agrees. If the table disagrees, change “supported” to match the numbers — never force the story.*

**Sample / data sentence (from visible text, then extend with whatever the paper adds on screen):**  
The analyses use Refinitiv Eikon data on publicly traded firms’ organizational, financial, and ESG information. [Add N, years, subsidiary/host-country structure, and controls exactly as stated in the exam text/table notes.]

**Results narrative template filled for H1–H3 logic:**

> **Results.** Table X presents the models predicting host-country subsidiary ESG performance.  
>  
> Hypothesis 1 predicts that higher media-reported interstate tension is associated with higher subsidiary ESG. In the main specification, the coefficient on media-reported interstate tension is positive and statistically significant (b = ___, SE = ___, p ___ / stars ___). This pattern supports H1.  
>  
> Hypothesis 2 predicts a stronger tension–ESG link when home and host countries have a history of conflict. The interaction Tension × Conflict history is positive and significant (b = ___, stars ___), indicating an enhancing moderation. H2 is supported.  
>  
> Hypothesis 3 predicts a weaker tension–ESG link when home and host are already in interstate conflict. The interaction Tension × Ongoing conflict is negative and significant (b = ___, stars ___), consistent with a diminished effect. H3 is supported.  
>  
> Models include ___ fixed effects and ___ controls; standard errors are ___ (e.g., clustered by firm). N = ___; R² (or within R²) = ___. Overall, the estimates are consistent with ESG as a nonmarket response that rises with reported tension, more so under historical conflict, but less so when conflict is already ongoing.

If a hypothesis is insignificant in *your* table, replace the last sentence of that paragraph with: “The coefficient is insignificant (b = ___, p = ___), so H__ is not supported.”

## A3.6 Quick checklist before you hand in Question 3

- Named the DV and the table.  
- For each hypothesis: coefficient, direction, significance, supported/not.  
- Interactions interpreted as strengthen/weaken, not as a second main effect only.  
- Mentioned N, R², FE/SE notes if shown.  
- Did not invent numbers that are not on the page.

<div class="rev">

**Revision box — reading results**

- Sign + stars must match the hypothesis wording.
- Interaction row = moderation test.
- Wrong sign or no stars → not supported.
- Always report N, R², FE/SE notes briefly.
- Template: claim → coefficient → support verdict.

</div>

---

# PART B — Full course methods (compact)

*Keep these for Question 4 and for any follow-up “evaluate the model” prompts.*

---

# B1. Starting empirical research

*(Session 1, `PPTs 1.pdf`)*

Empirical work turns ideas into constructs, variables, and designs others can check. Quantitative methods are public and standardized; qualitative methods are open-ended and emergent; mixed methods combine both.

**Construct** = theoretical idea. **Variable** = measurable expression. Operational definition = how you measure it. Keep unit of analysis clear.

Variable roles: IV (cause), DV (effect), mediator (process), moderator (context), controls (rival causes). Types: categorical, ordinal, metric.

Propositions link concepts; hypotheses link measurable variables. Theory-testing papers start with theory; theory-building papers end with theory.

Common failures: vague RQ; weak measures; cross-section used for causal claims; common method bias; over-interpreting results.

<div class="rev">

**Revision — B1:** Construct≠variable; name IV/DV/Med/Mod; TT vs TB; design must match causal claims.

</div>

---

# B2. Theory and research design

*(Session 2, `PPT 2.pdf`)*

Science seeks explanation with logic + evidence. Popper: theories can be falsified, not proven forever.

**Whetten:** good theory states What / How / Why / Who-Where-When.  
**Sutton & Staw:** theory is not data, variable lists, diagrams alone, hypotheses alone, or literature reviews alone — theory is explanatory logic.  
**Weick:** theorizing is the ongoing process.  
**Davis:** interesting theories deny one taken-for-granted assumption.  
**Tihanyi:** move from merely interesting to important for organizations/society.

Design steps: purpose → define concepts → method → measures → sample → collect → analyze → report.

<div class="rev">

**Revision — B2:** What/How/Why/boundaries; interesting flip; important question.

</div>

---

# B3. Surveys, measurement, moderation (beyond mediation)

*(Session 3, `PPT3.pdf` — mediation is in A1)*

Surveys estimate population attitudes/behaviors with standardized questions. Weak for proving cause. Population → frame → sample. Probability sampling supports inference; non-probability is for pilots/hard-to-reach groups. Bigger n does not fix a bad frame or bad wording.

Reliability = consistency (e.g., Cronbach’s α; slides: .80+ acceptable). Validity = measuring the right construct. Observed = true + error (random vs systematic).

**Moderator** = when/for whom (interaction). Types: enhancing, buffering, antagonistic. Center continuous predictors; create product term; test ΔR²; plot slopes.

Ethics: consent, privacy, no harm, honest reporting, IRB when required.

<div class="rev">

**Revision — B3:** Frame>n; α/validity; moderator = interaction + product term.

</div>

---

# B4. SEM in brief

*(Session 4, `PPT4.pdf` — EFA/CFA detail in A2)*

SEM combines factor analysis + regression. Measurement model (CFA) + structural paths among latents. Fit compares sample covariances S to model-implied Σ(θ). Needs large N; confirmatory first; software does not create causation — design does.

<div class="rev">

**Revision — B4:** Measurement + structure; fit indices; large N; not automatic causation.

</div>

---

# B5. Experiments

*(Session 5, `PPT 5.pdf`)*

True experiment: random assignment, treatment vs control, pre/post. Quasi: limited randomization. Natural: world creates treatment. Naturalistic: researcher arranges field observation without full control.

Threats to internal validity: history, maturation, testing, instrumentation, regression, selection, attrition, diffusion, compensation, rivalry, demoralization; also Hawthorne, placebo, experimenter expectancy. External validity = generalizability. Strength: causal isolation. Weakness: artificiality.

<div class="rev">

**Revision — B5:** Random assignment is the gold standard for cause; know threat list.

</div>

---

# B6. Longitudinal / panel data

*(Session 6, `PPT6.pdf`)*

Panel = same units over time. Fixed effects use within-unit change and absorb time-invariant confounders when \(c_i\) correlates with X. Random effects assume no that correlation. Read tables: coefficient, SE, t, p, within R², rho, cluster notes. FE does not fix all endogeneity.

<div class="rev">

**Revision — B6:** FE vs RE; within variation; cluster SE.

</div>

---

# B7. Endogeneity and IV

*(Session 7, `PPT 7.pdf`)*

Endogeneity = corr(X, error) → biased OLS. Sources: omitted variables, simultaneity, measurement error. IV needs relevance (Z→X) and exclusion (Z affects Y only through X). 2SLS: predict X, then use predicted X in Y equation. Good instruments come from institutions/theory.

<div class="rev">

**Revision — B7:** Omitted/simultaneity/measurement error; Z relevance + exclusion; 2SLS.

</div>

---

# B8. Difference-in-differences

*(Session 8, `PPT 8.pdf`)*

DiD ≈ (Treat_after − Treat_before) − (Control_after − Control_before). Key assumption: **parallel trends**. Check pre-trends with leads. Often estimated with two-way fixed effects / event-time dummies.

<div class="rev">

**Revision — B8:** Parallel trends; ΔΔ; event-study leads/lags.

</div>

---

# B9. Regression discontinuity

*(Session 9, `PPT 9.pdf`)*

Treatment jumps at a cutoff; units just above/below are quasi-comparable. Test covariate balance; effect is local to the threshold. Example logic: close-call shareholder votes.

<div class="rev">

**Revision — B9:** Cutoff jump; local effect; balance checks.

</div>

---

# B10. Event studies

*(Session 10, `PPT 10.pdf`)*

Abnormal return = actual − expected return. Estimate expected returns before the event (often market model). Aggregate to CAR; test vs zero. Clean timing and few confounders help interpretation.

<div class="rev">

**Revision — B10:** AR/CAR; estimation vs event window.

</div>

---

# B11. Qualitative methods & grounded theory

*(Session 11, `PPT 11.pdf`)*

Thick description in real settings; answers why/how when little is known. Grounded theory: theoretical sampling, iterative coding, constant comparison, memos, saturation.

<div class="rev">

**Revision — B11:** Interpretive rigor via systematic coding, not “just stories.”

</div>

---

# B12. Case study research

*(Session 12, `PPT 12.pdf`)*

Yin: contemporary phenomenon in real context; blurred boundaries; multiple sources. Best for how/why without control of events. Quality: construct/internal/external validity + reliability via protocol, triangulation, chain of evidence, case database. Analytic — not statistical — generalization.

<div class="rev">

**Revision — B12:** Multiple sources + chain of evidence; analytic generalization.

</div>

---

# B13. LLM-based methods

*(Session 13, `PPT 13.pdf`)*

Promptable pretrained text models for coding, sentiment, topics, synthesis. Report model/version, prompts, sample, human checks, agreement metrics, limits/ethics.

<div class="rev">

**Revision — B13:** Useful + accountable: transparency and validation required.

</div>

---

# B14. Assignments & proposal logic

Reading summary: RQ, contributions, why top journal, strengths, what makes good theory.  
Proposal: lit → theory → hypotheses → sample/measures → analysis plan. No real data collection required for the course proposal exercise.

---

# B15. Assigned papers map

Archive `Papers to read this semester` pairs with sessions (Wellman multimethod; theory set Whetten–Tihanyi; Li & Tang hubris; Li/Yi/Cui internationalization; Jia AI experiment; Chatterjee & Hambrick narcissism; Jeong leadership; Bai & Ru carbon trading; Flammer RDD; Martin privacy; Bednar & Brown ghosts; Su et al. distinctiveness; Yang et al. geopolitical supply chains).  
**Text-extract weak (likely scans):** Whetten 2.1 and Davis 2.5 — content still taught in `PPT 2.pdf`.

---

<div class="page-break"></div>

# Cheatsheet + TOC (print last / open first)

*Section titles match this book. Prioritize A1–A3 for the visible exam questions.*

| Sec | Topic | Exam use | Must-remember |
|---|---|---|---|
| **A1** | Mediation: Baron & Kenny + Sobel + bootstrap | **Q1** | 3 regressions (c, a, b/c′); Sobel tests indirect effect (normality, low power); bootstrap CI, significant if 0∉CI |
| **A2** | EFA vs CFA | **Q2** | EFA explores; CFA confirms preset loadings/factors; CFA = SEM measurement; check fit (CFI/RMSEA) |
| **A3** | Results writing + table reading | **Q3 + evaluate models** | Sign+stars vs H; interaction=moderation; N/R²/FE/SE; template: b → verdict supported/not |
| B1 | Empirical basics | vocab | Construct/variable; IV/DV/Med/Mod |
| B2 | Theory | essays | What/How/Why/boundaries; not data/lists/diagrams |
| B3 | Survey + moderation | methods | Frame>n; α/validity; product term |
| B4 | SEM | methods | Measurement+structure; not automatic cause |
| B5 | Experiments | methods | Random assignment; validity threats |
| B6 | Panels | tables | FE vs RE; within R²; cluster SE |
| B7 | Endogeneity/IV | methods | Omitted/simultaneity/ME; relevance+exclusion |
| B8 | DiD | methods | Parallel trends; ΔΔ |
| B9 | RDD | methods | Cutoff; local effect |
| B10 | Event study | methods | AR/CAR; clean window |
| B11 | Qualitative/GT | methods | Coding; saturation |
| B12 | Case study | methods | Triangulation; chain of evidence |
| B13 | LLMs | methods | Prompts + human validation |
| B14–B15 | Assignments / readings | context | Proposal plan; paper–session map |

**Q1 ultra-short:** Baron&Kenny steps → Sobel (normal z-test of indirect effect) → Bootstrap (resample CI; 0∉CI ⇒ significant).  
**Q2 ultra-short:** EFA discovers structure; CFA tests theory-based structure with fit indices.  
**Q3 ultra-short:** For each H: state predicted sign → read coefficient & stars → say supported/not → mention N, R², FE.  
**Causal toolkit:** Experiment → RDD → IV → DiD → FE panel → OLS association.

*End of course summary book.*
