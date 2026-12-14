"""Practice exam questions with model answers, one section per chapter.

Same markup rules as content.py. Each item is (question, blocks, from_past_exam).
"""

ESG_TABLE = [
    ["Variable", "Model 1", "Model 2", "Model 3", "Model 4"],
    ["Media-reported interstate tension", "", "0.142*** (0.031)", "0.118*** (0.032)", "0.151*** (0.033)"],
    ["Conflict history (home–host)", "0.065 (0.048)", "0.058 (0.047)", "0.049 (0.047)", "0.057 (0.047)"],
    ["Ongoing interstate conflict", "−0.090 (0.061)", "−0.084 (0.060)", "−0.082 (0.060)", "−0.071 (0.060)"],
    ["Tension × Conflict history", "", "", "0.087** (0.029)", ""],
    ["Tension × Ongoing conflict", "", "", "", "−0.104* (0.046)"],
    ["Controls (size, ROA, leverage, subsidiary age)", "Yes", "Yes", "Yes", "Yes"],
    ["Subsidiary and year fixed effects", "Yes", "Yes", "Yes", "Yes"],
    ["Observations (subsidiary-years)", "8,412", "8,412", "8,412", "8,412"],
    ["Within R²", "0.21", "0.23", "0.24", "0.24"],
]

QA_INTRO = (
    "The final exam has four essay questions worth 25 points each. Past papers mix three kinds of question: "
    "<b>explain a method</b> (for example, “Introduce how to use Baron and Kenny’s method to test mediation, and "
    "explain the functions of Sobel’s test and bootstrapping”), <b>compare two methods</b> (“What are the "
    "differences between EFA and CFA?”), and <b>write a Results section</b> from a paper’s title, hypotheses, data "
    "and table. The questions below follow the same style, at least three per chapter. Questions marked "
    "<b>[past exam]</b> appeared in the 2025–2026 paper. A good essay answer usually has five parts: a definition, "
    "why the method is needed, the steps or the key assumption, how to test or read the result, and a short "
    "example from the course. The model answers are written in that order and are about the length you can write "
    "in the exam."
)

