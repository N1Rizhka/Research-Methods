SYNTH_TABLE = [
    ["Predictor", "Model 1", "Model 2", "Model 3"],
    ["Training hours", "", "0.38*** (0.10)", "0.31** (0.10)"],
    ["Team autonomy (standardized)", "0.12 (0.08)", "0.09 (0.08)", "0.08 (0.08)"],
    ["Training × Autonomy", "", "", "0.22** (0.07)"],
    ["Firm size (control)", "0.06 (0.05)", "0.04 (0.05)", "0.04 (0.05)"],
    ["Team tenure (control)", "−0.03 (0.04)", "−0.02 (0.04)", "−0.02 (0.04)"],
    ["Constant", "1.10*** (0.22)", "0.88*** (0.21)", "0.85*** (0.21)"],
    ["Firm fixed effects / Year fixed effects", "Yes / Yes", "Yes / Yes", "Yes / Yes"],
    ["Observations (N)", "640", "640", "640"],
    ["Within R²", "0.09", "0.16", "0.19"],
    ["ΔR² compared with previous model", "", "0.07***", "0.03**"],
]

R = {
    "title": "Chapter R · Reading results of the models",
    "topics": "Extra skill chapter used in Sessions 3–10 · dependent variable and sample, coefficients, controls, "
              "dummy variables, logs, standardized coefficients, standard error, t-value, p-value, stars, confidence "
              "interval, R², adjusted R², F-test, N, fixed effects, clustered errors, interaction terms, logit, "
              "writing a Results section",
    "blocks": [
        ("p", "Almost every quantitative paper ends up at a table full of numbers, and the table is the authors’ "
              "evidence. Many students see some stars and stop there. This chapter teaches a calmer method. You read the "
              "table in the same order every time: what is explained and in which sample, the direction and size of each "
              "coefficient, the uncertainty around it, and finally the fit statistics and notes. Then you can say plainly "
              "whether each hypothesis is supported. The last part shows how to write this as a Results section, a "
              "typical exam task."),
        ("p", "To make everything concrete, we use one practice table throughout. The numbers are invented for teaching. "
              "Imagine 640 team-year observations from manufacturing firms; each observation is one team in one year. "
              "The researchers have two hypotheses. <b>H1:</b> training hours are positively related to team performance. "
              "<b>H2:</b> team autonomy (how much freedom the team has to organize its own work) strengthens this "
              "relation, so training helps more in teams with more autonomy."),
        ("caption", "Synthetic Table S1 · Dependent variable: team performance (1–7 scale) · OLS with fixed effects · "
                    "numbers are invented for practice"),
        ("table", (SYNTH_TABLE, [67, 36, 36, 36], 1)),
        ("note", "Notes: standard errors clustered by firm in parentheses. † p &lt; .10; * p &lt; .05; ** p &lt; .01; "
                 "*** p &lt; .001. Autonomy is standardized (mean 0, SD 1)."),

        ("h2", "Step 1 · What is explained, in which sample, with which models?"),
        ("p", "Start with the title and the notes, not with the numbers. First find the <b>dependent variable</b> (DV), "
              "the outcome the model tries to explain. In Table S1 it is team performance, measured on a 1–7 scale. You "
              "must know the unit of the DV, because every coefficient is expressed in that unit. Next, check the sample: "
              "who or what is observed (people, teams, firms, firm-years) and how many observations there are. The row "
              "<b>Observations (N)</b> says 640 in every model. If N changes between columns, some cases were dropped "
              "because of missing data, and the models are not fully comparable."),
        ("p", "Then look at the columns. Each column is a separate regression. Papers usually build models step by step, "
              "which is called <b>hierarchical regression</b>. Model 1 is the baseline: it contains the control variables "
              "and, here, the moderator autonomy. Model 2 adds the main independent variable, training hours, to test H1. "
              "Model 3 adds the interaction term Training × Autonomy to test H2. Building the models in this order lets "
              "the reader see what each new block of variables adds beyond the previous one."),

        ("h2", "Step 2 · The coefficient: sign, size and “holding others constant”"),
        ("p", "A regression estimates an equation such as Performance = b<sub>0</sub> + b<sub>1</sub> × Training + "
              "b<sub>2</sub> × Autonomy + b<sub>3</sub> × Firm size + … + error. The number next to each predictor in the "
              "table is its <b>coefficient</b> (written b, or β). It is the estimated change in the DV when that "
              "predictor rises by one unit. The <b>sign</b> gives the direction. A positive coefficient means that when X "
              "goes up, Y tends to go up; a negative coefficient means Y tends to go down. The <b>size</b> tells how much. "
              "In Model 2, training hours have a coefficient of 0.38. Training is measured in hours and performance in "
              "scale points, so one extra hour of training goes with a performance score that is 0.38 points higher."),
        ("p", "The phrase that must always accompany a coefficient is <b>“holding the other variables constant”</b> "
              "(in Latin, <i>ceteris paribus</i>). When a model contains several predictors, each coefficient shows the "
              "relation between that predictor and the DV after the other predictors have been taken into account. The "
              "0.38 therefore compares teams with the same autonomy, the same firm size and the same team tenure that "
              "differ only in training. This is why researchers add <b>control variables</b>: they are alternative causes "
              "of the DV. If large firms both train more and perform better, leaving firm size out would make training "
              "look more effective than it is. Firm size and team tenure play this role in Table S1. Their coefficients "
              "(for example 0.04 and −0.02 in Model 2) have no stars, so do not build a story about them. The "
              "<b>constant</b> (b<sub>0</sub>, 1.10 in Model 1) is the predicted DV when all predictors equal zero. It is "
              "rarely interesting, and its stars say nothing about the hypotheses."),

        ("h2", "Dummy variables, logs and standardized coefficients"),
        ("p", "The meaning of “one unit” depends on how a variable is measured, so always check the measurement before "
              "you interpret the size. A <b>dummy variable</b> takes only the values 0 and 1, for example 1 if the firm is "
              "state-owned and 0 otherwise. Its coefficient is the average difference in the DV between the group coded 1 "
              "and the <b>reference group</b> coded 0, holding the other variables constant. For a variable with several "
              "categories, such as industry, the researcher creates one dummy for each category except one; the left-out "
              "category is the reference group, and every dummy coefficient is a difference from it."),
        ("p", "Many skewed variables, such as sales, assets or pay, are entered as <b>natural logarithms</b>. Logs change "
              "the interpretation from units to percentages. As illustrative rules: if only X is logged, a 1% rise in X "
              "goes with a change of about b/100 units in Y; if only Y is logged, a one-unit rise in X goes with about a "
              "(100 × b)% change in Y; if both are logged, b is an <b>elasticity</b>, so a 1% rise in X goes with about a "
              "b% change in Y. For example, with both sides logged, b = 0.5 means that a 10% larger R&amp;D budget goes "
              "with about 5% more patents."),
        ("p", "An <b>unstandardized coefficient</b> (b) is in the original units, like 0.38 points per training hour. A "
              "<b>standardized coefficient</b> (β) is computed after every variable has been converted to standard "
              "deviations (SD), so it means “a one-SD increase in X goes with a β-SD change in Y.” Standardized "
              "coefficients let you compare the relative size of predictors that are measured in different units. In "
              "Table S1 only autonomy is standardized (mean 0, SD 1), while the DV is not. So the 0.12 for autonomy in "
              "Model 1 means that a team one SD above average in autonomy scores 0.12 points higher in performance, and "
              "this difference is not significant."),

        ("h2", "Step 3 · Uncertainty: standard error, t-value and p-value"),
        ("p", "A coefficient comes from one sample. Another sample of teams would give a slightly different number. The "
              "<b>standard error (SE)</b>, printed in parentheses in Table S1, measures how much the estimate would vary "
              "from sample to sample. A small SE means a precise estimate. SEs become smaller with larger samples and "
              "with less noise in the data. Some tables print t-values instead of SEs in parentheses, so read the note."),
        ("p", "Dividing the coefficient by its SE gives the <b>t-value</b>: t = b / SE. It measures how far the estimate "
              "is from zero in units of its own noise. For training in Model 2, t = 0.38 / 0.10 = 3.8. In logit models and "
              "structural equation models the same ratio is called a <b>z-value</b> or <b>critical ratio</b>. As a rule "
              "of thumb for large samples, |t| above about 1.96 corresponds to p &lt; .05, above about 2.58 to p &lt; .01, "
              "and above about 3.29 to p &lt; .001. With t = 3.8 the training coefficient passes all three."),
        ("p", "The software turns t into a <b>p-value</b>. Its precise meaning is this: <i>if the true effect in the "
              "population were zero</i> (the <b>null hypothesis</b>), the p-value is the probability of getting an "
              "estimate at least as far from zero as the one observed. A small p-value means the data would be "
              "unusual if there were no effect, so we reject the null hypothesis. By convention, p &lt; .05 is called "
              "<b>statistically significant</b>."),
        ("p", "Three misreadings are very common and you should avoid them in an exam. First, the p-value is <i>not</i> "
              "the probability that the hypothesis is true or that the result is due to chance. Second, it says nothing "
              "about how large or important the effect is; with a very large N, tiny effects become significant. Third, a "
              "p-value above .05 does <i>not</i> prove that the effect is zero; it only means the data do not give "
              "reliable evidence of an effect. A small sample can easily miss a real effect."),

        ("h2", "Stars and confidence intervals"),
        ("p", "Stars are a short code for p-value thresholds. The note under Table S1 defines them, and you must read it, "
              "because some journals use * for p &lt; .10. The table below gives the usual code and the words you can "
              "use in your own text. More stars mean stronger evidence against zero. They do <i>not</i> mean a bigger or "
              "more important effect: 0.04*** can matter less in practice than 0.40* if the scales are different."),
        ("table", ([["Symbol", "Meaning", "How to say it in your text"],
                    ["no mark", "p ≥ .10 (or ≥ .05)", "not statistically significant; no reliable evidence of an effect"],
                    ["†", "p &lt; .10", "marginal, weak evidence; most journals do not count it as support"],
                    ["*", "p &lt; .05", "significant at the 5% level"],
                    ["**", "p &lt; .01", "significant at the 1% level; strong evidence"],
                    ["***", "p &lt; .001", "significant at the 0.1% level; very strong evidence against zero"]],
                   [22, 34, 119], None)),
        ("p", "A <b>95% confidence interval</b> (CI) gives a range of plausible values for the true coefficient. It is "
              "approximately b ± 1.96 × SE. For training in Model 2 it is 0.38 ± 1.96 × 0.10, which is about 0.18 to "
              "0.58. For the interaction in Model 3 it is 0.22 ± 1.96 × 0.07, about 0.08 to 0.36. When the interval does "
              "not include zero, the coefficient is significant at the 5% level. The CI is more informative than stars "
              "because it shows both the direction and the range of possible sizes."),

        ("h2", "Step 4 · Model fit: R², adjusted R², ΔR² and the F-test"),
        ("p", "<b>R²</b> is the share of the variation in the DV that the model explains. It runs from 0 to 1; an R² of "
              "0.16 means the predictors explain 16% of the differences in performance. In panel models with fixed "
              "effects you often see <b>within R²</b>, which counts only the variation inside each unit over time. Table "
              "S1 reports within R² of 0.09, 0.16 and 0.19. A low R² is normal in management research and does not make a "
              "significant coefficient wrong; it only means that many other factors also affect the DV."),
        ("p", "R² never falls when you add a variable, even a useless one. <b>Adjusted R²</b> corrects for the number of "
              "predictors and can fall when a new variable adds nothing, so it is better for comparing models of "
              "different size. <b>ΔR²</b> (change in R²) shows what a new block adds. In Table S1, adding training raises "
              "within R² from 0.09 to 0.16, so ΔR² = 0.07, and the stars (***) say this increase is significant. Adding "
              "the interaction adds another 0.03 (**). The <b>F-test</b>, often printed at the bottom of a table, asks "
              "whether all predictors together explain any variation at all; a significant F means the model as a whole "
              "is better than a model with no predictors. Table S1 does not report adjusted R² or F, but many tables do."),

        ("h2", "Step 5 · The fine print: fixed effects and clustered errors"),
        ("p", "The row <b>Firm fixed effects / Year fixed effects</b> says “Yes / Yes” in every model. A <b>fixed "
              "effect</b> is a set of dummy variables, one for each firm (or year). Firm fixed effects remove every stable "
              "difference between firms, such as culture or location, even if it was never measured. The coefficients "
              "then come only from changes <i>within the same firm over time</i>. Year fixed effects remove shocks that "
              "hit all firms in the same year, such as a recession. The dummy coefficients themselves are not printed; "
              "the table only says they are included."),
        ("p", "The note says that standard errors are <b>clustered by firm</b>. Teams in the same firm are not "
              "independent observations: they share managers and policies. Ordinary SEs would then be too small and "
              "p-values too optimistic. Clustered SEs correct for this. <b>Robust</b> SEs correct for unequal error "
              "variance."),

        ("h2", "Interaction terms and simple slopes"),
        ("p", "An <b>interaction term</b> is the product of two variables, here Training × Autonomy. It tests "
              "<b>moderation</b>: whether the effect of one variable depends on the level of another. The model in Model 3 "
              "is Performance = b<sub>0</sub> + 0.31 × Training + 0.08 × Autonomy + 0.22 × (Training × Autonomy) + "
              "controls. The effect of one extra training hour is therefore 0.31 + 0.22 × Autonomy. The interaction "
              "coefficient 0.22 (SE 0.07, t ≈ 3.1, p &lt; .01) is positive and significant, so the training effect grows "
              "as autonomy rises. That is exactly what H2 predicted, so <b>H2 is supported</b>."),
        ("p", "Once an interaction is in the model, the main-effect coefficient changes its meaning. The 0.31 for "
              "training in Model 3 is the effect of training <i>when autonomy equals zero</i>. Because autonomy is "
              "standardized, zero is the average, so 0.31 is the training effect for a team with average autonomy. This "
              "is why researchers <b>mean-center</b> or standardize moderators before building the product term. To show "
              "the pattern, they compute <b>simple slopes</b>, the effect of X at chosen values of the moderator, usually "
              "one SD above and below the mean. At high autonomy (+1 SD) the training effect is 0.31 + 0.22 = 0.53; at low "
              "autonomy (−1 SD) it is 0.31 − 0.22 = 0.09. So training helps much more in autonomous teams. Whether the "
              "slope of 0.09 is itself different from zero cannot be read from the table; it needs its own test."),

        ("figure", ("r_slopes", 120, "Figure R.1 · Simple slopes from Model 3 of Table S1. Training raises performance by 0.53 when autonomy is high (+1 SD) but only by 0.09 when it is low (−1 SD). Lines that are not parallel show an interaction.")),
        ("h2", "Logit models and odds, briefly"),
        ("p", "When the DV is a 0/1 outcome, such as whether an employee quits, papers often use a <b>logit</b> model. Its "
              "coefficients are changes in the <b>log-odds</b> of the outcome; read only their sign and significance "
              "directly. Authors therefore often report <b>odds ratios</b> (e<sup>b</sup>): above 1 means higher odds, "
              "below 1 lower odds, and 1.25 means 25% higher odds for a one-unit rise in X. Fit is shown by a pseudo-R² "
              "instead of R²."),

        ("h2", "Six common mistakes"),
        ("p", "The first mistake is reading stars as size: stars show the strength of evidence, not the importance of the "
              "effect. The second is treating “not significant” as proof of zero, although with a small sample a real "
              "effect can be missed. The third is forgetting practical size: with a very large N, tiny effects become "
              "significant, so always ask what the coefficient means in real units. The fourth is ignoring the sign: a "
              "significant coefficient with the opposite sign to the hypothesis means the hypothesis is <i>not</i> "
              "supported. The fifth is reading a main effect in an interaction model as a general effect, when it is the "
              "effect at a moderator value of zero. The sixth is calling an association a cause; only the research design "
              "(an experiment, instrumental variables, difference-in-differences, regression discontinuity) can carry a "
              "causal claim, not the table itself."),

        ("h2", "How to write a Results section step by step"),
        ("p", "In the exam you may receive a paper title, its hypotheses and a table, and be asked to write the Results "
              "section. Follow a fixed order. <b>First</b>, describe the data briefly: the sample, N, and, if given, "
              "descriptive statistics and correlations, noting any very high correlation that could signal "
              "multicollinearity. <b>Second</b>, say which models you estimate and why they are built in steps "
              "(controls first, then the main variable, then the interaction). <b>Third</b>, take the hypotheses one by "
              "one. For each, name the model you use, state the direction of the coefficient, give the numbers (b, SE "
              "or t, p), compare the sign with the prediction, and conclude in plain words: “supported,” “not "
              "supported,” or “marginally supported.” <b>Fourth</b>, add supporting evidence such as ΔR². <b>Fifth</b>, "
              "for an interaction, report the simple slopes and describe the pattern in words. <b>Sixth</b>, mention "
              "robustness checks if the information is given. Report only what the data show; leave interpretation and "
              "theory for the Discussion section."),
        ("p", "The template below turns these steps into sentences you can reuse for any Results section. Replace the "
              "words in [brackets] with the information you are given and delete the parts that do not apply. The "
              "sentences are deliberately neutral: they state what was estimated, what the numbers are and what this "
              "means for the hypothesis, and nothing more. For a negative prediction (“X reduces Y”), a supported "
              "hypothesis needs a negative and significant coefficient."),
        ("table", ([
            ["Part", "Template for any Results section: fill in the [brackets]"],
            ["1. Data and sample",
             "“The sample consists of [N] [observations, e.g. firm-years] from [number] [firms / employees / countries] "
             "over [period / setting]. The data come from [sources].”"],
            ["2. Descriptive statistics and correlations",
             "“Table [1] reports means, standard deviations and correlations. The mean of [DV] is [value] (SD = [value]). "
             "[X] is [positively / negatively] correlated with [DV] (r = [value]). The highest correlation among the "
             "predictors is [value], and the highest VIF is [value], below the threshold of 10, so multicollinearity is "
             "not a concern.”"],
            ["3. Estimation strategy",
             "“Because [reason, e.g. the data are a panel / the DV is binary], we estimate [OLS with firm and year fixed "
             "effects / logit / …] with standard errors clustered by [unit]. Model 1 includes only the control variables, "
             "Model 2 adds [X], and Model 3 adds the interaction [X × Z].”"],
            ["4. Controls (one sentence)",
             "“Among the controls, [variable] is [positively / negatively] related to [DV] (b = [value], p [&lt; .05]), "
             "while the others are not significant.”"],
            ["5. Each hypothesis: supported",
             "“Hypothesis [1] predicted that [X] is [positively / negatively] related to [DV]. In Model [2], the "
             "coefficient of [X] is [positive / negative] and significant (b = [value], SE = [value], p [&lt; .01]). "
             "A one-unit increase in [X] is associated with a [value] [unit] [increase / decrease] in [DV], holding the "
             "other variables constant. Adding [X] raises R² by [ΔR²] (p [&lt; .01]). Hypothesis [1] is supported.”"],
            ["5. Each hypothesis: not supported",
             "“Hypothesis [2] predicted [statement]. The coefficient of [X] is [positive / negative] but not significant "
             "(b = [value], SE = [value], p = [value]). Hypothesis [2] is not supported.” If the sign is opposite to the "
             "prediction and significant, say so: “…is significant but in the opposite direction.”"],
            ["5. Each hypothesis: moderation",
             "“Hypothesis [3] predicted that [Z] [strengthens / weakens] the relationship between [X] and [DV]. In Model "
             "[3], the interaction [X × Z] is [positive / negative] and significant (b = [value], p [&lt; .05]). Simple "
             "slope analysis shows that the effect of [X] is [value] (p [&lt; .05]) when [Z] is high (+1 SD) and [value] "
             "(p = [value]) when [Z] is low (−1 SD) (Figure [1]). Hypothesis [3] is supported.”"],
            ["5. Each hypothesis: mediation",
             "“Hypothesis [4] predicted that [M] mediates the effect of [X] on [DV]. [X] is related to [M] (a = [value], "
             "p [&lt; .01]), and [M] is related to [DV] controlling for [X] (b = [value], p [&lt; .01]). The indirect "
             "effect is [a × b] with a 95% bootstrap confidence interval of [[lower], [upper]] based on [5,000] resamples, "
             "which excludes zero. The direct effect [remains significant / becomes non-significant] (c′ = [value]), "
             "indicating [partial / full] mediation. Hypothesis [4] is supported.”"],
            ["6. Robustness",
             "“The results are robust to [alternative measure of DV / different sample / alternative estimator / "
             "instrumental variables] (Table [X]): the coefficient of [X] remains [positive] and significant "
             "(b = [value], p [&lt; .05]).”"],
            ["7. Closing summary",
             "“In sum, [H1 and H3] are supported, and [H2] is not supported.”"],
        ], [36, 139], None)),
        ("note", "Keep the order the same every time: sample, descriptives, models, controls, hypotheses in order, robustness, "
                 "summary. Always give the number, its sign, its significance and the verdict for each hypothesis."),
        ("p", "Applied to Table S1, a full Results paragraph reads like this: “Table S1 reports fixed-effects regressions "
              "of team performance for 640 team-year observations. Model 1 includes the controls and team autonomy; none "
              "of them is significantly related to performance. H1 predicted that training hours are positively related "
              "to team performance. In Model 2, training hours have a positive and significant coefficient (b = 0.38, SE "
              "= 0.10, p &lt; .001), and adding training increases the within R² by 0.07 (p &lt; .001). H1 is therefore "
              "supported. H2 predicted that autonomy strengthens this relation. In Model 3, the interaction between "
              "training and autonomy is positive and significant (b = 0.22, SE = 0.07, p &lt; .01) and adds 0.03 to the "
              "within R² (p &lt; .01). Simple slope analysis shows that the effect of training is 0.53 when autonomy is "
              "one standard deviation above the mean and 0.09 when it is one standard deviation below the mean. H2 is "
              "therefore supported. All models include firm and year fixed effects, with standard errors clustered by "
              "firm.”"),
        ("p", "Report a failed hypothesis just as clearly. If a hypothesis had predicted that firm size improves "
              "performance, you would write: “The coefficient of firm size is positive but not significant (b = 0.04, "
              "SE = 0.05, n.s.); this hypothesis is not supported.”"),
        ("terms", [
            ("Coefficient (b, β)", "The estimated change in the DV for a one-unit rise in a predictor, holding the other predictors constant."),
            ("Standard error", "How much a coefficient would vary from sample to sample; used to compute t and the CI."),
            ("p-value", "The probability of an estimate this far from zero if the true effect were zero."),
            ("Confidence interval", "A range of plausible values for the true coefficient, about b ± 1.96 × SE."),
            ("R² / adjusted R²", "Share of the DV’s variation explained; the adjusted version penalizes extra predictors."),
            ("Fixed effects", "Sets of dummies that remove stable differences between units (or shocks common to a year)."),
            ("Simple slope", "The effect of X at a chosen value of the moderator, e.g. one SD above the mean."),
        ]),
        ("remember", "Read every table in the same order: the DV and sample, then the sign, then the size in real units, "
                     "then SE, p and stars, then fit and notes. Then write for each hypothesis the model, the numbers and "
                     "a plain verdict: “supported” or “not supported.”"),
    ],
}

