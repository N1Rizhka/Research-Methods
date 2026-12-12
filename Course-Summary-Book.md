---
title: "Research Methods Course Summary Book"
subtitle: "Full-course printable guide for Nini — Tongji SEM"
course: "Research Methods in Management (Dr. Shouming Chen)"
branch: "Final-Research-Paper"
---

# Research Methods Course Summary Book

**For:** Nini · Tongji SEM · Research Methods in Management  
**Purpose:** One printable book with **equal essay depth for every lecture week**. Each chapter is written so you can answer a ~25-point essay on that topic.

**How to use**
1. Study one chapter per week/topic.  
2. Use the **Skill chapter (S)** whenever a question asks you to read tables or write Results.  
3. On exam night, start from the **last-page cheatsheet / TOC**.

**About the sample exam photo:** It only shows the *style* of questions (deep essays). It is **not** the spine of this book. Brief sample-exam cues appear inside Chapters 3, 4, and Skill S — not instead of other weeks.

**Rule:** Content follows the syllabus, lecture PDFs, assignment slides, and reading archive. Where materials are thin, the book says so.

---

## Course map

| Ch | Topic | Materials |
|---|---|---|
| S | Skill: reading results tables & writing Results | Cross-cutting (esp. Sessions 3, 4, 6) |
| 1 | Intro to empirical research | `PPTs 1.pdf` |
| 2 | Theory development & research design | `PPT 2.pdf` |
| 3 | Survey research; measurement; mediation & moderation | `PPT3.pdf` |
| 4 | Structural equation modeling (incl. EFA/CFA) | `PPT4.pdf` |
| 5 | Experiments | `PPT 5.pdf` |
| 6 | Longitudinal / panel data | `PPT6.pdf` |
| 7 | Endogeneity & instrumental variables | `PPT 7.pdf` |
| 8 | Difference-in-differences | `PPT 8.pdf` |
| 9 | Regression discontinuity (RDD) | `PPT 9.pdf` |
| 10 | Event studies | `PPT 10.pdf` |
| 11 | Qualitative methods & grounded theory | `PPT 11.pdf` |
| 12 | Case study research | `PPT 12.pdf` |
| 13 | LLM-based methods | `PPT 13.pdf` |
| 14 | Assignments & proposal logic | Assignments pptx + syllabus |
| App | Assigned papers map | RAR archive |
| **Last page** | Cheatsheet + TOC | All chapters |

Syllabus assessment reminder: attendance 10%, group work 20%, individual assignment 30%, final exam 40%.

---

# S. Skill chapter: Reading results tables & writing Results

This skill appears in many weeks (surveys, SEM, panels, DiD, RDD, event studies). Learn it once; reuse it everywhere.

## S.1 The story

A results table is a short story in numbers. The author claims “X relates to Y in this way.” Your job is to check: **direction**, **size**, **uncertainty**, and **whether that matches the hypothesis**.

## S.2 Anatomy of a typical regression table

Read left to right, then down the models:

1. **Dependent variable** — what the model explains (table title or note).  
2. **Predictors (rows)** — main X, moderators, interactions, controls.  
3. **Coefficient** — estimated effect. Positive ⇒ X up, Y up; negative ⇒ X up, Y down.  
4. **Standard error (SE)** — often in parentheses under the coefficient.  
5. **t (or z)** ≈ coefficient / SE. Larger |t| ⇒ stronger evidence against “effect = 0.”  
6. **Stars / p-values** — common convention (always check the note):  
   - \* *p* < .05  
   - \*\* *p* < .01  
   - \*\*\* *p* < .001  
   - sometimes † *p* < .10  
7. **R² / Adj. R² / Within R²** — variance explained (panel models often show within R²).  
8. **N** — observations (or firm-years) in that model.  
9. **Notes** — fixed effects (firm, year, industry…), clustering of SEs, sample filters.  
10. **Model columns** — Model 1 may be controls only; later models add X or interactions. Compare carefully.

## S.3 Supported vs not supported

Match **sign + significance** to the hypothesis wording:

- Hypothesis says “positive / enhances” → need a significant **positive** key coefficient.  
- Hypothesis says “negative / reduces” → need a significant **negative** key coefficient.  
- Moderation “stronger” → interaction usually same direction as main effect (enhancing).  
- Moderation “weaker / diminishes” → interaction usually opposite direction (buffering).  
- Wrong sign, or no stars under the paper’s rule → **not supported**. Say that plainly.

## S.4 Special rows

- **Interaction (X × Z):** moderation test. Interpret after main terms are in the model (Session 3).  
- **Mediation:** paths a, b, c, c′ plus Sobel or bootstrap CI for the indirect effect.  
- **CFA/SEM fit block:** loadings + CFI/RMSEA/χ² — different from “H supported,” but same honesty.  
- **DiD / event-study leads:** pre-trend coefficients should be near zero if parallel trends look credible.  
- **RDD:** report the jump at the cutoff; check density and covariate balance tests.

## S.5 Short Results paragraph template