QA = [
    ("Chapter R · Reading results of the models", [
        ("What do a coefficient, its standard error, the p-value and the stars tell you? How do you decide "
         "whether a hypothesis is supported?", [
            ("p", "The <b>coefficient</b> is the expected change in the dependent variable when the predictor rises by "
                  "one unit, holding the other variables constant. Its sign shows the direction and its size shows "
                  "how much, in the units of the variables. The <b>standard error</b> shows how precise the estimate "
                  "is: a smaller SE means a more precise estimate. Dividing the coefficient by its SE gives the "
                  "t-value. The <b>p-value</b> is the probability of getting an estimate this far from zero if the "
                  "true effect were zero. <b>Stars</b> are a shortcut for p-value thresholds: * p &lt; .05, "
                  "** p &lt; .01, *** p &lt; .001 (sometimes † p &lt; .10). Stars do not measure the size or "
                  "importance of an effect."),
            ("p", "A hypothesis is supported when the coefficient has the predicted sign <i>and</i> is significant "
                  "at the chosen level (usually p &lt; .05). A significant coefficient with the wrong sign means the "
                  "hypothesis is not supported. A non-significant result does not prove that there is no effect; it "
                  "means the data cannot distinguish the effect from zero. Finally, check the practical size and the "
                  "95% confidence interval, and remember that only the design, not the stars, allows a causal claim."),
        ], False),
        ("A table shows Model 1 (controls), Model 2 (adds X) and Model 3 (adds X × Z). Explain how to read a "
         "moderation result in such a table.", [
            ("p", "First read Model 2: the coefficient of X tests the main-effect hypothesis, and ΔR² shows how much "
                  "X adds beyond the controls. Then read Model 3. The key number is the coefficient of the product "
                  "term X × Z. If it is significant, Z moderates the effect of X. A positive sign means the effect of X "
                  "becomes stronger as Z rises (enhancing); a negative sign means it becomes weaker (buffering) or "
                  "even reverses. A significant ΔR² for Model 3 confirms that the interaction improves the model."),
            ("p", "In Model 3, the main effect of X no longer means “the effect of X in general.” It is the effect of "
                  "X when Z equals zero, which is the average of Z if Z was centered or standardized. To explain the "
                  "result, compute <b>simple slopes</b>: the effect of X at low (−1 SD) and high (+1 SD) Z equals "
                  "b<sub>X</sub> ± b<sub>X×Z</sub>. In the synthetic table of Chapter R this gives 0.31 − 0.22 = 0.09 "
                  "at low autonomy and 0.31 + 0.22 = 0.53 at high autonomy. A plot of these two lines makes the "
                  "moderation visible."),
        ], False),
        ("Write the “Results” section according to the following information of a paper. <b>Title:</b> ESG as a "
         "nonmarket strategy to cope with geopolitical tension: empirical evidence from multinationals’ ESG "
         "performance. <b>H1:</b> As media-reported interstate tension between its home and host countries "
         "increases, a foreign MNE’s host-country subsidiary will enhance its ESG performance. <b>H2:</b> If its home "
         "country has a history of conflict with its host country, a subsidiary of a foreign MNE will enhance its ESG "
         "performance even more in the wake of media-reported interstate tension. <b>H3:</b> If its home and host "
         "countries are already involved in interstate conflict, the relationship between media-reported interstate "
         "tension and an MNE subsidiary’s ESG activities will diminish. <b>Data:</b> Refinitiv Eikon ESG data on "
         "foreign subsidiaries of publicly traded MNEs. The results are in the table below (numbers are synthetic, "
         "made up for practice).", [
            ("caption", "Practice Table Q · Dependent variable: subsidiary ESG score (standardized) · fixed-effects regressions"),
            ("table", (ESG_TABLE, [55, 30, 30, 30, 30], 1)),
            ("note", "Notes: standard errors clustered by subsidiary in parentheses. * p &lt; .05; ** p &lt; .01; "
                     "*** p &lt; .001. Tension is standardized; conflict history and ongoing conflict are 0/1 dummies."),
            ("p", "<i>Model answer.</i> “Table Q reports fixed-effects regressions of subsidiary ESG performance on "
                  "media-reported interstate tension, using 8,412 subsidiary-year observations from Refinitiv Eikon. "
                  "All models include subsidiary and year fixed effects and controls for firm size, ROA, leverage and "
                  "subsidiary age, and standard errors are clustered by subsidiary. Model 1 contains only the control "
                  "variables and the two conflict dummies; neither conflict dummy is significant."),
            ("p", "Hypothesis 1 predicts that interstate tension increases a subsidiary’s ESG performance. In Model 2, "
                  "the coefficient of media-reported tension is positive and significant (b = 0.142, SE = 0.031, "
                  "p &lt; .001): a one standard deviation increase in tension is associated with a 0.14 standard "
                  "deviation increase in the ESG score. Within R² rises from 0.21 to 0.23. Hypothesis 1 is supported."),
            ("p", "Hypothesis 2 predicts that a history of conflict strengthens this relation. In Model 3, the "
                  "interaction between tension and conflict history is positive and significant (b = 0.087, "
                  "SE = 0.029, p &lt; .01). The effect of tension is 0.118 for subsidiaries without a conflict history "
                  "and 0.118 + 0.087 = 0.205 for those with one. Hypothesis 2 is supported."),
            ("p", "Hypothesis 3 predicts that ongoing conflict weakens the relation. In Model 4, the interaction "
                  "between tension and ongoing conflict is negative and significant (b = −0.104, SE = 0.046, "
                  "p &lt; .05). The effect of tension falls from 0.151 without ongoing conflict to 0.151 − 0.104 = "
                  "0.047 when the countries are already in conflict. Hypothesis 3 is supported. Overall, the results "
                  "suggest that subsidiaries use ESG as a nonmarket strategy when tension rises, especially when "
                  "there is a history of conflict, but much less once open conflict has begun.”"),
            ("p", "<i>Why this answer earns marks:</i> it states the data, sample, model and fixed effects first; it "
                  "takes each hypothesis in order; it gives b, SE and p for the key coefficient; it explains the size "
                  "and the interaction in words; and it ends each paragraph with “supported” or “not supported.” In "
                  "a full paper you would also mention descriptive statistics, correlations or VIFs, and robustness "
                  "checks."),
        ], True),
    ]),
    ("Chapter 1 · Introduction to empirical research", [
        ("What is the difference between a construct and a variable? Explain with an example, and explain what an "
         "operational definition is.", [
            ("p", "A <b>construct</b> is an abstract idea that cannot be observed directly, such as academic ability, "
                  "job satisfaction or socioeconomic status. A <b>variable</b> is something we can measure and give a "
                  "number. Research links the two: socioeconomic status (construct) can be measured by income and job "
                  "prestige (variables); academic ability by math and language test scores; achievement by grades "
                  "and years of schooling. Propositions describe relations between constructs; hypotheses describe "
                  "relations between variables."),
            ("p", "An <b>operational definition</b> states exactly how a variable is measured. Even a simple variable "
                  "like age can be measured by guessing, checking an ID card, asking the number of years, or asking for "
                  "an age group, and each choice gives a different variable. A good operational definition matches "
                  "the construct, is clear enough for others to repeat, and keeps the unit and level of analysis "
                  "consistent. When the measure does not match the construct, the study tests something different from "
                  "what the hypothesis claims."),
        ], False),
        ("Describe the roles variables can play in a research model and the types of measurement scale.", [
            ("p", "The <b>independent variable</b> is the proposed cause and the <b>dependent variable</b> is the "
                  "outcome. A <b>mediator</b> lies between them and explains how or why X affects Y (X → M → Y). A "
                  "<b>moderator</b> is a context that changes the strength or direction of the X–Y relation. "
                  "<b>Control variables</b> represent alternative explanations that we want to hold constant. Causal "
                  "paths can be direct, indirect (through a mediator) or reciprocal (X and Y affect each other)."),
            ("p", "Variables also differ in their scale. <b>Categorical</b> variables are binary (yes/no) or nominal "
                  "(categories without order, such as industry). <b>Ordinal</b> variables have an order but unequal "
                  "distances, such as a Likert scale. <b>Metric</b> variables are interval (equal distances, no true "
                  "zero, such as temperature in °C) or ratio (equal distances and a true zero, such as sales). The "
                  "scale decides which statistics and models are appropriate."),
        ], False),
        ("What are common reasons why reviewers reject empirical papers in management journals?", [
            ("p", "The course lists recurring problems. The research question is vague, or there are too many "
                  "poorly defined constructs. Hypotheses are stated without theory explaining <i>why</i> they should "
                  "hold. Measures do not match the constructs. Cross-sectional data are used to make causal claims. "
                  "Important control variables are missing, so alternative explanations remain open. There is no "
                  "clear sampling plan. All variables come from the same respondent at the same time, which creates "
                  "<b>common method variance</b>. Finally, conclusions go beyond what the results show."),
            ("p", "Top journals such as AMJ accept only about 10–12% of submissions, and their best-paper awards "
                  "reward an important problem, strong theory and rigorous methods. The list above is therefore a "
                  "useful checklist: before submitting, check that the question is clear, every construct has a "
                  "matching measure, every hypothesis has a reason, and the design fits the claim."),
        ], False),
    ]),
    ("Chapter 2 · Theory development and research design", [
        ("According to Whetten (1989), what are the building blocks of a theory, and what counts as a theoretical "
         "contribution?", [
            ("p", "Whetten names four elements. <b>What</b>: which factors (constructs) belong in the explanation; "
                  "the list should be complete but parsimonious. <b>How</b>: how the factors are related, often shown "
                  "as arrows in a model. <b>Why</b>: the psychological, economic or social logic that explains the "
                  "relations; this is the heart of theory. <b>Who, where, when</b>: the boundary conditions that limit "
                  "where the theory applies."),
            ("p", "A contribution changes our understanding in one of these elements: it adds or removes factors, "
                  "changes how they are related, challenges the logic behind a relation, or shows new boundary "
                  "conditions, often by adding moderators. Simply applying an old theory to a new setting is not "
                  "enough unless the setting changes the theory. Reviewers ask: What is new? So what? Why so? Is it "
                  "well done? Why now? Who cares? Upper echelons theory is an example: executives’ values and "
                  "cognition, visible in age or education, shape their interpretation of situations, their strategic "
                  "choices and finally firm performance."),
        ], False),
        ("Sutton and Staw (1995) explain what theory is not. Summarize their argument and the replies of Weick "
         "and DiMaggio.", [
            ("p", "Sutton and Staw list five things that are often presented as theory but are not: references to "
                  "earlier work, data, lists of variables or constructs, diagrams, and hypotheses. Each can support a "
                  "theory, but none of them explains <i>why</i> a relation exists. A paper full of citations, boxes "
                  "and arrows can still have no theory if it never gives the underlying logic."),
            ("p", "Weick replies that theorizing is a process: imperfect steps such as lists, diagrams and "
                  "hypotheses are approximations on the way to a theory and still have value. DiMaggio adds that "
                  "theory has several roles, such as generalization, explanation and enlightenment, so we should not "
                  "judge all theory by one standard. Together, the three papers teach that a good paper must explain "
                  "why, while accepting that theory grows step by step."),
        ], False),
        ("What makes a good research question, and how does the research question guide the choice of research "
         "design?", [
            ("p", "A good research question is interesting to you and to others, neither too broad nor too narrow, "
                  "feasible with your time and resources, and answerable with available data. Davis (1971) adds that "
                  "interesting theories deny an assumption the audience takes for granted, and Tihanyi (2020) adds "
                  "that the question should also be important for organizations and society, not only surprising."),
            ("p", "The question then points to the design. A new, poorly understood issue calls for exploratory, "
                  "often qualitative research. A question about how common something is calls for description, "
                  "usually a survey. A causal question calls for an experiment or a quasi-experimental design. The "
                  "design steps follow: define the purpose, specify the concepts, choose the method, decide how to "
                  "measure, decide whom to study, collect and analyze the data, and report. A proposal covers the "
                  "problem, literature, subjects, measurement, data collection, analysis, schedule, budget and "
                  "ethics review."),
        ], False),
    ]),
    ("Chapter 3 · Surveys, measurement, mediation and moderation", [
        ("Introduce how to use the Baron and Kenny (1986) method to test the mediation effect, and explain the "
         "functions of Sobel’s test and the bootstrapping method in mediation testing.", [
            ("p", "A mediator (Me) explains how or why X affects Y. Baron and Kenny test it with three regressions. "
                  "(1) Regress Y on X: Y = cX. The total effect c should be significant, because there must be a "
                  "relation to mediate. (2) Regress the mediator on X: Me = aX. The coefficient a must be "
                  "significant. (3) Regress Y on X and Me together: Y = c′X + bMe. The mediator must be significant "
                  "(b), and the direct effect c′ must be smaller or less significant than c. If c′ becomes "
                  "non-significant, the mediation is full; if it only becomes smaller, it is partial. The method "
                  "assumes that Y does not cause Me, and a strong case needs a causal argument, ideally with X "
                  "manipulated and Me measured after X and before Y. Example: hopefulness mediates the relation "
                  "between social support and well-being in 99 adolescents."),
            ("p", "The steps show a pattern but do not test the indirect effect itself. <b>Sobel’s test</b> does: it "
                  "tests whether the indirect effect a × b is significantly different from zero, that is, whether the "
                  "X–Y relation is significantly reduced when the mediator is included. It is more accurate than the "
                  "steps, but it assumes that a × b is normally distributed, so it has low power and needs large "
                  "samples (about 1,000 for a small effect, 100 for a medium, 50 for a large effect)."),
            ("p", "The <b>bootstrapping</b> method (Preacher and Hayes, 2004) solves this. It draws thousands of "
                  "samples with replacement from the data, computes a × b in each, and uses their distribution to "
                  "build a confidence interval. If the 95% interval does not contain zero, the indirect effect is "
                  "significant. Bootstrapping does not need the normality assumption and has more power, so it is now "
                  "the preferred way to report mediation."),
        ], True),
        ("What is the difference between mediation and moderation? Explain the steps to test a moderation effect.", [
            ("p", "A mediator answers <i>how</i> or <i>why</i> X affects Y: it lies on the causal path (X → Me → Y). "
                  "A moderator answers <i>when</i> or <i>for whom</i>: it changes the strength or direction of the "
                  "X–Y relation. Statistically, moderation is an interaction. It can be enhancing (the effect becomes "
                  "stronger), buffering (weaker) or antagonistic (reversed). Example: the relation between unhelpful "
                  "social support and depression may be stronger for women than for men."),
            ("p", "Steps: (1) choose the moderator and the type of interaction in advance, from theory. (2) Code "
                  "categorical variables as dummies (number of levels minus one). (3) Center or standardize "
                  "continuous variables to reduce collinearity with the product term. (4) Create the product X × Z. "
                  "(5) Run a hierarchical regression: X and Z first, then add the product. (6) Test whether the product "
                  "is significant and R² increases significantly. (7) Interpret the main effects only in the full "
                  "model, as effects at the average of the other variable. (8) Plot simple slopes at low, medium and "
                  "high levels of the moderator. Do not split a continuous variable into groups for ANOVA."),
        ], False),
        ("Explain reliability and validity. How are they related, and how can each be assessed?", [
            ("p", "Every observed score is the true score plus measurement error. <b>Reliability</b> is the "
                  "consistency of a measure, its freedom from random error. It is assessed by test–retest (the same "
                  "test twice), parallel forms (two equivalent versions) and internal consistency, usually Cronbach’s "
                  "alpha: .80 or above is acceptable, .70–.80 marginal, below .70 questionable."),
            ("p", "<b>Validity</b> is whether the measure captures the construct it claims to measure. Content "
                  "validity: the items cover all parts of the construct. Face validity: the measure looks right to "
                  "respondents. Convergent validity: it correlates with other measures of the same construct. "
                  "Discriminant validity: it does not correlate with measures of unrelated constructs. Criterion "
                  "validity: it predicts a relevant outcome. Factor analysis is a key tool for construct validation."),
            ("p", "The two are linked in one direction. An unreliable measure cannot be valid, because random noise "
                  "hides true differences. But a reliable measure is not automatically valid: a scale can give the "
                  "same answer every time and still measure the wrong thing. If a measure is valid, it must be "
                  "reliable."),
        ], False),
        ("Describe the main steps and risks in designing a survey, from sampling to nonresponse.", [
            ("p", "A survey moves through six stages: research question, instrument, sampling, fieldwork, data "
                  "preparation and analysis. Sampling links the population, the sampling frame and the sample; a "
                  "sample can only represent its frame. Probability sampling (simple random, stratified, cluster, "
                  "systematic) allows generalization and margins of error; convenience, quota and snowball samples "
                  "are only for pilots or hard-to-reach groups. Larger samples reduce random error (±5% at n = 400, "
                  "±3% at 1,000) but do not fix a bad frame or bad questions."),
            ("p", "The instrument should use several items per construct and avoid leading, double-barreled and "
                  "loaded questions and incomplete answer options. Order matters: easy questions first, sensitive "
                  "ones late, demographics last. The mode (online, phone, mail, face-to-face) affects cost and "
                  "response. Nonresponse is a problem when non-responders differ from responders; reminders, "
                  "incentives, comparing early and late responders, and weighting reduce it. Ethics requires consent, "
                  "privacy, no harm and honest reporting."),
        ], False),
    ]),
    ("Chapter 4 · Structural equation modeling, EFA and CFA", [
        ("What are the differences between exploratory factor analysis (EFA) and confirmatory factor analysis "
         "(CFA)?", [
            ("p", "Both methods study how observed items reflect underlying factors, but they start from different "
                  "positions. <b>EFA</b> is exploratory. It “takes what the data give you”: the researcher does not "
                  "fix the number of factors or which items load on which factor. Every item may load on every factor, "
                  "and the analysis searches for a structure or reduces many items to a few components. It is used "
                  "when theory is weak, for example when developing a new scale."),
            ("p", "<b>CFA</b> is confirmatory. The researcher specifies the structure a priori from theory or earlier "
                  "research: the number of factors, which items load on which factor (other loadings are fixed to "
                  "zero), and whether the factors are correlated. CFA then tests how well the data fit this structure "
                  "with χ² and fit indices (CFI above .90–.95, RMSEA below .08, SRMR below .05), and tests each "
                  "loading with a critical ratio. It is part of SEM: the measurement model."),
            ("p", "In short: EFA generates a hypothesis about structure and CFA tests one. EFA has no overall fit "
                  "test; CFA does. EFA is data-driven; CFA is theory-driven. Example: in CFA we can state that items "
                  "S1–S4 measure academic self-esteem and S5–S8 relationship self-esteem, with the two factors "
                  "correlated, and test whether this model fits. A common practice is EFA in a pilot sample and CFA "
                  "in the main sample."),
        ], True),
        ("Explain the four steps of SEM: specification, identification, estimation and evaluation.", [
            ("p", "<b>Specification</b>: draw the hypothesized model and turn it into equations, one for each "
                  "dependent variable, for example S1 = λ1 × Academic self-esteem + e1. Decide which parameters are free "
                  "and which are fixed. <b>Identification</b>: check that the model can be solved. Degrees of freedom "
                  "= p(p + 1)/2 unique variances and covariances minus estimated parameters. With four items, 10 − 8 = "
                  "2 df. Over-identified models (df > 0) can be tested; just-identified models (df = 0) cannot test "
                  "fit; under-identified models cannot be estimated. Each factor needs at least three indicators and a "
                  "fixed scale."),
            ("p", "<b>Estimation</b>: usually maximum likelihood, which chooses the parameters that make the "
                  "model-implied covariance matrix Σ(θ) as close as possible to the sample matrix S. "
                  "<b>Evaluation</b>: first overall fit (χ² should be non-significant; CFI > .90, RMSEA &lt; .08, "
                  "SRMR &lt; .05). If the model fits, test each parameter with its critical ratio (estimate ÷ SE, read as "
                  "z). If it does not fit, do not interpret the parameters."),
        ], False),
        ("How do you compare two SEM models? Explain nested models and the χ² difference test.", [
            ("p", "Two models are <b>nested</b> when one is a restricted version of the other: it has the same "
                  "variables but some parameters are fixed, usually to zero. In the course example, Model 1 has only "
                  "the indirect path from illness perceptions through coping to depression, while Model 2 also has the "
                  "direct path. Model 1 is nested in Model 2. The nested model always has a higher χ² (worse fit) and "
                  "more degrees of freedom."),
            ("p", "The <b>χ² difference test</b> computes Δχ² = χ²(nested) − χ²(target) and Δdf = df(nested) − "
                  "df(target). If Δχ² is significant, the larger model fits better; with Δdf = 1 the critical value is "
                  "3.84 at p &lt; .05. If it is not significant, the simpler model is preferred because it explains the "
                  "data equally well with fewer parameters. Models that are not nested cannot use this test; they are "
                  "compared with AIC, BIC or ECVI, and the model with the smaller value fits better."),
        ], False),
        ("What are the main limitations of SEM?", [
            ("p", "SEM is a confirmatory approach: it needs established theory, and changing the model after looking "
                  "at the data turns it into exploration. SEM is correlational: the arrows show hypothesized "
                  "directions, but only the research design can show cause; SEM can, however, be used with "
                  "experimental data to test mediation. The biggest practical limit is sample size: stable estimates "
                  "need about 200 cases for a small to medium model, or at least 10 cases per estimated parameter. "
                  "Finally, a sophisticated technique does not repair a weak design or poor measures."),
        ], False),
    ]),
    ("Chapter 5 · Experiments and threats to validity", [
        ("Describe the classical experimental design and the role of randomization.", [
            ("p", "The classical experiment has three pairs of elements: an independent variable (the treatment) and "
                  "a dependent variable; a pretest and a posttest; and an experimental group and a control group. "
                  "The steps are: form at least two groups, assign people to them at random, measure the outcome, give "
                  "the treatment to the experimental group only, and measure again. The effect is the difference in "
                  "change between the two groups."),
            ("p", "<b>Random assignment</b> is the core. It makes the groups equal on average in every characteristic, "
                  "measured or not, so the only systematic difference is the treatment. That is why experiments give "
                  "the strongest basis for causal claims. Matching can support randomization in small samples, and "
                  "double-blind procedures, where neither participants nor experimenters know who is treated, guard "
                  "against the Hawthorne effect and experimenter expectations."),
        ], False),
        ("What are the threats to internal validity? Give at least five with short explanations.", [
            ("p", "Internal validity asks whether the treatment really caused the observed change. <b>History</b>: an "
                  "outside event during the study affects the outcome. <b>Maturation</b>: participants change over time "
                  "by themselves (they learn, grow tired). <b>Testing</b>: the pretest changes behavior, as in the "
                  "Hawthorne effect. <b>Instrumentation</b>: the measure or the observers change between pretest and "
                  "posttest. <b>Regression to the mean</b>: groups chosen for extreme scores move toward the average "
                  "anyway. <b>Selection bias</b>: groups differ from the start. <b>Attrition</b>: people drop out "
                  "unevenly, so the remaining groups are no longer comparable."),
            ("p", "Other threats come from contact between groups: <b>diffusion</b> (the control group learns about "
                  "the treatment), <b>compensation</b> (the control group receives something extra), <b>compensatory "
                  "rivalry</b> (the control group works harder) and <b>demoralization</b> (it gives up). Placebo and "
                  "expectancy effects (Pygmalion) also matter. A control group with random assignment removes most of "
                  "these threats, because they affect both groups equally."),
        ], False),
        ("Compare true experiments, quasi-experiments, natural experiments and naturalistic experiments. What is "
         "external validity?", [
            ("p", "A <b>true experiment</b> has random assignment and a control group, in the lab or in the field. A "
                  "<b>quasi-experiment</b> lacks full random assignment; for example, one branch adopts TQM and another "
                  "does not, so other differences between branches may explain the result. A <b>natural "
                  "experiment</b> is caused by events outside the researcher’s control, such as a new law or a "
                  "disaster, and the researcher evaluates it afterwards. A <b>naturalistic experiment</b> is arranged by "
                  "the researcher in a real setting, such as sending matched job applicants to test discrimination."),
            ("p", "<b>External validity</b> is whether the result generalizes to other people, settings, times and "
                  "measures. Lab experiments with students, sensitization by the pretest and narrow measures limit it. "
                  "Experiments are strong on internal validity and easy to replicate, but they can feel artificial; "
                  "field experiments improve realism at the cost of some control."),
        ], False),
    ]),
    ("Chapter 6 · Longitudinal research and panel data", [
        ("What are panel data, and why do researchers use them? Compare them with time series and pooled cross "
         "sections.", [
            ("p", "<b>Panel data</b> follow the same units (people, firms, countries) over several periods, giving "
                  "observations X<sub>it</sub> and Y<sub>it</sub> for unit i at time t. <b>Time series</b> have many "
                  "periods for one or a few units, such as a stock price. <b>Pooled cross sections</b> draw a new "
                  "independent sample in each period, such as repeated social surveys, so the same units are not "
                  "followed."),
            ("p", "Researchers use panels to describe change within units (careers, firm growth), to get better "
                  "estimates of trends, and to move closer to causal analysis. Their main advantage is control for "
                  "<b>unobserved heterogeneity</b>: stable hidden traits such as culture or management practices can "
                  "be removed with fixed effects, and common shocks can be removed with time effects. Drawbacks "
                  "include data collection costs, attrition in individual panels and correlation between units in "
                  "macro panels."),
        ], False),
        ("Explain the fixed-effects and random-effects models and how to choose between them.", [
            ("p", "The <b>fixed-effects</b> model gives each unit its own intercept: Y<sub>it</sub> = α<sub>i</sub> + "
                  "βX<sub>it</sub> + u<sub>it</sub>. It uses only variation within units over time, so all stable "
                  "unit characteristics are controlled, even unmeasured ones. β means: for a given unit, when X "
                  "increases by one over time, Y changes by β. FE allows the unit effects to be correlated with X. "
                  "The cost is that time-invariant variables, such as gender or country of origin, cannot be "
                  "estimated."),
            ("p", "The <b>random-effects</b> model assumes the unit effects are random and uncorrelated with X. "
                  "If true, RE is more efficient, can include time-invariant variables and generalizes beyond the "
                  "sample. If false, its estimates are biased. The <b>Hausman test</b> compares the two: the null "
                  "hypothesis is that the difference in coefficients is not systematic (RE is consistent). If "
                  "p &lt; .05, use fixed effects. In the course example χ² = 484, p &lt; .001, so FE was chosen. "
                  "The Breusch–Pagan LM test then decides between RE and pooled OLS, and <i>testparm i.year</i> "
                  "tests whether time fixed effects are needed."),
        ], False),
        ("You run <i>xtreg ln_gdppc ln_trade ln_labor, fe robust</i>. Explain how to read the output.", [
            ("p", "The header gives the number of observations (2,772) and groups (126 countries). Prob > F below .05 "
                  "means the predictors are jointly significant. Of the three R² values, the <b>within R²</b> (0.63) "
                  "is the relevant one for fixed effects: it shows how much of the change inside countries is "
                  "explained. corr(u_i, Xb) shows the correlation between country effects and predictors, which FE "
                  "allows."),
            ("p", "The coefficient of ln_trade is 0.36 with p &lt; .001. Because both variables are logged, it is an "
                  "elasticity: when a country’s trade rises by 1% over time, its GDP per capita rises by about 0.36%. "
                  "ln_labor (0.05, p = .74) is not significant. <i>Robust</i> gives standard errors adjusted for 126 "
                  "clusters. <b>rho</b> = 0.99 means that 99% of the variance in the outcome comes from differences "
                  "between countries. After adding year fixed effects, the trade coefficient falls to 0.24, showing "
                  "that common shocks were part of the first estimate."),
        ], False),
    ]),
    ("Chapter 7 · Endogeneity and instrumental variables", [
        ("What is endogeneity? Explain its three main sources with examples.", [
            ("p", "<b>Endogeneity</b> means that an explanatory variable is correlated with the error term. OLS "
                  "estimates then become biased and inconsistent, and a larger sample does not help. The three main "
                  "sources are:"),
            ("p", "<b>Omitted variables</b>: a variable that affects Y and is correlated with X is left out, often "
                  "because it cannot be measured. Example: managerial ability raises both firm size and CEO pay, so "
                  "the effect of size on pay is overstated. The bias equals the omitted variable’s effect on Y times "
                  "its relation with X. <b>Simultaneity</b> (reverse causality): X and Y affect each other. Example: "
                  "antitakeover provisions may lower firm value, or low-value firms may adopt them. <b>Measurement "
                  "error</b>: proxies such as book debt for market debt measure X with error; error in X biases the "
                  "coefficient toward zero, while error in Y mainly reduces precision."),
            ("p", "Remedies either use exogenous variation (instrumental variables, DiD, RDD) or rely on modeling "
                  "assumptions (fixed effects, matching, measurement-error models)."),
        ], False),
        ("What is an instrumental variable? Explain the two conditions and how two-stage least squares works.", [
            ("p", "An <b>instrument</b> z is a variable that moves the endogenous X but has no other path to Y. It must "
                  "satisfy two conditions. <b>Relevance</b>: z is correlated with X after the controls; this is "
                  "tested in the first stage, usually with the F-statistic (weak instruments give biased results). "
                  "<b>Exclusion</b>: z affects Y only through X and is uncorrelated with the error; this cannot be "
                  "tested statistically and must be argued from theory and institutional knowledge."),
            ("p", "<b>Two-stage least squares</b>: in stage one, regress X on z and the controls and save the predicted "
                  "values X̂, which contain only the variation caused by z. In stage two, regress Y on X̂ and the "
                  "controls; the coefficient of X̂ is the IV estimate. Use the built-in command, because running the "
                  "stages by hand gives wrong standard errors. More instruments are not always better, and lagged "
                  "variables are weak instruments when the hidden problem persists over time."),
        ], False),
        ("Explain the instrument used by Bennedsen et al. (2007) and why it is convincing.", [
            ("p", "The question is whether appointing a family member as CEO hurts firm performance. OLS is biased "
                  "because families that choose a family heir may differ in hidden ways, for example in the firm’s "
                  "prospects. The instrument is the <b>gender of the departing CEO’s first-born child</b>."),
            ("p", "Relevance: families whose first child is a son are more likely to pass the CEO position to a "
                  "family member, which can be shown in the first stage. Exclusion: the gender of a first-born child "
                  "is essentially random and should not affect firm performance except through the succession "
                  "decision. The IV estimate shows that family succession reduces performance, and the effect is "
                  "larger than the OLS estimate, suggesting that OLS hid part of the negative effect."),
        ], False),
        ("How do fixed effects help with endogeneity, and what can they not solve?", [
            ("p", "Fixed effects remove every characteristic of a unit that does not change over time. Firm fixed "
                  "effects control for stable culture, founding conditions or management style; industry fixed effects "
                  "for stable industry traits; year fixed effects for shocks common to all firms, such as a crisis. If "
                  "the omitted variable behind the endogeneity is one of these stable factors, fixed effects remove the "
                  "bias without needing to measure it."),
            ("p", "They cannot solve three problems. First, omitted variables that <i>change over time</i> within a "
                  "unit, such as a new CEO’s ability, remain in the error term. Second, they do not fix simultaneity: "
                  "if Y affects X in the same year, the within-unit relation is still biased. Third, measurement error "
                  "can become worse, because removing the stable part of X leaves a larger share of noise. That is why "
                  "the course lists fixed effects among methods that rely on modeling assumptions, while IV, DiD and RDD "
                  "rely on a clear source of exogenous variation."),
        ], False),
    ]),
    ("Chapter 8 · Difference-in-differences", [
        ("Explain the logic of the difference-in-differences method and its key assumption.", [
            ("p", "DiD estimates the effect of a policy or event by comparing the change in a treated group with the "
                  "change in a control group over the same period. A simple before–after comparison mixes the effect "
                  "with general time trends; a simple treated–untreated comparison mixes it with permanent group "
                  "differences. DiD removes both: Effect = (Y<sub>T,after</sub> − Y<sub>T,before</sub>) − "
                  "(Y<sub>C,after</sub> − Y<sub>C,before</sub>)."),
            ("p", "The key assumption is <b>parallel trends</b>: without treatment, both groups would have changed in "
                  "the same way. The levels may differ; the trends may not. If the policy is adopted where Y is "
                  "already falling faster, DiD will over- or understate the effect. The assumption cannot be proven "
                  "for the post-period, but it can be checked before treatment by plotting group means over time, "
                  "testing treated-by-year interactions in the pre-period, or using <i>estat ptrends</i>. The "
                  "method imitates random assignment and is an application of the two-way fixed effects model."),
        ], False),
        ("Write the DiD regression equation and explain the meaning of each coefficient.", [
            ("p", "Y = β0 + β1·Treat + β2·After + β3·(Treat × After) + ε, where Treat = 1 for the treated group and "
                  "After = 1 for periods after the intervention. <b>β0</b> is the control group’s mean before "
                  "treatment. <b>β1</b> is the permanent difference in level between treated and control groups. "
                  "<b>β2</b> is the change over time common to both groups. <b>β3</b> is the DiD estimate: the extra "
                  "change in the treated group after treatment. The control group goes from β0 to β0 + β2, and the "
                  "treated group from β0 + β1 to β0 + β1 + β2 + β3, so the difference in changes is β3."),
            ("p", "With many units and periods, the model becomes Y<sub>it</sub> = β3·D<sub>it</sub> + u<sub>i</sub> + "
                  "λ<sub>t</sub> + ε<sub>it</sub>, with unit fixed effects u<sub>i</sub> and time fixed effects "
                  "λ<sub>t</sub>; standard errors are clustered by unit. In the course example, β3 = 1,164 with "
                  "p = .059, so the event had no significant effect at the 5% level."),
        ], False),
        ("What is a staggered DiD (event-study) design, and how do you read an event-study plot?", [
            ("p", "When units are treated in different years, we build a time-to-event variable (year minus event "
                  "year) and estimate a coefficient for each period before the event (<b>leads</b>) and after it "
                  "(<b>lags</b>), with the year just before the event as the reference. Distant periods are grouped "
                  "into end bins. Units never treated serve as controls, and unit fixed effects remove stable "
                  "differences."),
            ("p", "In the plot each dot is a coefficient and the shaded band is its 95% confidence interval; a "
                  "coefficient is significant when the band does not cross zero. The leads test the parallel-trends "
                  "assumption: they should be close to zero. The lags show when the effect appears and how it "
                  "develops. In the course example the lags rise from about 400 to about 2,460, but several leads are "
                  "negative and significant, a warning that treated countries were already on a different path."),
        ], False),
    ]),
    ("Chapter 9 · Regression discontinuity design", [
        ("Explain the idea of regression discontinuity design. What is the difference between sharp and fuzzy "
         "RDD?", [
            ("p", "RDD uses a rule that assigns treatment when a <b>running variable</b> crosses a known "
                  "<b>cutoff</b>. Units just above and just below the cutoff are very similar, so comparing them is "
                  "close to a randomized experiment. Example: shareholder proposals on long-term executive pay that "
                  "pass with 50.1% of votes versus fail with 49.9%; only the passing firms adopt the policy. The key "
                  "assumption is that all other factors change smoothly at the cutoff and only treatment jumps."),
            ("p", "In a <b>sharp RDD</b>, crossing the cutoff always gives treatment, so the jump in the outcome is the "
                  "effect. In a <b>fuzzy RDD</b>, crossing the cutoff only increases the probability of treatment "
                  "(not every eligible student takes the scholarship). The cutoff is then used as an instrument, and "
                  "the estimate is a local average treatment effect for compliers near the cutoff."),
        ], False),
        ("How do you test the validity of an RDD?", [
            ("p", "Two tests check that the cutoff works “as good as random.” The <b>density test</b> (McCrary or "
                  "rddensity) checks that the number of observations does not jump at the cutoff; a jump would "
                  "suggest manipulation of the running variable. In Flammer’s data p = 0.997, so there is no sign of "
                  "manipulation. The <b>covariate balance</b> test checks that units just above and below are similar "
                  "on variables measured before treatment."),
            ("p", "Robustness checks follow: the result should hold with half and double the bandwidth, there should "
                  "be no jump at placebo (fake) cutoffs, and different functional forms (local linear and local "
                  "quadratic) should give similar answers. An RD plot with binned averages and fitted lines on each "
                  "side should show the jump visually."),
        ], False),
        ("How are RDD results estimated and reported, and what is the main limitation of RDD?", [
            ("p", "Estimation is usually non-parametric: a local linear regression on each side of the cutoff within "
                  "an optimal bandwidth. In Stata, <i>rdrobust y x, c(0)</i> reports conventional, bias-corrected and "
                  "robust results. Report the bias-corrected estimate with the robust p-value and confidence interval. "
                  "In the course example the estimate is 0.119, robust p = .009, 95% CI [0.029, 0.209]: passing a "
                  "long-term pay proposal increases the abnormal stock return."),
            ("p", "The main limitation is <b>external validity</b>. The estimate is local: it applies to units near "
                  "the cutoff, such as firms with close votes, and may not hold for firms far from it. Researchers "
                  "address this by comparing firms near the threshold with the full sample. RDD also needs enough "
                  "observations close to the cutoff."),
        ], False),
    ]),
    ("Chapter 10 · Event studies", [
        ("What is an event study, and what are its main steps?", [
            ("p", "An event study measures how a specific piece of news, such as a merger, data breach, earnings "
                  "announcement or new product, affects a firm’s stock price and therefore its value. It rests on the "
                  "<b>efficient market hypothesis</b> (semi-strong form): prices quickly reflect all public "
                  "information, so the price reaction around the announcement measures the value of the news."),
            ("p", "The steps are: (1) define the event and the event window; (2) select the sample of firms; "
                  "(3) choose how to measure normal and abnormal returns; (4) estimate the normal-return model in an "
                  "estimation window before the event; (5) compute abnormal returns and test whether they differ from "
                  "zero; (6) run diagnostics and robustness checks; (7) interpret the results."),
        ], False),
        ("Explain normal returns, abnormal returns and cumulative abnormal returns. How is the market model used?", [
            ("p", "The <b>normal return</b> is what the stock would have earned without the event. The <b>abnormal "
                  "return</b> is the actual return minus the normal return: AR<sub>it</sub> = R<sub>it</sub> − "
                  "E(R<sub>it</sub>). The <b>cumulative abnormal return</b> (CAR) sums abnormal returns over the event "
                  "window, for example days −1 to +1. Abnormal returns are averaged across firms, and the null "
                  "hypothesis that the mean AR or CAR is zero is tested with a t-test."),
            ("p", "The <b>market model</b> is the most common way to estimate normal returns: R<sub>it</sub> = "
                  "α<sub>i</sub> + β<sub>i</sub>R<sub>mt</sub> + ε<sub>it</sub>, estimated in the estimation window "
                  "with a market index such as the S&amp;P 500. In the event window, AR = R − (α̂ + β̂R<sub>m</sub>). "
                  "Alternatives are the constant-mean model, the market-adjusted model and matched control "
                  "portfolios. Example: if a stock falls 3% on the day of a data breach and the market model predicts "
                  "−2%, the abnormal return is −1%."),
        ], False),
        ("What design problems threaten an event study, and how can researchers avoid them?", [
            ("p", "McWilliams and Siegel (1997) list the main problems: <b>confounding events</b> in the window (other "
                  "news on the same days), long or unjustified event windows, outliers, small samples, and weak "
                  "explanations of why returns are abnormal. Leaks and rumors also make the event date uncertain, and "
                  "some events trigger further events, such as a merger followed by an antitrust case."),
            ("p", "Solutions: use a short window (such as −1 to +1) with daily data; keep the estimation window "
                  "separate from the event; remove firms with other major news in the window; test several window "
                  "lengths; check for outliers; and explain theoretically why the market should react. Events that "
                  "are unexpected and precisely dated give the most powerful tests."),
        ], False),
        ("Explain the efficient market hypothesis and its three forms. Why does it matter for event studies?", [
            ("p", "The <b>efficient market hypothesis</b> says that stock prices quickly reflect available "
                  "information, because many investors compete to use it. Since new information arrives at random, "
                  "price changes are also random (a random walk with a small upward trend). The <b>weak form</b> says "
                  "prices reflect all past prices, so past trends cannot predict future returns. The <b>semi-strong "
                  "form</b> says prices reflect all public information. The <b>strong form</b> says they reflect even "
                  "private information. The Grossman–Stiglitz paradox notes a limit: if prices reflected everything, "
                  "no one would pay to collect information, and then prices could not stay efficient."),
            ("p", "Event studies rely on the semi-strong form. If prices adjust quickly to public news, the abnormal "
                  "return in a short window around the announcement measures how investors value the event. If markets "
                  "reacted slowly, a short window would miss part of the effect, and a long window would mix the event "
                  "with other news."),
        ], False),
    ]),
    ("Chapter 11 · Qualitative research and grounded theory", [
        ("Compare qualitative and quantitative research.", [
            ("p", "Qualitative research asks <i>how</i> and <i>why</i>; it relies on rich verbal descriptions of "
                  "people in their own setting and language. Quantitative research asks <i>how many</i> and <i>how "
                  "much</i>; it measures variables and tests hypotheses statistically. Qualitative designs are "
                  "flexible and can change during the study, use inductive reasoning and theoretical sampling, and "
                  "are strong on validity (closeness to meaning). Quantitative designs are fixed in advance, deductive, "
                  "use statistical sampling, and are strong on reliability."),
            ("p", "Qualitative work is slower to analyze but captures context and process; quantitative work is "
                  "efficient and generalizable but may miss meaning. They complement each other: qualitative studies "
                  "often come first, generate concepts and questions, and quantitative studies then test them. "
                  "Because qualitative work has been criticized as less rigorous, its analysis must be explicit, "
                  "systematic and traceable."),
        ], False),
        ("Describe the grounded theory method, including theoretical sampling, constant comparison and saturation.", [
            ("p", "Grounded theory (Glaser and Strauss, 1967) builds a middle-range theory from data rather than "
                  "testing a theory chosen in advance. Data collection and analysis alternate. <b>Theoretical "
                  "sampling</b> means choosing the next cases or interviews to develop the emerging categories, not to "
                  "represent a population. <b>Constant comparison</b> means comparing each new piece of data with "
                  "earlier data and categories, to refine their properties. <b>Memo writing</b> records ideas about "
                  "codes and their relations and forms the bridge from codes to theory. Data collection stops at "
                  "<b>theoretical saturation</b>, when new data no longer add new insights, not at a fixed number."),
            ("p", "Grounded theory fits “how” and process questions where existing theory is weak. It is not suitable "
                  "for testing hypotheses or estimating population values. Common misuses are a list of codes with no "
                  "relations, forcing data into a preset framework, and stopping at an interview quota."),
        ], False),
        ("Explain open, axial and selective coding.", [
            ("p", "<b>Open coding</b> breaks the data, often line by line, into initial concepts, and groups similar "
                  "concepts into categories. <b>Axial coding</b> links categories around a central one, asking about "
                  "causes, context, conditions, actions and consequences. <b>Selective coding</b> chooses the core "
                  "category and integrates all other categories around it into a coherent storyline, which becomes "
                  "the theory."),
            ("p", "These steps come from Strauss and Corbin; Glaser preferred to let the theory emerge with less "
                  "structure, and Charmaz sees theory as co-constructed with participants. A strong study shows how "
                  "every concept is grounded in quotes, explains the relations between categories, and documents the "
                  "path from raw data to theory. Bednar and Brown (2024), the assigned paper on organizational ghosts, "
                  "is an example."),
        ], False),
    ]),
    ("Chapter 12 · Case study research", [
        ("What is a case study, and when should researchers use it?", [
            ("p", "Yin defines a case study as an empirical inquiry that investigates a contemporary phenomenon "
                  "within its real-life context, when the boundaries between phenomenon and context are not clear, "
                  "and in which multiple sources of evidence are used. It fits when the question is <i>how</i> or "
                  "<i>why</i>, the phenomenon is current, the researcher cannot control events, and a holistic "
                  "picture is needed."),
            ("p", "Experiments need control over events, surveys measure frequencies across a sample, and archival "
                  "analysis uses existing records; the case study instead follows a process in its context. Case "
                  "studies can be exploratory, descriptive or explanatory. They generalize analytically to theory, "
                  "not statistically to a population."),
        ], False),
        ("Compare single-case and multiple-case designs, and explain replication logic.", [
            ("p", "A <b>single case</b> is justified when it is a critical test of a theory, an extreme or unique "
                  "case, a typical case, or a revelatory case that gives rare access. It allows depth but limits "
                  "generalization. <b>Multiple cases</b> follow <b>replication logic</b>, like repeated experiments: "
                  "<i>literal replication</i> chooses cases expected to give similar results, and <i>theoretical "
                  "replication</i> chooses cases expected to give contrasting results for predictable reasons."),
            ("p", "Multiple cases give stronger and more robust evidence but need more time and access. In both "
                  "designs, cases are selected purposively to fit the research question, not randomly, and the unit "
                  "of analysis (person, team, firm, decision, process) must be defined clearly."),
        ], False),
        ("How can case study researchers ensure quality? Explain Yin’s four tests.", [
            ("p", "<b>Construct validity</b>: use multiple sources of evidence, keep a chain of evidence, and let key "
                  "informants review the draft report. <b>Internal validity</b> (for explanatory cases): use pattern "
                  "matching, explanation building, address rival explanations and use logic models. <b>External "
                  "validity</b>: use theory in single-case studies and replication logic in multiple-case studies. "
                  "<b>Reliability</b>: use a case study protocol and build a case study database so another "
                  "researcher could repeat the steps."),
            ("p", "Evidence comes from six sources: interviews, documents, archival records, direct observation, "
                  "participant observation and physical artifacts. Combining them (<b>triangulation</b>) makes "
                  "conclusions more convincing. Researchers should avoid anecdotes without a protocol, cases chosen "
                  "to support a desired conclusion, a single informant and over-generalization."),
        ], False),
        ("What are the components of a case study design, and which techniques are used to analyze case "
         "evidence?", [
            ("p", "Yin names five components: (1) the study questions, usually how or why; (2) propositions, which "
                  "direct attention to what should be examined; (3) the unit of analysis, which defines what the case "
                  "is; (4) the logic linking the data to the propositions; and (5) the criteria for interpreting the "
                  "findings. Researchers also choose a tradition: Yin (structured protocol and validity tests), "
                  "Eisenhardt (inductive theory building from several cases) or Stake (understanding the case "
                  "itself)."),
            ("p", "Analysis techniques include a detailed write-up of each case, coding, <b>pattern matching</b> "
                  "(comparing the observed pattern with the predicted one), <b>explanation building</b> (developing an "
                  "explanation step by step and testing it against rival explanations), time-series analysis and "
                  "chronologies, logic models, and <b>cross-case synthesis</b> in multiple-case studies. Su, Gao and Tan "
                  "(2024) use such methods to study how firms reach optimal distinctiveness."),
        ], False),
    ]),
    ("Chapter 13 · LLM-based research methods", [
        ("What are large language models, and how can they be used in management research?", [
            ("p", "A <b>large language model</b> is a generative model trained on huge amounts of text to predict "
                  "the next token. Its key features are large-scale pretraining, in-context learning (it can do new "
                  "tasks from instructions or a few examples without retraining), the ability to understand and "
                  "generate text, and abilities that appear at scale such as long context and reasoning."),
            ("p", "Management research produces more and more unstructured text: reviews, interviews, annual "
                  "reports, emails and social media. LLMs can classify and code text, measure sentiment and tone, "
                  "extract topics and concepts, support qualitative analysis, summarize literature, and act as expert "
                  "raters or produce synthetic data. They capture meaning beyond keywords, such as irony and negation, "
                  "and lower the cost of coding, but they describe and interpret; they do not replace causal designs."),
        ], False),
        ("How do you design a good prompt for coding text? Compare zero-shot and few-shot prompting.", [
            ("p", "In <b>zero-shot</b> prompting the model receives only the category definitions and the text. In "
                  "<b>few-shot</b> prompting it also receives labeled examples, which helps with borderline cases. A "
                  "good classification prompt has five parts: the role and task; clear category definitions with "
                  "edge cases; examples; the text to be coded; and a fixed output format, such as a label plus a "
                  "one-sentence reason based on the text."),
            ("p", "Categories should be mutually exclusive and cover all cases, with an “uncertain” option. Before "
                  "running the full sample, freeze the coding scheme and output format, save the exact prompt and model "
                  "version, and pilot on a sample that humans also code, to check agreement."),
        ], False),
        ("What are the main risks of using LLMs in research, and how should researchers ensure rigor?", [
            ("p", "Risks include <b>hallucination</b> (invented facts or papers), <b>prompt sensitivity</b> (small "
                  "changes in wording, examples or temperature change the output), model updates that make results "
                  "hard to reproduce, bias from training data, privacy of interview data, and questions of "
                  "authorship: AI is not an author, and the researcher is responsible."),
            ("p", "Rigor comes from a clear workflow: define the construct and coding scheme, design and pilot the "
                  "prompt, validate against human coding, lock the model version, check agreement across people, "
                  "models and repeated runs, and trace every conclusion back to the source text. The report should "
                  "state the model and version, access date, full prompts, sample, share of human review, agreement "
                  "measures and limitations."),
        ], False),
    ]),
]