ch1 = {
    "title": "Chapter 1 · Introduction to empirical research in management",
    "topics": "Session 1 · top journals and how to find papers, why quantitative research, strategies of inquiry, "
              "constructs and variables, propositions and hypotheses, causal paths, operational definitions, types and "
              "roles of variables, the research process and three types of papers, Wallace’s wheel of science, common "
              "problems in manuscripts, award-winning papers, reading list",
    "blocks": [
        ("p", "Imagine a manager who says, “Flexible working hours make people more productive.” That is an opinion. A "
              "researcher asks a different question: how could we check this claim with data that other people can "
              "also inspect? This chapter is about that first step. <b>Empirical</b> research means research based on "
              "observation and data rather than on belief or pure reasoning. In management it is a public craft. You ask "
              "a clear question, define the ideas you study, measure them, choose a design, and present evidence that "
              "others can check and repeat. The chapter introduces the vocabulary that every later chapter uses, and the "
              "typical mistakes that cause papers to be rejected."),

        ("h2", "Where good research is published and how to find it"),
        ("p", "Research quality is judged largely by where a paper is published. The top group of management journals "
              "(the A list) includes Academy of Management Journal (AMJ), Academy of Management Review (AMR), "
              "Administrative Science Quarterly (ASQ), American Journal of Sociology, American Sociological Review, "
              "Journal of Applied Psychology, Journal of International Business Studies, Organization Science, Research "
              "in Organizational Behavior and Strategic Management Journal. A second group (A− or B+) includes Human "
              "Relations, Human Resource Management, International Journal of Human Resource Management, Journal of "
              "Cross-Cultural Psychology, Journal of Organizational Behavior, Journal of Management, Journal of "
              "Management Studies, Organizational Behavior and Human Decision Processes, Organization Studies and "
              "Personnel Psychology."),
        ("p", "The Academy of Management (AoM) is a professional society made up mainly of professors who do research "
              "and teach management, together with doctoral students and business executives. It has nearly 12,000 "
              "members worldwide and publishes AMJ, AMR and Academy of Management Executive. AMJ is one of the top two "
              "journals devoted to management and organizational issues. It has a circulation of over 15,000, publishes "
              "six issues a year, receives about 500 new submissions a year, and accepts only 10–12% of them. It "
              "publishes both inductive (theory-building) and deductive (theory-testing) research and has worked to "
              "become more international."),
        ("p", "To find good papers, start with articles in these top journals, then use the university library’s "
              "databases and Google Scholar. Recent work that is not yet published can be found as <b>working "
              "papers</b> on sites such as SSRN (www.ssrn.com) and NBER (www.nber.org). Two textbooks support this "
              "course: Earl Babbie, <i>The Practice of Social Research</i> (Tsinghua University Publishing House, 2007), "
              "and Chen Xiaoping and Shen Wei (eds.), <i>Empirical Methods in Organization and Management Research</i> "
              "(4th edition, Peking University Press, 2023)."),

        ("h2", "What the field values: award-winning papers"),
        ("p", "Awards show what the field regards as model research. Since 1987 the <b>AMJ Best Paper Award</b> has gone "
              "to the paper from the previous year’s volume that a committee of distinguished scholars judges to have "
              "addressed a significant management problem with a strong theoretical foundation and rigorous methods, and "
              "to have the most impact on future research and practice. Since 1995 the <b>ASQ Scholarly Contribution "
              "Award</b> has gone to a paper published five years earlier that has had the most significant impact on "
              "research in those five years. The three criteria are always the same: an important problem, strong theory "
              "and rigorous methods."),
        ("p", "The winners include both types of research. Theory-testing examples are Wall, Kemp, Jackson and Clegg "
              "(1986), “Outcomes of Autonomous Workgroups: A Long-Term Field Experiment” (the first AMJ winner, 1987), and "
              "Huselid (1995), “The Impact of Human Resource Management Practices on Turnover, Productivity, and Corporate "
              "Financial Performance” (winner in 1996). Theory-building examples are Gersick (1989), “Marking Time: "
              "Predictable Transitions in Task Groups,” Isabella (1990) on how managers interpret key organizational "
              "events during change, Dutton and Dukerich (1991), “Keeping an Eye on the Mirror: Image and Identity in "
              "Organizational Adaptation,” and Barker (1993), “Tightening the Iron Cage: Concertive Control in "
              "Self-managing Work Teams” (an ASQ award winner). Most AMJ winners from 1994 to 2000 were theory-testing "
              "studies."),

        ("h2", "Why quantitative research, and other strategies of inquiry"),
        ("p", "There are three main reasons for doing quantitative research. First, its methods are standardized, so "
              "researchers share the same procedures. Second, its methods are public: in principle, anyone should be able "
              "to repeat your study and get the same findings. Third, it forces the researcher to think carefully about "
              "how to measure each key factor, that is, each variable."),
        ("p", "Quantitative research is one of several <b>strategies of inquiry</b>. <b>Qualitative</b> strategies "
              "include ethnographies (long observation of a group in its natural setting), case studies and narrative "
              "research. They use emergent methods, open-ended questions and interviews, and they suit new or poorly "
              "understood issues. <b>Quantitative</b> strategies include surveys and experiments. They use instruments "
              "with fixed questions and statistical analysis. <b>Mixed-methods</b> approaches combine both, for example "
              "interviews to discover the relevant factors and then a survey to test how they are related."),

        ("h2", "Constructs and variables"),
        ("p", "All research, whatever its tradition, uses the same basic terms to build testable statements. A "
              "<b>construct</b> is an abstract concept, often complex, that cannot be measured directly. It is also "
              "called a theoretical variable. Job satisfaction, organizational culture and academic ability are "
              "constructs. A <b>variable</b> is a concrete, measured expression of a construct to which we can assign "
              "numbers. More formally, a variable is a characteristic of the participants or the situation in a study "
              "that takes different values in that study."),
        ("p", "An example shows the link. A theoretical model may say that socioeconomic status affects academic ability, "
              "and both affect academic achievement. These are three constructs. To test the model we need variables: "
              "socioeconomic status can be measured by income and job prestige, academic ability by math skills and "
              "language skills, and academic achievement by grades and the level of schooling attained. Each construct is "
              "now represented by two measurable variables."),

        ("h2", "Propositions, hypotheses and causal paths"),
        ("p", "<b>Propositions</b> link constructs with specific relationships, for example “playing violent video games "
              "increases violence.” <b>Hypotheses</b> link variables with specific relationships, for example “the more "
              "time a person spends playing Game X, the more violent acts are observed over time.” Kerlinger (1986) "
              "defines a hypothesis as a statement that contains two or more variables that are measurable or potentially "
              "measurable and that specifies how the variables are related. A good hypothesis therefore names its "
              "variables and states the direction of the relation."),
        ("p", "Causal relations can take three forms. In a <b>direct causal path</b>, X affects Y (X → Y). In "
              "<b>reciprocal causation</b>, X and Y affect each other; for example, satisfied employees may perform "
              "better, and good performance may also raise satisfaction. In <b>indirect causation</b>, X affects Y "
              "through a third variable Z (X → Z → Y); Z is then a mediator."),

        ("h2", "Measurement and operational definitions"),
        ("p", "An <b>operational definition</b> describes a variable by the operations used to produce it or the "
              "techniques used to measure it. Even a simple variable like age can be measured in several ways: guessing "
              "from how old a person looks, checking the person’s driver’s license, asking people their age, asking for "
              "the exact number of years, or asking which category they fall into (18–25, 26–33, 34–41, 42+). These "
              "choices differ in accuracy and in the type of data they produce. For any operational definition, keep three "
              "points in mind. Know the <b>unit of analysis</b>, that is, who or what is studied (individual, team, firm, "
              "country). Be able to justify your definition rather than choosing it arbitrarily. And keep the level of "
              "analysis consistent, unless moving between levels is part of your theory or question."),

        ("figure", ("c1_constructs", 150, "Figure 1.1 · Two levels of research (illustrative example). A proposition links constructs; a hypothesis links the measured variables; operationalization connects each construct to its variable.")),
        ("h2", "Types of variables and their roles"),
        ("p", "Variables differ in the kind of values they take. <b>Categorical</b> variables put cases into groups. They "
              "can be binary (dichotomous), such as student versus non-student or uses the internet or not, or nominal "
              "(unordered with several categories), such as ethnicity or race. <b>Ordinal</b> variables have ordered "
              "categories whose distances are not known, such as a Likert scale running from “strongly agree” through "
              "“undecided” to “strongly disagree,” or a 1–5 scale of attitude about the president. <b>Metric</b> "
              "variables are either interval, where the distance between values has meaning (for example temperature in "
              "Fahrenheit), or ratio, where distances have meaning and there is also a meaningful zero (for example "
              "income or hours of training). The type matters because it decides which statistics you may use."),
        ("p", "Variables also have roles in a theory or hypothesis. The <b>independent variable</b> (X) is the proposed "
              "cause. It is also called the predictor or right-hand-side (RHS) variable, and in an experiment it is the "
              "one the researcher manipulates. The <b>dependent variable</b> (Y) is the effect, also called the outcome "
              "or left-hand-side (LHS) variable. In the video-game example, time spent playing Game X is the independent "
              "variable and observed violent acts over time is the dependent variable. A <b>mediating</b> variable is the "
              "process through which X affects Y. A <b>moderating</b> variable is the context that changes the strength "
              "or direction of the X–Y relation; gender could be a moderator in the video-game study. <b>Control</b> "
              "variables stand for alternative causes of Y. Variables explained by other variables in the model are "
              "called <b>endogenous</b>; variables determined outside the model are <b>exogenous</b>."),

        ("h2", "The research process and three types of papers"),
        ("p", "A simplified research process has four steps: (1) the research question, (2) the literature review, (3) "
              "theory and hypotheses, and (4) the empirical study. Both main types of empirical research begin with a "
              "well-defined research question and use systematically collected and analyzed data. <b>Theory-testing</b> "
              "(TT, deductive) research begins with a theory, derives hypotheses and tests them with data. "
              "<b>Theory-building</b> (TB, inductive) research begins with data and ends with a theory."),
        ("p", "The order of the steps defines three types of papers. An AMR paper follows steps 1, 2 and 3: it ends with "
              "theory and propositions and has no data. A theory-testing AMJ paper follows 1, 2, 3, 4: theory first, "
              "then the empirical test. A theory-building AMJ paper follows 1, 2, 4, 3: the empirical study comes "
              "before the theory, which is developed from the data."),
        ("p", "W. L. Wallace’s model of the scientific process, often drawn as a wheel, joins deduction and induction. "
              "From <b>theories</b>, logical deduction produces <b>hypotheses</b>. Through research design, "
              "instrumentation, scaling and sampling, hypotheses are turned into <b>observations</b>. Through "
              "measurement, sample summarization and parameter estimation, observations become <b>empirical "
              "generalizations</b>. These are compared with the hypotheses in tests, which lead to accepting or rejecting "
              "them by logical inference. Through concept formation, building propositions and induction, empirical "
              "generalizations feed back into theory. Theory-testing research travels down the left side of the wheel; "
              "theory-building research travels up the right side."),

        ("h2", "Common problems in manuscripts"),
        ("p", "Reviewers reject papers for the same reasons again and again, so this list is a useful checklist for your "
              "own proposal. Problems in the <b>introduction and theory</b> include a vague or uninteresting research "
              "question, too many constructs that are poorly defined, hypotheses without theory to explain them, an "
              "unclear level of theory (individual, team or firm), and failure to build on existing knowledge."),
        ("p", "Problems in the <b>research design</b> include a level of measurement that does not match the level of the "
              "theory, measures that do not match the constructs or are invalid, cross-sectional data (collected at one "
              "point in time) used to test causal hypotheses, inadequate controls so that the model is under-specified, "
              "no sampling plan or a weak justification for the sample, and <b>common method variance</b>, the shared "
              "bias that appears when X and Y come from the same person or the same survey. Using a single informant and "
              "asking people to recall the past (retrospective recall) make this worse. <b>Other problems</b> are "
              "over-interpreting findings so that conclusions go beyond the results, careless errors, wrong format, poor "
              "writing, and insufficient value added, which goes back to a weak research question."),

        ("h2", "Recommended reading on theory"),
        ("p", "Six short classics prepare you for the next chapter on theory: Whetten (1989), “What constitutes a "
              "theoretical contribution?” in AMR; Sutton and Staw (1995), “What theory is not,” Weick (1995), “What "
              "theory is not, theorizing is,” and DiMaggio (1995), “Comments on ‘What theory is not’,” all in ASQ; "
              "Davis (1971), “That’s interesting!” in Philosophy of the Social Sciences; and Tihanyi (2020), “From "
              "‘that’s interesting’ to ‘that’s important’” in AMJ."),
        ("terms", [
            ("Construct", "An abstract idea (e.g., job satisfaction) that cannot be observed directly and must be measured through variables."),
            ("Variable", "A measurable characteristic that takes different values in a study."),
            ("Operational definition", "The exact procedure used to measure or produce a variable in one study."),
            ("Hypothesis", "A testable statement that two or more measurable variables are related in a stated way."),
            ("Unit of analysis", "Who or what is studied: individual, team, firm, country."),
            ("Common method variance", "Shared bias when X and Y come from the same person or the same survey."),
        ]),
        ("remember", "Write the question, name the constructs, and say exactly how each construct becomes a variable and "
                     "what role it plays. Good research combines an important problem, strong theory and rigorous "
                     "methods, and avoids the common problems reviewers look for."),
    ],
}