> Table [X] reports models for [DV]. In Model [k], the coefficient on [key X] is [b] (SE = [ ], [stars]). This [supports / does not support] H[#], which predicted a [positive/negative] effect. The interaction [X × Mod] is [b_int] ([stars]), indicating that [Mod] [strengthens / weakens] the relationship, so H[#] is [supported / not supported]. N = [ ]; R² = [ ]. The specification includes [FE] and [clustered] standard errors.

## S.6 Synthetic practice tables (made-up — for practice only)

**Label for all tables below: SYNTHETIC / for practice only.** Numbers are invented so you can practice reading. They are **not** from a real paper or from the sample exam.

Star note used here: \* *p* < .05; \*\* *p* < .01; \*\*\* *p* < .001. Standard errors in parentheses.

### Synthetic Table A — Main effect only

**Hypotheses to test against this table**

- H1: Training intensity positively relates to team performance.  
- H2: Firm size positively relates to team performance.

**Dependent variable:** Team performance

| Predictor | Model 1 | Model 2 |
|---|---:|---:|
| Training intensity | | 0.42*** (0.11) |
| Firm size | 0.08 (0.06) | 0.05 (0.06) |
| R&D intensity (control) | 0.15* (0.07) | 0.12† (0.07) |
| Constant | 1.20*** (0.25) | 0.95*** (0.24) |
| Firm FE | Yes | Yes |
| Year FE | Yes | Yes |
| N | 820 | 820 |
| Within R² | 0.11 | 0.18 |

† *p* < .10 (shown only in this practice table’s control row).

**How to read Synthetic Table A**

- **H1 — supported.** In Model 2, Training intensity = 0.42 with SE 0.11 and \*\*\* → positive and significant. Matches “positively relates.”  
- **H2 — not supported.** Firm size stays positive but insignificant (0.05, SE 0.06, no stars).  
- Also note: N = 820; Within R² rises from 0.11 to 0.18 when training is added; firm and year FE are included.

### Synthetic Table B — Main effect + interaction (moderation)

**Hypotheses**

- H1: Media-reported interstate tension positively relates to subsidiary ESG.  
- H2: A history of home–host conflict **strengthens** that positive link (enhancing moderation).

**Dependent variable:** Subsidiary ESG score

| Predictor | Model 1 | Model 2 | Model 3 |
|---|---:|---:|---:|
| Tension | 0.21** (0.07) | 0.19** (0.07) | 0.14* (0.07) |
| Conflict history | | 0.06 (0.05) | 0.04 (0.05) |
| Tension × Conflict history | | | 0.17** (0.06) |
| ROA (control) | 0.09 (0.08) | 0.08 (0.08) | 0.08 (0.08) |
| Host-country FE | Yes | Yes | Yes |
| Year FE | Yes | Yes | Yes |
| Clustered SE | Firm | Firm | Firm |
| N | 1,450 | 1,450 | 1,450 |
| Within R² | 0.09 | 0.10 | 0.13 |

**How to read Synthetic Table B**

- **H1 — supported.** Tension is positive and significant in Model 1 (0.21\*\*) and remains positive/significant when the interaction is added (0.14\*).  
- **H2 — supported.** Tension × Conflict history = 0.17\*\* → same sign as the main tension effect → enhancing moderation (“stronger when history of conflict”).  
- Read the interaction row for moderation, not only the main “Conflict history” row (that main term is insignificant here and is not H2 by itself).  
- N = 1,450; FE and firm-clustered SEs are in the notes.

### Synthetic Table C — Mixed verdicts (wrong sign / null)

**Hypotheses**

- H1: Remote-work share positively relates to innovation output.  
- H2: High time-zone spread **weakens** that link (buffering moderation).

**Dependent variable:** Innovation output

| Predictor | Model 1 | Model 2 |
|---|---:|---:|
| Remote-work share | −0.11 (0.09) | −0.08 (0.09) |
| Time-zone spread | 0.04 (0.05) | 0.03 (0.05) |
| Remote × Time-zone spread | | −0.16* (0.07) |
| Log employees (control) | 0.22*** (0.05) | 0.21*** (0.05) |
| Industry FE | Yes | Yes |
| Year FE | Yes | Yes |
| N | 640 | 640 |
| Adj. R² | 0.24 | 0.26 |

**How to read Synthetic Table C**

- **H1 — not supported.** Remote-work share is negative and insignificant (−0.11 / −0.08, no stars). H1 needed a significant **positive** effect.  
- **H2 — partially careful verdict:** the interaction is negative and significant (−0.16\*). That *direction* matches “weakens a positive link,” but because the main remote effect is not a significant positive relationship, you should **not** claim full support for a clean buffering story of H1+H2. Honest exam wording: “H1 not supported; the interaction is significant and negative, but without a supported positive main effect the moderation claim for H2 is not cleanly supported.”  
- This table trains you to avoid forcing “supported” when signs/significance do not match.

## S.7 Essay cue (25-point style)

Explain *how* you read a table (coef, SE, stars, R², N, FE), then apply it to one hypothesis with a clear supported/not-supported verdict. On a real exam, use only numbers shown on the paper. Use the synthetic tables above only for practice.

<div class="rev">

**Revision — Skill S**

- Sign + stars must match the hypothesis.
- Interaction row = moderation.
- Always note N, R², FE/SE.
- Wrong sign or insignificant ⇒ not supported.
- Practice on Synthetic Tables A–C; never treat them as real results.

</div>

---

# 1. Introduction to empirical research on management

*Session 1 · `PPTs 1.pdf` · Syllabus: scientific research process*

## 1.1 The story

You care about a management question — for example, whether a new team practice helps performance. Feeling is not enough. Empirical research turns the idea into clear concepts, measures, and a design that other people can check and repeat.

## 1.2 Why quantitative research is taught

The opening lecture stresses **standardized, public methods**. In theory, another researcher can duplicate your steps. Quantitative work also forces you to define how you measure key factors (variables).

**Strategies of inquiry**

- **Qualitative:** ethnographies, case studies, narrative; open-ended; emergent methods; interviews.  
- **Quantitative:** surveys, experiments; instrument-based questions; statistical analysis.  
- **Mixed methods:** both, when the question needs both kinds of evidence.

## 1.3 Constructs and variables

- **Construct:** complex theoretical idea, not directly measurable (also called a theoretical variable). Example: socioeconomic status, academic ability.  
- **Variable:** something you can measure and assign numbers to. Example: income, grades, Likert scores.

**Operational definition:** how you produce or measure the variable (ask exact age in years vs age bands vs guessing from appearance — different operations).

Keep in mind:

- What is the **unit of analysis** (person, team, firm)?  
- Justify the operational choice; do not pick it arbitrarily.  
- Keep level of analysis consistent unless theory is about crossing levels.

## 1.4 Causal paths and hypothesis language

Paths in the slides: direct (X→Y), reciprocal (X⇄Y), indirect (X→Z→Y).

- **Proposition:** links concepts.  
- **Hypothesis:** links measurable variables and states how they relate (Kerlinger idea in slides: two or more measurable variables + specified relation).

**Variable roles in a model**

- Independent / predictor / RHS = presumed cause  
- Dependent / outcome / LHS = presumed effect  
- Mediating = process (how/why)  
- Moderating = context (when/for whom)  
- Control = alternative causes

**Types of variables:** categorical (binary/nominal), ordinal (ordered Likert), metric (interval or ratio with meaningful distances; ratio has a true zero).

## 1.5 Scientific process and paper types

Wallace-style loop: theories → concept formation → propositions → hypotheses → tests with measurement/sampling → accept/reject → induction back to theory.

Two empirical styles:

- **Theory-testing (TT):** begins with a theory.  
- **Theory-building (TB):** ends with a theory (often more inductive).

Both still need a clear research question and systematic data work. AMR/AMJ path differences are mentioned for conceptual vs empirical papers.

## 1.6 Finding good papers & journal lists

Top “A” list includes AMJ, AMR, ASQ, AJS, ASR, JAP, JIBS, Organization Science, ROB, SMJ. A-/B+ list includes Human Relations, HRM, JOB, JOM, JMS, OBHDP, Organization Studies, Personnel Psychology, and others. Find papers via library, Google Scholar; working papers via SSRN and NBER.

## 1.7 Common manuscript problems (exam gold)

**Theory/intro:** vague or uninteresting RQ; too many poorly defined constructs; hypotheses without theory; unclear level of theory; weak use of prior literature.

**Design:** measure level ≠ theory level; invalid measures; cross-section for causal claims; inadequate controls; weak sampling plan; common method variance; single informant + retrospective recall.

**Other:** over-interpreting findings; careless writing/format; weak contribution.

## 1.8 Essay cue (25-point style)

Define constructs vs variables with an example; explain IV/DV/mediator/moderator; outline the scientific loop; name two common design failures that kill causal claims. Optional: TT vs TB.

<div class="rev">

**Revision — Ch 1**

- Construct ≠ variable; operationalize carefully.
- Name IV, DV, Med, Mod, controls.
- TT starts with theory; TB ends with theory.
- Cross-section + causal language is a classic failure.
- Methods must be public and repeatable.

</div>

---

# 2. Theory development and research design

*Session 2 · `PPT 2.pdf` · Readings: Whetten; Sutton & Staw; Weick; DiMaggio; Davis; Tihanyi*

## 2.1 The story

Many papers have diagrams and hypotheses but still lack **theory**. This week answers: what counts as theory, what does not, and how to design a researchable project.

## 2.2 Goal of science and purposes of research

Science seeks truth: explanation, prediction, and (sometimes) control. Truth needs **logic and evidence** that fit. Science creates knowledge; application comes later. Ultimate aim in slides: better the human condition.

Three purposes:

1. **Exploration** — curiosity, feasibility, method development.  
2. **Description** — what / where / when / how.  
3. **Explanation** — why.

Scientific research (slide definition): systematic, controlled, empirical, critical investigation guided by theory/hypotheses **or** resulting in theory/propositions.

**Popper / falsification:** you cannot verify a theory forever; you can falsify it. Testing improves theories. Untestable theories should be dismissed. Theory is about **what is**, not what should be.

## 2.3 Building blocks of theory (Whetten, 1989)

A complete theory needs:

1. **What** — which factors belong (comprehensive but parsimonious).  
2. **How** — how they relate.  
3. **Why** — underlying psychological, economic, or social dynamics.  
4. **Who / where / when** — boundary conditions.

Legitimate contributions: change core logic (what/how); challenge assumptions (why); add moderators (who/when/where).

Judging conceptual papers: What’s new? So what? Why so? Well done? Done well? Why now? Who cares?

## 2.4 What theory is not (Sutton & Staw, 1995)

1. **Not data** — data shows “what is”; theory explains why.  
2. **Not a list of variables** — need relations and reasons.  
3. **Not a diagram alone** — arrows need written logic.  
4. **Not hypotheses alone** — hypotheses are predictions *from* theory.  
5. **Not a literature review** — summary ≠ new explanatory logic.

Essence: theory = explanatory logic (What / How / Why / boundaries).

**Weick (1995):** distinguish **theory** (finished product) from **theorizing** (ongoing process). Prioritize rigorous theorizing.

**DiMaggio (1995):** Sutton & Staw help but can be too strict; theory can play multiple roles; cumulation and evaluation context matter.

## 2.5 Interesting vs important

**Davis (1971):** interesting theories deny one taken-for-granted audience assumption (“what seems X is really not-X”). Too weak = obvious; too strong = absurd. Interestingness is relative to audience and era.

**Tihanyi (2020):** do not stop at interesting. Important research addresses real organizational/social problems, has real-world impact, and can accumulate. Incentives often reward surprising papers — choose deliberately.

Classroom example theory: **Upper Echelons** — executives’ characteristics shape interpretation → strategic choices → performance.

## 2.6 From topic to research design

Good RQ: curious, researchable, not too broad/narrow, measurable, feasible.

Nine design steps in slides: purpose → define concepts → method → measurement → whom/what to study → collect → process → analyze → report.

Proposal elements: problem, literature, subjects, measurement, data collection, analysis, schedule, budget, IRB.

Method match: qualitative for new issues; experiment for causal tests; survey for associations/estimates.

## 2.7 Essay cue

Define theory with Whetten’s four elements; give Sutton & Staw’s five “nots”; contrast Davis (interesting) with Tihanyi (important); end with how you would design one project from an RQ.

<div class="rev">

**Revision — Ch 2**

- Theory explains What/How/Why + boundaries.
- Data, lists, diagrams, hypotheses, reviews alone ≠ theory.
- Falsifiable > forever “proven.”
- Interesting flip ≠ automatically important.
- Design follows purpose and RQ.

</div>

---

# 3. Survey research, measurement, mediation & moderation

*Session 3 · `PPT3.pdf` · Example reading: Li & Tang (CEO hubris; moderation)*

## 3.1 The story

You want trustworthy numbers about attitudes or reported behavior in a population. A survey asks the **same questions** of a sample. It is strong for description and association, usually weak for proving cause. Experiments are stronger for cause; qualitative work is stronger for meaning when you do not yet know what to ask.

## 3.2 What a survey is — and is not

**Is:** standardized, replicable procedure; sample from a defined population; self-reports; built for measurement and estimation.

**Is not:** deep open conversation; automatic record of true behavior; automatically representative; a substitute for experiments when causation is the goal.

Method choice follows the research question.

## 3.3 Workflow (error can enter every stage)

1. Research question / constructs  
2. Instrument (write + pilot)  
3. Sampling  
4. Fieldwork  
5. Data prep (clean, weight, impute)  
6. Analyze and report  

## 3.4 Sampling

**Population** (everyone the question is about) → **sampling frame** (reachable list) → **sample** (whom you measure). A sample only represents the frame.

- **Probability sampling:** known chance (simple random, stratified, cluster, systematic) → inference / margins of error.  
- **Non-probability:** convenience, quota, snowball, purposive — fine for pilots/hard-to-reach/theory building; weak for population estimates.

Larger *n* reduces random sampling error; it does **not** fix bad frames, leading questions, or self-selection. Illustrative margins in slides (proportion ~50%): n≈100 ±10%; 400 ±5%; 1000 ±3%.

## 3.5 Measurement and wording

Break abstract concepts into indicators (multi-item scales preferred). Path example: life satisfaction → cognitive evaluation → Likert item → numeric score. Also: indicators, scales (e.g., MSQ), proxies.

Wording traps: leading; double-barreled; loaded terms; incomplete options.  
Order: consent → easy warm-ups → core → sensitive → demographics last.  
Modes (online/phone/mail/face-to-face) trade cost, response, reach; mode can change answers.

## 3.6 Reliability, validity, error

Observed score = true score + measurement error.

- Random error (“noise”) tends to cancel.  
- Systematic error (“bias”) pushes one direction. Sources: respondent, situation, measurer, instrument.

**Reliability** = consistency (test–retest, parallel forms, internal consistency / Cronbach’s α). Slides: α .80–1.0 acceptable; .70–.80 marginal; <.70 questionable.

**Validity** = measuring the right thing (content, face, construct convergent/discriminant, criterion-related, nomological). Reliability is necessary but not sufficient for validity.

Schwab-style model: conceptual X'/Y' vs operational X/Y; construct validity links them; internal validity is about the X→Y claim; external validity is about appropriate generalization.

Construct validation is ongoing: define → measure → content/factor/reliability → convergent/discriminant/criterion tests. Often **4–6 items** per construct; generate ~2× at first.

Nonresponse bias matters when skippers differ on the outcome. Ethics from design: consent, privacy, no harm, honest reporting, IRB when required.

## 3.7 Mediation (how / why)

Mediator Me sits on the path X → Me → Y.

**Baron & Kenny (1986) three regressions** (as taught):

1. \(Y = i_1 + cX + e_1\) — total effect path **c** (slides: test mediation when X→Y exists).  
2. \(Me = i_2 + aX + e_2\) — path **a**.  
3. \(Y = i_3 + c'X + b\,Me + e_3\) — paths **b** and **c′**.

Mediation pattern: a and b significant; c′ smaller / less significant than c. Without causal timing/argument, these are only regressions. Outcome should not be assumed to cause the mediator in this logic.

**Sobel’s test:** tests whether the X–Y link is significantly reduced after adding Me (significance of the indirect effect). Assumes normality; more formal than steps alone; **low power** in small samples (MacKinnon et al. rules of thumb cited in slides).

**Bootstrapping (Preacher & Hayes, 2004):** resample with replacement many times; build CI for indirect effect; usually **more power** than Sobel. If **0 ∉ CI**, mediation is significant.

Class example: social support → hopefulness → adolescent well-being.

## 3.8 Moderation (when / for whom)

Moderator changes size or direction of X→Y (an interaction). Example: unhelpful support → depression, stronger for women.

Interaction types: enhancing; buffering; antagonistic. Choose moderators a priori. Code categorical variables (k levels → k−1 dummies). Center/standardize continuous predictors before the product term. Enter main effects, then interaction; test ΔR²; plot simple slopes. Interpret coefficients after the interaction is in the model.

## 3.9 Essay cue

For mediation: define Me; write three Baron & Kenny equations; explain Sobel vs bootstrap. For surveys: population–frame–sample + reliability/validity. For moderation: interaction types + product-term steps. *(Sample exam Q1 is this mediation block — treat it as one possible essay, not the whole course.)*

<div class="rev">

**Revision — Ch 3**

- Survey estimates; weak for cause.
- Frame quality > raw n.
- Reliability = consistency; validity = correctness.
- Mediation: a, b, reduced c′; Sobel vs bootstrap CI.
- Moderation: product term + ΔR² + plots.

</div>

---

# 4. Structural equation modeling (SEM)

*Session 4 · `PPT4.pdf` · Example reading: Li, Yi & Cui (internationalization)*

## 4.1 The story

Sometimes your theory has **latent** ideas (trust, depression, self-esteem) measured by several items, and several causal paths at once. SEM lets you test that whole system against the covariance structure of the data.

## 4.2 SEM in a nutshell

Also called covariance structure analysis, path analysis, CFA, latent variable modeling. Combines **factor analysis + regression**. Works with continuous/discrete variables; provides significance tests and model fit.

Goals: propose a model with fewer parameters than unique variances/covariances \(p(p+1)/2\); make model-implied covariances close to sample covariances; estimate parameters that make the data most likely.

Key matrices: sample **S**; model-implied **Σ(θ)**; residual = S − Σ(θ). Fit minimizes a weighted gap Q between them.

## 4.3 Jargon map

- **Measurement model:** items ↔ latents (factor-analytic part).  
- **Structural model:** relations among latents (or observed path model).  
- **Specification / estimation / identification / evaluation.**  
- Diagram: box = observed; oval = latent; single arrow = loading/path; double arrow = covariance.

Identification: enough information to estimate. One-factor example often needs ≥3 indicators and a scaling constraint (fix factor variance or one loading to 1). Over-identified (df>0) preferred; under-identified cannot estimate; just-identified (df=0) has no overall fit test.

## 4.4 EFA vs CFA (full contrast)

| | **EFA** | **CFA** |
|---|---|---|
| Aim | Search structure; data reduction | Test expected structure |
| Constraints | Few a priori; “takes what data give you” | Strong a priori from theory/prior research |
| Specify loadings pattern? | Usually no | Yes: number of factors; which items load where; often factor correlations |
| When | Early scale work / exploration | Strong theory; SEM measurement model |
| Evaluation | Extraction/rotation logic | Overall fit + parameter tests |

CFA process: specify pattern matrix → equations for each DV indicator → estimate (often ML) → overall fit + loading tests → optional careful modification (Lagrange / Wald).

**Fit reminders:** χ² ideally non-significant (often unrealistic in large N); GFI/AGFI often >.90; standardized residuals/RMSR smaller better (e.g. <.05); CFI >.90 good, .95 great; RMSEA <.08 good, <.05 better.

Nested models: χ² difference; Δdf=1 needs Δχ²≥3.84 at p<.05. Non-nested: AIC/BIC/ECVI (smaller better).

## 4.5 Structural model & limits

After CFA, test directional relations among latents (path analysis with latents). Compare nested mediation-style models with Δχ².

Limits in slides: SEM is confirmatory; exploratory tweaks are secondary; **SEM is correlational** — experimental design creates cause; fancy SEM cannot rescue a bad method; needs large samples (~200 for small/medium models; ≥10 cases per parameter as a rule of thumb in slides).

## 4.6 Essay cue

Define SEM; separate measurement vs structure; contrast EFA vs CFA with a table; list fit indices and what “good” means; state the causation limit and sample-size need. *(Sample exam Q2 maps to the EFA/CFA part.)*

<div class="rev">

**Revision — Ch 4**

- SEM = CFA measurement + structural paths.
- EFA explores; CFA confirms.
- Fit: CFI/RMSEA/χ² + significant loadings.
- Over-identified models allow fit tests.
- SEM ≠ automatic causation; needs large N.

</div>

---

# 5. Experiments

*Session 5 · `PPT 5.pdf` · Example reading: Jia et al. (AI & creativity)*

## 5.1 The story

To claim “X causes Y,” the cleanest story is: change X on purpose for some people, leave others unchanged, and compare outcomes — with groups that started equivalent.

## 5.2 Four kinds named in class

1. **True experiments** (lab or field): ≥2 groups; **random assignment**; pretest → intervention → posttest.  
2. **Quasi-experiments:** limited/no random assignment (common in management policy). Example: one branch gets TQM, another does not — groups may not be equivalent.  
3. **Natural experiments:** treatment happens in the world; researcher only evaluates; no control over assignment.  
4. **Naturalistic experiments:** researcher arranges data collection under natural conditions (contrived to happen), still usually without full random assignment/control of confounders.

Difference: natural *just happens*; naturalistic is *arranged* in the field.

## 5.3 Classical experiment pieces

IV (stimulus present/absent), DV, pretest/posttest, experimental vs control groups. **Double-blind** reduces expectancy bias and helps with Hawthorne-type reactivity (people change because they know they are observed).

Selecting subjects: student samples raise generalizability questions; randomization vs matching.

## 5.4 Weak pre-experimental designs

One-shot case study; one-group pretest–posttest; static-group comparison (two groups, no pretest). These leave many rival explanations open.

## 5.5 Internal and external validity threats

**Internal validity:** did the experiment itself produce the effect? Threats listed: history, maturation, testing, instrumentation, statistical regression, selection bias, experimental mortality/attrition, causal time order, diffusion/imitation of treatments, compensation, compensatory rivalry, demoralization. Also placebo and experimenter expectancy (Pygmalion).

**External validity:** can you generalize to other people, settings, treatments, measures? Threats include nonrepresentative subjects and pretest × treatment interaction.

## 5.6 Strengths and weaknesses

Strengths: isolate the treatment’s impact over time; replication.  
Weaknesses: lab artificiality → generalization problems. Web experiments may use volunteers; representative samples are not always essential for testing a mechanism, but external validity still matters for population claims.

## 5.7 Essay cue

Define true vs quasi vs natural vs naturalistic; list classical components; explain 4–6 internal validity threats with short examples; balance strengths (cause) vs weaknesses (artificiality).

<div class="rev">

**Revision — Ch 5**

- True experiment = random assignment + control comparison.
- Quasi/natural/naturalistic weaken control differently.
- Hawthorne / placebo / expectancy can fake effects.
- Memorize the internal-validity threat list.
- Strong on cause; weaker on realism.

</div>

---

# 6. Longitudinal research design and panel data

*Session 6 · `PPT6.pdf` · Stata-focused · Example: Chatterjee & Hambrick (narcissism, archival style)*

## 6.1 The story

A cross-section is one photo. Longitudinal data is a film. Panel data follow the **same entities** (firms, people, countries) across time so you can study change and hold constant some unobserved differences.

## 6.2 Types of longitudinal data

- **Time series:** large T, small N.  
- **Pooled cross sections:** different samples each period.  
- **Panel:** same units, multiple times (large N, smaller T) — PSID-style surveys, firm-year panels, regional panels.

Why panels? Describe change; better trend estimates; support stronger causal designs than one-shot associations (policy evaluation, treatments).

## 6.3 Data shape

Need **long form**: entity and time in rows; variables in columns. Wide → `reshape`. Set panel structure (`xtset`). Entities can be states, companies, families, individuals, countries.

## 6.4 Fixed vs random effects

Write \(y_{it} = \beta x_{it} + c_i + e_{it}\).

- If \(c_i\) correlates with X → **fixed effect** (endogeneity concern if ignored).  
- If not → **random effect**.

**Fixed effects** use **within-unit** variation over time (entity FE, year FE, firm FE). They absorb time-invariant unobservables. Slides show `xtreg, fe`, LSDV with dummies, and `reghdfe` for multiple FE + clustering.

Interpretation: for a given entity, when X changes over time, how does Y change? With logs, often elasticities (%).

Also taught: lagged predictors; within R²; rho (share of variance due to unit effects); robust/clustered SEs; tests for heteroskedasticity and serial correlation (`xtserial` more relevant for long T).

## 6.5 Reading a panel results table

Use Skill S: coefficient, SE, t, p/stars, within R², N, absorbed FE, cluster note. A significant within effect means association in changes over time, not just between-unit differences.

## 6.6 Limits

FE does not fix time-varying endogeneity, simultaneity, or measurement error. Micro panels (few years) differ from macro panels (long T) for serial correlation concerns.

## 6.7 Essay cue

Contrast cross-section vs panel; define FE vs RE and when each is appropriate; explain what within variation identifies; mention clustered SEs and what FE cannot solve.

<div class="rev">

**Revision — Ch 6**

- Panel = same units over time.
- FE uses within change; absorbs time-invariant confounders.
- RE assumes \(c_i\) uncorrelated with X.
- Report within R², FE, clusters.
- FE ≠ cure-all for endogeneity.

</div>

---

# 7. Endogeneity and instrumental variables

*Session 7 · `PPT 7.pdf` · Example reading: Jeong et al. (female strategic leadership)*

## 7.1 The story

You regress performance on a strategy choice. Strategy is chosen on purpose. Unobserved factors may drive both the choice and the outcome. Then the strategy variable is correlated with the error — **endogeneity** — and OLS lies to you with biased, inconsistent estimates.

## 7.2 What endogeneity is

Loose definition in slides: correlation between explanatory variables and the regression error. First steps: which variables are endogenous, and why?

## 7.3 Three classic sources

1. **Omitted variables** — should be in X but are not (e.g., managerial ability omitted from a CEO pay / firm-size story). If omitted ω correlates with included X, OLS is inconsistent; bias sign depends on γ and cov(X,ω).  
2. **Simultaneity** — Y and X determined together (antitakeover provisions ↔ firm value).  
3. **Measurement error** — proxy ≠ true construct (book debt for market leverage; option valuation noise). Error in Y and error in X have different implications; error in X is especially dangerous for consistency of β.

## 7.4 Menu of responses

Exogenous-variation designs: **IV, DiD, RDD**.  
Modeling approaches: panel FE/RE, matching, measurement-error methods.

## 7.5 Instrumental variables and 2SLS

A valid instrument Z needs:

1. **Relevance:** Z predicts endogenous X (after controls); first-stage coefficient ≠ 0.  
2. **Exclusion:** cov(Z, u)=0 — Z affects Y only through X.

**Two-stage least squares**

1. Regress endogenous X on controls + instrument(s) → get \(\hat{X}\).  
2. Regress Y on controls + \(\hat{X}\).

Prefer software that does both stages with correct SEs (generated-regressor issue). More instruments can help asymptotically but can hurt in finite samples. Valid Z comes from **economic/institutional understanding**, not fishing.

**Classroom example:** Bennedsen et al. (2007) — gender of first-born child as IV for family CEO succession. First stage: boy-first families more often appoint family CEO (relevance). Exclusion: child gender should not affect firm performance except through succession. IV estimates of the negative family-succession effect were larger than OLS.

Also mentioned: lagged instruments (common in management; use with care); panel FE as a partial response to time-invariant confounders.

## 7.6 Essay cue

Define endogeneity; explain omitted variables, simultaneity, and measurement error with one management example each; state IV relevance + exclusion; outline 2SLS; discuss why a bad instrument is dangerous.

<div class="rev">

**Revision — Ch 7**

- Endogeneity = corr(X, error) → bad OLS.
- Sources: omitted vars, simultaneity, measurement error.
- IV: relevance + exclusion.
- 2SLS: predict X, then use predicted X.
- Good Z comes from theory/institutions.

</div>

---

# 8. Difference-in-differences (DiD)

*Session 8 · `PPT 8.pdf` · Syllabus pairs DiD with quasi-experiments · Example: Bai & Ru (carbon trading)*

## 8.1 The story

A policy hits some firms (or states) but not others. You see outcomes before and after. DiD asks: did the treated group change **more** than the untreated group, beyond the common time trend?

## 8.2 2×2 logic

Treatment effect ≈ (Y_treat,after − Y_treat,before) − (Y_control,after − Y_control,before).

Why subtract twice? The control group shows the **secular path** that would have happened without treatment. Levels can differ. What must be similar is the **trend in the absence of treatment** — the **parallel trends** assumption. If treated units were already on a different trajectory, DiD misstates the effect.

## 8.3 Regression form

Simple two-period model in slides:

\(Y_{it} = \beta_0 + \beta_1 T_i + \beta_2 After_t + \beta_3 (T_i \times After_t) + \varepsilon_{it}\)

Here **β₃** is the DiD estimate.

More periods: two-way fixed effects — unit effects \(u_i\) + time effects \(\lambda_t\) + treatment indicator:

\(Y_{it} = \beta_3 TreatPost_{it} + u_i + \lambda_t + \varepsilon_{it}\)

Unit FE absorb permanent group differences; time FE absorb common shocks. That helps when treatment is not randomly assigned but is related to average levels or common periods.

## 8.4 Dynamic / staggered DiD

When events hit groups at different times, build event-time (leads/lags) dummies relative to each unit’s event date; plot coefficients. Pre-event leads should be near zero if parallel trends look credible. Never-treated (or not-yet-treated) units help as controls. Cluster SEs (e.g., by firm/country). Slides show Stata/`reghdfe`/`coefplot` workflow.

## 8.5 Essay cue

State the DiD formula; explain parallel trends with a wrong-trend counterexample; write the regression with interaction β₃; explain TWFE intuition; say how lead coefficients check pre-trends.

<div class="rev">

**Revision — Ch 8**

- DiD = difference of changes.
- Parallel trends is make-or-break.
- β₃ on Treat×After (or TreatPost) is the effect.
- Check pre-trends with leads.
- TWFE absorbs unit and time levels.

</div>

---

# 9. Regression discontinuity design (RDD)

*Session 9 · `PPT 9.pdf` · Example: Flammer (2015) CSR RDD*

## 9.1 The story

Firm strategies are endogenous decisions. Randomization is rare. RDD finds a **cutoff** where treatment jumps, while other factors should change smoothly — so near the cutoff, assignment is almost like a coin flip.

## 9.2 Place among causal tools

Slides list three main quasi methods: IV, DiD, RDD. RDD is called a sharp tool close to randomized experiments (Lee & Lemieux), yet underused in strategy — a “missed opportunity.”

## 9.3 Core idea and example logic

Units just above vs just below cutoff c on running variable X are comparable; only treatment status jumps.

Flammer-style logic: shareholder proposals on long-term pay (or CSR) that **pass or fail by a thin margin** (50.1% vs 49.9%). Near the majority threshold, passage is quasi-random → discontinuity in policy adoption → estimate effects on firm outcomes.

**Sharp RDD:** treatment deterministic given X≥c.  
**Fuzzy RDD:** cutoff changes treatment probability; IV-style LATE for compliers near c.

## 9.4 Implementation checklist (“E@queBe” / hands-on agenda)

1. **Discontinuity** — real cutoff; marginal side should be as-good-as-random.  
2. **Randomization / validity tests** — density continuity (McCrary-type / `rddensity`); covariate balance (no jumps in predetermined vars).  
3. **Estimation** — local comparison above vs below (nonparametric local linear; or polynomials); tools like `rdrobust` (bias-corrected estimate + robust CI).  
4. **External validity** — local effect near cutoff may differ from units far away.  
5. **Robustness** — bandwidth sensitivity, placebo cutoffs, higher-order polynomials.  
6. **Report** — RD plot; bias-corrected estimate + robust p/CI; density test; covariate smoothness; bandwidth; effective N inside bandwidth.

## 9.5 Essay cue

Explain why strategy needs exogenous variation; define RDD and the continuity assumption; contrast sharp vs fuzzy; list validity tests; note local external validity; briefly connect to Flammer-style close-call votes.

<div class="rev">

**Revision — Ch 9**

- Cutoff jump + smooth confounders.
- Near-threshold ≈ local random assignment.
- Test density & covariate jumps.
- Effect is local to the cutoff.
- Report plot + robust estimate + validity checks.

</div>

---

# 10. Event studies

*Session 10 · `PPT 10.pdf` · Example reading: Martin et al. (data privacy)*

## 10.1 The story

A firm announces a merger, earnings, product launch, or privacy incident. Did investors change the firm’s value **beyond** normal market movement that day? An event study isolates that surprise.

## 10.2 Definition and seven steps

An **event** is usually a public announcement of a (often voluntary) corporate action. An **event study** is an econometric procedure to isolate the stock-price impact. Seminal: Fama et al. (1969); Brown & Warner; review: MacKinlay (1997).

Steps:

1. Define event + event window  
2. Select firms  
3. Measure abnormal returns (actual − expected “normal”)  
4. Estimate normal-return model in an estimation window (usually before the event)  
5. Test aggregated ARs  
6. Diagnostics  
7. Interpret economically  

## 10.3 Design issues that change power

More precise timing → more power. Less anticipation/leakage → cleaner surprise. Voluntary events carry manager information. Cascading follow-on events complicate interpretation.

Windows: estimation (T0→T1) → event around day 0 (e.g., (−1,+1)) → optional post window. Daily data usually more powerful than monthly (MacKinlay). Estimation periods often ~100–300 days daily (Armitage cited). Intra-daily data can be noisy.

## 10.4 Abnormal returns

\(AR_{i\tau} = R_{i\tau} - E(R_{i\tau}|X_\tau)\)

Normal models: constant mean return; **market model** \(R_{it}=\alpha_i+\beta_i R_{mt}+\varepsilon_{it}\) (most common); multifactor; matched control portfolios. Gains from multifactor models often limited.

Estimate α,β in estimation window; compute AR in event window; average across firms; form **CAR** over days; test H0: no impact (mean AR/CAR = 0).

## 10.5 Link to market efficiency

FFJR (1969) stock splits as seminal application. EMH forms: weak / semi-strong / strong. Prices react to information; if information arrives randomly, price changes look random. **Grossman–Stiglitz paradox:** if prices already contain everything, who pays to gather information?

## 10.6 Critical econometric issues (McWilliams & Siegel theme)

Outliers; confounding events in the window; efficiency assumptions; sample size; justifying window length; explaining *why* ARs occur.

## 10.7 Essay cue

Define event study; list seven steps; explain AR vs expected return and the market model; discuss window choice and anticipation; name two threats (confounders, leakage); optional EMH link.

<div class="rev">

**Revision — Ch 10**

- AR = actual − expected return.
- Estimate expected returns *before* the event.
- Tight, clean windows help.
- Aggregate to CAR; test vs zero.
- Watch confounders and anticipation.

</div>

---

# 11. Qualitative research methods & grounded theory

*Session 11 · `PPT 11.pdf` · Example: Bednar & Brown (organizational ghosts)*

## 11.1 The story

Not every important question starts with a survey scale. Sometimes you need to watch people in their own setting and understand meaning from their words. Qualitative (interpretive) research uses **thick verbal description** to answer *why* and *how* in context — especially when little is known.

Holman (1993) quote in slides: quantitative researchers often see qualitative work as less rigorous or generalizable. The course treats it as a different tradition with its own standards. Kirk & Miller: watch people on their territory, in their language, on their terms.

## 11.2 Qualitative vs quantitative

| | Qualitative | Quantitative |
|---|---|---|
| Typical questions | Why? How? | How many? How much? |
| Strength | Meaning, process, local context | Measurement, estimation, generalization via stats |
| Data | Words, observations, documents | Numbers from instruments |
| Logic | Often inductive | Often deductive hypothesis tests |

Both still care about quality — but use different vocabulary (believability, trustworthiness, coherence vs reliability/validity statistics).

## 11.3 Families of approaches in the slides

- **Action research**  
- **Case study** (also Session 12)  
- **Ethnography** — picture of a group’s way of life; fieldwork; culture and interaction; researcher as instrument; long immersion; balance involvement and detachment  
- **Historical research** — interpret past events from available data  
- **Grounded theory** — inductively derive theory grounded in a setting’s data (Glaser & Strauss, 1967)

General qualitative habits: much fieldwork time; researcher as main instrument; interpretive analysis; expressive language; waves of data; judged by believability/trustworthiness/coherence/logic.

Characteristics: real-world situations; descriptive data; holistic; inductive; participant meanings.

## 11.4 Grounded theory in depth

**What it is:** build middle-range theory bottom-up from systematically collected data. No preset hypothesis required; collection and analysis run in parallel.

Origin story in slides: Glaser & Strauss studied hospital staff and dying patients; they wanted a systematic path from data to theory, not only description.

**Three schools (diverging):**

| | Classic (Glaser) | Strauss & Corbin | Constructivist (Charmaz) |
|---|---|---|---|
| Stance | Theory emerges; stay theoretically sensitive | More procedural; coding paradigm | Theory co-constructed; reflect researcher stance |
| Coding language | Open, selective, theoretical | Open, axial, selective | Initial, focused, theoretical |

**When suited:** process/how questions; inadequate existing theory; aim = middle-range theory.  
**Less suited:** testing a fixed hypothesis; population inference; theme counts only; no time for iterative rounds.

**Process cycle:** collect → code/compare → theoretical sample → integrate categories → stop at saturation.

**Three-stage coding (Strauss & Corbin style in slides):** open (line-by-line concepts) → axial (map conditions/context/strategies/consequences) → selective (core category + storyline).

**Four techniques:** constant comparison; theoretical sampling; memo writing; theoretical saturation (no new concepts/relations — not a fixed n of interviews).

Zig-zag: each interview refines categories toward saturation.

## 11.5 Essay cue

Define qualitative research and when to use it; contrast with quantitative; explain grounded theory’s inductive stance; describe coding stages + constant comparison + saturation; note differences among GT schools briefly.

<div class="rev">

**Revision — Ch 11**

- Thick description; why/how in context.
- Researcher is the instrument; trustworthiness matters.
- GT: theory grounded in data; collect↔analyze.
- Open → axial → selective (one common path).
- Saturation ends sampling, not a magic interview count.

</div>

---

# 12. Case study research method

*Session 12 · `PPT 12.pdf` · Based on Yin · Example: Su, Gao & Tan (optimal distinctiveness)*

## 12.1 The story

You need to explain a contemporary organizational process in its real setting. You cannot randomly assign firms to “have a crisis.” Boundaries between the phenomenon and its context are blurry. A case study goes deep on one or a few cases using **many evidence sources**.

## 12.2 Yin’s definition and when to use

Empirical inquiry into a contemporary phenomenon in real-life context; boundaries not clearly evident; multiple sources of evidence (Yin).

Use when:

- **How/why** questions (process and links, not frequencies).  
- Contemporary real-world setting.  
- No control over behavioral events (unlike experiments).  
- Holistic account required.

Versus other strategies: experiment (control events; test causation); survey (attitudes/frequencies); archival analysis (records). Case study = no control; context-rich explanation.

## 12.3 Traditions you will meet

- **Yin** — design logic, validity/reliability tactics, protocol.  
- **Eisenhardt** — building theory from cases.  
- **Stake** — case as interest in the particular.

## 12.4 Research design components

Questions; propositions; unit(s) of analysis; logic linking data to propositions; criteria for interpreting findings. Theory guides design. Generalization is often **analytic**, not statistical.

Case selection logics: critical test of theory; revelatory access; extreme/unique; typical.

## 12.5 Quality criteria and tactics

- **Construct validity** — correct operational measures; multiple sources; chain of evidence; key informants review draft.  
- **Internal validity** — for explanatory cases; pattern matching; explanation building; address rival explanations.  
- **External validity** — analytic generalization to theory; replication logic.  
- **Reliability** — repeatable operations; case study protocol + database.

## 12.6 Collecting and analyzing evidence

Skills: ask good questions; listen; be adaptive; grasp the issues; avoid bias from preconceived notions.

**Protocol** raises reliability (overview, field procedures, questions, guide for report).

Six sources: documentation, archival records, interviews, direct observation, participant observation, physical artifacts. Strengths/weaknesses differ; use documents to corroborate.

Three principles: (1) multiple sources / triangulation; (2) case study database; (3) maintain a chain of evidence.

Analysis: rely on theoretical propositions and other general strategies in Yin; then report. Strengths: depth, context, triangulation. Limits: generalization worries, possible bias, time cost. Avoid vague questions, weak case choice, single source, broken chain of evidence.

## 12.7 Essay cue

Give Yin’s definition; say when case study beats survey/experiment; list design components; explain the four quality criteria with tactics; describe triangulation and chain of evidence; note analytic generalization.

<div class="rev">

**Revision — Ch 12**

- How/why in real context; multiple sources.
- Design before collect; clear unit of analysis.
- Triangulate; protocol; database; chain of evidence.
- Analytic — not sample-statistic — generalization.
- Yin / Eisenhardt / Stake are different accents.

</div>

---

# 13. Large language model (LLM) based methods

*Session 13 · `PPT 13.pdf` · Example reading: Yang et al. (geopolitical supply chains)*

## 13.1 The story

Management research is drowning in unstructured text — reviews, interviews, emails, reports, social media, meetings. LLMs can read meaning (negation, irony, context, other languages) and lower the cost of first-pass coding. New power brings new duties: reliability, validity, reproducibility, ethics.

## 13.2 What an LLM is here

A generative model pretrained on large text that predicts the next token. Researchers steer with **prompts**; outputs are text, labels, or structured fields. Features: large-scale pretraining; in-context learning (zero-/few-shot); understanding + generation; emergent long-context/reasoning/multilingual abilities at scale.

## 13.3 Method landscape

1. Text classification & coding  
2. Sentiment & tone  
3. Topic & concept extraction  
4. Qualitative analysis support  
5. Literature review & summary  
6. Expert judgment & synthetic data  

**Method 1 detail:** zero-shot (definitions + text) or few-shot (add labeled examples). Prompt anatomy: role/task; category definitions and edge cases; examples; text; fixed output (label + rationale). Categories mutually exclusive/exhaustive; keep “uncertain.”

**Qualitative assist:** organize passages; propose themes; researcher stays in contact with data; keep quotes and locations.

**Lit review assist:** extract RQ, sample, method, findings, limits; verify against originals — do not trust invented papers.

**Raters / synthetic data:** possible for pretests; check agreement vs humans; synthetic data ≠ real population; report generation process.

Vs traditional paths: dictionaries (cheap, weak on irony); supervised bag-of-words (needs labels); embeddings+clustering; LLM direct coding; distillation (LLM labels → small model).

## 13.4 Rigorous workflow and validity checks

Define RQ/scheme → design prompts → pilot + manual validation → scale with logged prompts/versions → agreement/reliability → interpret + robustness.

Four checks: construct validity of scheme; prompt sensitivity (fix wording/examples/temperature); rating agreement across people/models/runs; hallucination check (trace claims to source text).

Risks: reproducibility (lock model version); data privacy; training-data bias; authorship (AI is not author; researcher is responsible); **causal boundary** — LLMs do not replace design/experiments for identification.

## 13.5 What to report in Methods

Model name/version and access date; full prompts and fixed output format; sampling unit/size and human review ratio; agreement metrics; known limits/biases/applicability.

## 13.6 Essay cue

Define LLM for research; explain why management needs them; describe at least two methods (e.g., coding + lit assist); give the workflow; list reliability/ethics reporting items; state the causal boundary.

<div class="rev">

**Revision — Ch 13**

- Promptable pretrained text models.
- Useful for coding/sentiment/topics/synthesis.
- Pilot, human validation, lock version/prompts.
- Report agreement and limits.
- Association/interpretation ≠ causal identification.

</div>

---

# 14. Assignments and research proposal logic

*Assignments pptx + syllabus presentation rules*

## 14.1 The story

The course does not only teach methods in the abstract. You practice reading papers and designing a study — even when you do not collect real data.

## 14.2 Reading summary questions

1. What research question is asked?  
2. What are the real contributions?  
3. Why would a top journal accept it?  
4. What are the strengths?  
5. What makes a good theory (your view)?

## 14.3 Research proposal (plan only)

Short empirical proposal: literature review; theoretical grounds/contributions; clear hypotheses or RQ; sample and measures; **proposed analysis in detail**. No actual data collection or analysis is expected for the course proposal exercise.

Team presentations: interactive oral presentation of the proposal (syllabus: ~20 minutes; later schedule uses 10+10 presentation/Q&A blocks). No written report required unless the team chooses slides. Final sessions: proposal presentations, reflections, final exam.

## 14.4 Essay / oral cue

Walk RQ → theory → hypotheses → sample/measures → analysis plan; for each hypothesis, say what result would support it; state limits (e.g., planned correlation ≠ proof of cause).

<div class="rev">

**Revision — Ch 14**

- Read papers with the five summary questions.
- Proposal = clear plan, not finished empirics.
- Say who, how many, how, which measures, which tests.
- State what supports each prediction.

</div>

---

# Appendix. Assigned papers map

RAR `Papers to read this semester` (19 PDFs). Pairings follow the syllabus:

| File theme | Session theme |
|---|---|
| Wellman et al. multimethod AMJ editors’ piece | 1 |
| Whetten; Sutton & Staw; Weick; DiMaggio; Davis; Tihanyi | 2 |
| Li & Tang hubris / discretion | 3 |
| Li, Yi & Cui emerging-market internationalization | 4 |
| Jia et al. AI & creativity experiment | 5 |
| Chatterjee & Hambrick CEO narcissism | 6 |
| Jeong et al. female strategic leadership | 7 |
| Bai & Ru carbon emissions trading | 8 |
| Flammer CSR RDD | 9 |
| Martin et al. data privacy | 10 |
| Bednar & Brown organizational ghosts | 11 |
| Su, Gao & Tan optimal distinctiveness | 12 |
| Yang et al. geopolitical supply chains | 13 |

**Could not fully text-extract (likely scans):** Whetten (2.1) and Davis (2.5). Their arguments are still taught in `PPT 2.pdf`.

---

## Brief note on the sample final paper (structure only)

Visible exam style: 4 essays × 25 points. Examples of deep prompts — **not** a content priority list:

- Mediation via Baron & Kenny + Sobel + bootstrap → use **Ch 3**  
- EFA vs CFA → use **Ch 4**  
- Write Results from paper info (ESG / geopolitical tension MNEs; tables may be incomplete in the photo) → use **Skill S** + hypothesis logic from whatever text/table you see  

Any week can be examined at this depth. Study every chapter.

---

<div class="page-break"></div>

# Cheatsheet + table of contents (last A4 page)

*Titles match book chapters. Equal weight: any week can be a 25-point essay.*

| Ch | Topic | Essay core |
|---|---|---|
| **S** | Results tables | Coef + SE/stars + R² + N + FE; interaction=moderation; supported/not; practice on Synthetic Tables A–C only |
| **1** | Empirical intro | Construct≠variable; IV/DV/Med/Mod; TT vs TB; common design failures |
| **2** | Theory & design | Whetten What/How/Why/boundaries; theory≠data/list/diagram/H/review; Davis interesting vs Tihanyi important |
| **3** | Survey / Med / Mod | Frame>n; α/validity; Baron&Kenny a,b,c′; Sobel vs bootstrap CI; product-term moderation |
| **4** | SEM / EFA–CFA | Measurement vs structure; EFA explores / CFA confirms; CFI/RMSEA; SEM≠causation; large N |
| **5** | Experiments | Random assignment; quasi/natural/naturalistic; internal validity threats; Hawthorne |
| **6** | Panels | Within variation; FE vs RE; cluster SE; FE≠all endogeneity |
| **7** | Endogeneity / IV | Omitted/simultaneity/ME; Z relevance+exclusion; 2SLS |
| **8** | DiD | ΔΔ; parallel trends; Treat×After β₃; pre-trend leads; TWFE |
| **9** | RDD | Cutoff jump; sharp/fuzzy; density & covariate tests; local effect |
| **10** | Event study | AR/CAR; estimation vs event window; market model; confounders |
| **11** | Qualitative / GT | Thick description; theoretical sampling; coding stages; saturation |
| **12** | Case study | How/why; triangulation; protocol; chain of evidence; analytic generalization |
| **13** | LLMs | Prompts; coding/lit assist; human validation; report version/prompts/agreement; not causal ID |
| **14** | Assignments | Five reading Qs; proposal plan without real data |

**Causal toolkit:** Experiment → RDD → IV → DiD → FE panel → OLS association.  
**Measurement toolkit:** Construct → indicators → reliability (α) → validity → watch common method bias.  
**Theory toolkit:** Mechanism (why) + boundaries + falsifiability + importance.

*End of course summary book.*