ch2 = {
    "title": "Chapter 2 · Theory development and research design",
    "topics": "Session 2 · goal of science, purposes of research, Popper and falsification, definitions of theory, "
              "Whetten’s building blocks, judging contributions, upper echelons theory, what theory is not (Sutton &amp; "
              "Staw, Weick, DiMaggio), “interesting” (Davis) versus “important” (Tihanyi), research questions, "
              "designing a project, the research proposal",
    "blocks": [
        ("p", "A student says, “I want to study AI at work.” That is a topic, not yet a question, and far from a theory. "
              "This chapter shows how to move from a topic to a theory and then to a research design. It first explains "
              "what science is for and what counts as a theory. It then presents three classic papers that every "
              "management researcher reads: Whetten (1989) on what a theory must contain, Davis (1971) on why some "
              "theories are noticed, and Tihanyi (2020) on why the question must also matter. Finally it covers research "
              "questions and project design."),

        ("h2", "The goal of science and the purposes of research"),
        ("p", "Science is the pursuit of truth: of explanation, prediction and control of a phenomenon. Truth obtained "
              "by the scientific method contains both logic and evidence, and the two must be consistent with each other. "
              "The standard for judging truth is rigor in logic and in methods. Science is about creating knowledge, not "
              "applying it, but its ultimate goal is to better the human condition. <b>Scientific research</b> is a "
              "systematic, controlled, empirical and critical investigation of natural or social phenomena, using "
              "commonly accepted methods. It is either guided by theory and hypotheses about presumed relations "
              "(theory testing) or results in theory and propositions about possible relations (theory building)."),
        ("p", "Research has three purposes. <b>Exploration</b> satisfies the researcher’s curiosity and desire for better "
              "understanding, tests whether a larger study is feasible, and develops the methods for later studies. "
              "<b>Description</b> reports situations and events through careful scientific observation; descriptive "
              "studies answer what, where, when and how. <b>Explanation</b> answers why. For example, a descriptive study "
              "reports how many firms use AI tools in hiring; an explanatory study asks why some firms adopt them and "
              "others do not."),

        ("h2", "Popper and falsification"),
        ("p", "Karl Popper gave science an “open,” probabilistic character. In his view, theories cannot be verified "
              "absolutely and forever, but they can be <b>falsified</b>: shown to be wrong with a certain degree of "
              "certainty or probability. Testing improves theories, but it can never prove them right. Criticism and "
              "openness are therefore at the heart of science, and theories that cannot be tested, re-tested and changed "
              "when they fail should be dismissed. So a good hypothesis must be stated so that data could show it to be "
              "false; “leadership matters in some way” can never fail."),

        ("h2", "What a theory is"),
        ("p", "Constructing good theories is a major goal of science. Social theory deals with what <i>is</i>, not with "
              "what <i>should be</i>; it is not philosophy or belief. A theory is a systematic explanation for the "
              "observations that relate to a particular aspect of life. McBurney defines a theory simply as a statement or "
              "set of statements about the relationships among variables. De Groot (1969) gives a stricter definition: a "
              "system of logically interrelated, non-contradictory statements, ideas and concepts about an area of "
              "reality, formulated so that testable hypotheses can be derived from them. The last part is essential: a "
              "theory must produce hypotheses that data can test."),
        ("p", "What makes a theory good depends on the purpose, but a useful definition says that a good theory explains "
              "a wide range of phenomena, is simple (<b>parsimonious</b>), and is supported by empirical evidence."),

        ("h2", "Whetten’s four building blocks"),
        ("p", "Whetten (1989) argues that a complete theory contains four elements. <b>What</b>: which factors should "
              "logically be part of the explanation? The list should be comprehensive enough to explain the phenomenon "
              "but parsimonious enough to stay simple. <b>How</b>: how are these factors related, for example which causes "
              "which and in which direction? <b>Why</b>: what psychological, economic or social dynamics justify the "
              "choice of factors and the proposed causal relations? This is the heart of the theory. <b>Who, where, "
              "when</b>: the <b>boundary conditions</b> that limit where the propositions hold, for example only in large "
              "firms, only in China, or only during a crisis."),
        ("p", "From these blocks Whetten derives what counts as a legitimate theoretical contribution. You can alter the "
              "core logic of an existing model, which changes the what or the how. You can challenge the assumptions "
              "behind the model, which changes the why. Or you can add moderators that specify who, when and where the "
              "relations hold."),
        ("p", "Whetten also lists seven questions reviewers ask when they judge a conceptual paper. (1) <b>What’s "
              "new?</b> Modifications or extensions must significantly change scholars’ current views; depth of impact "
              "matters more than scope. (2) <b>So what?</b> Will the change affect research practice? (3) <b>Why so?</b> "
              "Is the logic convincing? (4) <b>Well done?</b> Does the paper show seasoned thinking, completeness and "
              "thoroughness? (5) <b>Done well?</b> Is it well written and presented? (6) <b>Why now?</b> Is the topic "
              "interesting to scholars in this area today? (7) <b>Who cares?</b> What share of academic readers will be "
              "interested?"),
        ("p", "Contributions come in two kinds. <b>Theoretical contributions</b> offer new constructs, new phenomena, new "
              "findings or new perspectives. <b>Methodological contributions</b> offer new measures, such as a newly "
              "developed scale, or new methods, such as cross-level research that links individuals, teams and firms."),

        ("h2", "An example: upper echelons theory"),
        ("p", "Upper echelons theory (UET), proposed by Hambrick and Mason (1984), shows the building blocks at work. It "
              "links four concepts: strategic situations, the characteristics of top managers (the “upper echelon”), "
              "strategic choices and organizational performance. Its central proposition is that senior executives’ "
              "cognitive base and values, reflected in observable characteristics such as age and education, affect how "
              "they interpret and respond to strategic situations through their choices, and thereby influence "
              "organizational performance. The <i>why</i> is psychological: managers interpret strategic issues and "
              "design alternative courses of action by taking mental shortcuts and relying on their previous experience "
              "(Hambrick, 2018). The <i>what</i> are the four concepts, the <i>how</i> is the chain from characteristics "
              "to choices to performance, and researchers have added boundary conditions such as the amount of freedom "
              "managers have."),

        ("h2", "What theory is not: Sutton and Staw, Weick, DiMaggio"),
        ("p", "Sutton and Staw (1995) clarify the boundaries of theory by listing five things that are often presented "
              "as theory but are not. <b>Data are not theory</b>: raw observations, statistical results or case "
              "descriptions show what is (for example, “firms with high employee satisfaction have higher profits”) but "
              "not why. Data are evidence for a theory. <b>A list of variables is not theory</b>: naming leadership style, "
              "cohesion and task complexity as factors of team performance is only raw material until you say how they "
              "relate and why. <b>A diagram is not theory</b>: arrows without a written explanation of the logic (for "
              "example, why transformational leadership raises cohesion) form an empty graphic. <b>Hypotheses are not "
              "theory</b>: a prediction such as “transformational leadership positively predicts team innovation” is a "
              "testable product of theory, but the theory is the logic that explains why it should hold. <b>A literature "
              "review is not theory</b>: it summarizes knowledge and identifies gaps, but it creates no new explanation "
              "unless it proposes a new framework, relationship or mechanism."),
        ("p", "Their overall conclusion is that the essence of theory is explanation. A valid theory defines the key "
              "variables (what), specifies their relations (how), explains the mechanisms (why) and states the boundary "
              "conditions (who, where, when), which matches Whetten’s blocks."),
        ("p", "Weick (1995) replies by distinguishing <b>theory</b>, a static, finished product such as a published "
              "framework, from <b>theorizing</b>, the continuous, active process of making sense of organizational "
              "phenomena by thinking, combining ideas and explaining relations. He argues that research should value "
              "doing theorizing, not only producing finished theory; without careful theorizing theories become hollow, "
              "while thoughtful theorizing gives useful insights even when the final theory is incomplete. DiMaggio "
              "(1995) makes four comments. Sutton and Staw have merit but are too restrictive. Theory serves several "
              "roles, not only explanation. Weick’s process view is important but should pay more attention to how "
              "knowledge accumulates. And the evaluation of research should consider its context."),

        ("h2", "Interesting: Davis (1971)"),
        ("p", "Davis (1971) makes a provocative claim: theorists are remembered because they are interesting, not because "
              "they are true. He asks how interesting theories differ from non-interesting ones. His answer is that "
              "<b>interesting theories deny certain taken-for-granted assumptions of their audience</b>, while "
              "non-interesting theories merely affirm them. Nearly every interesting proposition can be written in one "
              "form: “What seems to be X is in reality non-X.”"),
        ("p", "Interesting lies in a narrow middle ground. A proposition that confirms what the audience already believes "
              "gets the reaction “That’s obvious!” A proposition that has no connection with the audience’s assumptions "
              "gets “That’s irrelevant!” A proposition that rejects the audience’s whole worldview at once gets "
              "“That’s absurd!” The art is to deny one specific assumption: not all of them, and not none."),
        ("p", "Davis classifies interesting propositions into two families (twelve forms in total). <b>Structural</b> "
              "propositions change how the audience sees a single thing. Examples: what looks chaotic is secretly ordered, "
              "or the reverse (organization); phenomena put in different categories are actually the same kind "
              "(classification); what the audience values is actually harmful, or the reverse (evaluation); a surface "
              "belief rests on an unspoken opposite (assumption). <b>Relational</b> propositions change how the audience "
              "sees connections between things: two variables people think go together actually move independently "
              "(co-relation); the cause-and-effect arrow runs the other way or does not exist (causation); things that "
              "seem to occur together or follow each other actually do not (co-existence and succession)."),
        ("p", "Interestingness is relative to the audience and the era. What shocks a layperson may look trivial to an "
              "expert, and a finding that overturned consensus in 1950 may be common sense by 1990. It is a relationship "
              "between an argument and a specific audience at a specific moment, not a property of the theory. In "
              "writing, name the audience’s taken-for-granted assumption explicitly, make the reader feel it, and then "
              "deliver the “but in reality…” flip. Before submitting, check: which assumption does my paper deny; have I "
              "stated it first; is my flip one of Davis’s forms; who is the audience; am I denying one assumption, not "
              "all or none; and is my claim neither obvious, irrelevant nor absurd?"),

        ("h2", "Important: Tihanyi (2020)"),
        ("p", "Tihanyi, writing as an AMJ editor fifty years after Davis, argues that the pendulum has swung too far. "
              "Submissions now have catchy “flip” titles, chase counterintuitive curves and interactions, reduce "
              "practical implications to a paragraph that repeats the abstract, and are optimized for publication rather "
              "than for impact on practice or society. He calls for research that is <b>important</b>. AMJ’s mission asks "
              "for “original, insightful, interesting, important, and theoretically bold research.” Important research "
              "has three features: it addresses a genuine organizational or societal problem rather than a laboratory "
              "curiosity; it has real-world impact on how people inside and outside organizations live, decide and "
              "manage; and it is cumulative, travelling across borders and building knowledge for future generations."),
        ("p", "Tihanyi applies Davis’s flip to real problems. One form is: what seems to be an unsolvable problem is in "
              "reality solvable. The other, which he considers more valuable, is: what seems to be a solvable problem is "
              "in reality unsolvable, meaning that a problem people think is solved is still open or is being treated "
              "with the wrong remedy. Correcting such misreadings points to solutions that work. He suggests two types of "
              "topics. The first is underrated but high-impact phenomena, such as how to respond to or eliminate abusive "
              "supervision, the macroeconomic costs of state-owned enterprises (underperformance, losses, lack of "
              "innovation), and the long-term consequences of dishonest communication in organizations. The second is "
              "questions whose answers improve society: when corporate innovation improves or saves lives, when countries "
              "and their people truly benefit from international trade, and how managers can improve worker well-being "
              "and make organizations more inclusive."),
        ("p", "Tihanyi explains that the field chases interestingness because of incentives, not laziness. First, no "
              "external gatekeeper forces management scholars to justify why a problem matters; unlike natural "
              "scientists who must convince funders, they can use survey panels, student samples and MTurk with almost "
              "no barrier. Second, important problems cost more and fail more often, while a surprising finding needs "
              "only a convenient dataset. Third, promotion usually counts publications regardless of relevance. Together the three classics give three questions for any theory paper: Is my theory well "
              "built (Whetten)? Does it deny a specific assumption of the audience (Davis)? Does the question matter to "
              "organizations and society (Tihanyi)?"),

        ("h2", "From topic to research question"),
        ("p", "A research question can be judged with five questions. What is its contribution to the literature? Is it "
              "testable? Are the constructs well defined? Are there enough validated scales to measure them? Are the "
              "proposed relationships well justified? An angle for a question can come from personal experience, theory, "
              "observation, contemporary issues or engagement with the literature. Narrowing, clarifying and even "
              "redefining the question is a normal, repeated part of research, informed by reading and doing at every "
              "stage. Two tests guide this: <b>capability</b> (is it feasible for me?) and <b>appropriateness</b> (is it "
              "worthwhile?)."),
        ("p", "A practical checklist asks: Am I curious about the question, and might others care? Can I take a stand on "
              "it? Does it put a new spin on an old issue or try to solve a problem? Is it too broad, too narrow or about "
              "right? Can it be researched within the time frame and with the resources available? Is it measurable, and "
              "can I find actual data to support or contradict a position? Which sources (journals, books, internet "
              "resources, government documents, interviews) contain the information I need? For example, “AI at work” "
              "could become “Do AI tools reduce employees’ sense of autonomy?”"),

        ("h2", "From question to research design and proposal"),
        ("p", "Questions can be descriptive or explanatory, and the question is then turned into propositions and "
              "hypotheses. The type of question points to an approach. A new issue that is not yet understood suggests a "
              "qualitative approach. A causal relation suggests an experiment, because only manipulation of the cause "
              "rules out other explanations. A correlation between variables in a natural setting suggests a survey."),
        ("p", "Designing a project then follows nine steps. (1) Define the purpose: exploratory, descriptive or "
              "explanatory. (2) Specify the meaning of each concept you want to study. (3) Select a research method. (4) "
              "Decide how you will measure the results. (5) Decide whom or what to study. (6) Collect the empirical data. "
              "(7) Process the data. (8) Analyze the data. (9) Report the findings. A <b>research proposal</b> describes "
              "this plan before data collection. It contains nine elements: the problem or objective, the literature "
              "review, the subjects for study, measurement, data collection methods, analysis, a schedule, a budget, and "
              "approval by an Institutional Review Board (IRB), the ethics committee that protects participants."),
        ("terms", [
            ("Falsification", "Testing a theory by trying to show it is wrong; a theory is never finally proven."),
            ("Theory", "A logically connected, non-contradictory set of statements from which testable hypotheses can be derived."),
            ("Boundary conditions", "The who, where and when that limit where a theory holds."),
            ("Parsimony", "Explaining as much as possible with as few factors as possible."),
            ("Contribution", "What a paper changes in what scholars know: the what, how, why, or boundaries."),
            ("Interesting (Davis)", "Denying one taken-for-granted assumption of a specific audience."),
        ]),
        ("remember", "A theory explains: it states what, how, why and the boundaries, and data, variable lists, diagrams, "
                     "hypotheses or reviews alone are not theory. A good question is well built, interesting to its "
                     "audience and important for organizations and society, and it decides the design."),
    ],
}

CHAPTERS_OUT = [R, ch1, ch2]
