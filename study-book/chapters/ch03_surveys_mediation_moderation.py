CHAPTERS_OUT = [
    {
        "title": "Chapter 3 · Survey research, measurement, mediation and moderation",
        "topics": "Session 3 · what a survey is and when to use it, sampling and sample size, nonresponse, "
                  "questionnaire design, measurement error, reliability and validity, mediation (Baron &amp; Kenny, "
                  "Sobel test, bootstrapping), moderation (interaction terms, centering, simple slopes)",
        "blocks": [
            # ------------------------------------------------------------------ 1. SURVEYS
            ("h2", "What a survey is, and when to use it"),
            ("p",
             "A company wants to know how satisfied its 20,000 employees are, but it cannot talk to all of them. "
             "A <b>survey</b> is a standardized procedure for collecting self-reported data from a sample of "
             "individuals with a fixed set of questions. <i>Standardized</i> means that everyone receives the same "
             "questions in the same order with the same answer options, so answers can be compared and the study "
             "repeated. <i>Self-reported</i> means that people describe their own attitudes, beliefs, behavior and "
             "attributes. The goal is to estimate the characteristics of a larger population from the sample. A "
             "survey is not an open-ended conversation (that is qualitative work), not a record of actual behavior "
             "(people report what they <i>say</i> they do), not representative by default (that depends on "
             "sampling), and not a substitute for an experiment when causation matters. The research question "
             "chooses the method:"),
            ("table", ([
                ["", "Survey", "Experiment", "Qualitative study"],
                ["Primary goal", "Estimate population attitudes and behavior", "Test cause and effect",
                 "Understand meaning and process"],
                ["Main strength", "Generalizable, comparable, scalable", "Strong causal control through randomization",
                 "Rich, detailed, sensitive to context"],
                ["Main limit", "Weak on causation and depth", "Artificial setting, hard to generalize",
                 "Small samples, not representative"],
                ["Choose it when", "You need to describe a population", "A policy or treatment is being tested",
                 "You do not yet know what to ask"],
            ], [27, 50, 49, 49], None)),
            ("p",
             "A survey moves through six stages: research question and constructs, instrument (write and pilot "
             "the questions), sampling, fieldwork, data preparation (clean, weight, impute) and analysis. Each "
             "stage can introduce error, and errors must be fixed where they arise, because statistics at the end "
             "cannot repair a bad question or a bad sample (Fowler, 2014; Groves et al.)."),

            ("h2", "Sampling, sample size and nonresponse"),
            ("p",
             "The <b>population</b> is everyone the question is about (all employees). The <b>sampling frame</b> "
             "is the list you can actually draw from (the HR email list). The <b>sample</b> is the subset you "
             "measure. A sample only represents its frame: if the frame misses factory workers without email, "
             "even a perfect random draw cannot speak for them. In <b>probability sampling</b> every unit has a "
             "known, non-zero chance of selection: <i>simple random</i> (every unit has the same chance), "
             "<i>stratified</i> (random draws within groups such as departments), <i>cluster</i> (randomly chosen "
             "whole groups, such as ten branch offices) and <i>systematic</i> (every k-th name after a random "
             "start). It allows statistical inference and a margin of error but needs a good frame and costs more. "
             "In <b>non-probability sampling</b> the chance is unknown: <i>convenience</i> (whoever is easy to "
             "reach), <i>quota</i> (fixed numbers per group without random selection), <i>snowball</i> "
             "(respondents recruit others) and <i>purposive</i> (people chosen by judgment). It is cheap and "
             "fast, but its bias is unknown and results cannot be generalized. Use probability sampling to "
             "estimate a population, and non-probability sampling for pilots, hard-to-reach groups or theory "
             "building."),
            ("p",
             "A larger sample reduces random sampling error. For a simple random sample and a proportion near 50%, "
             "the 95% margin of error is about ±10% for 100 people, ±5% for 400, ±3% for 1,000 and ±2% for 2,000, "
             "so gains flatten quickly. A larger sample does <i>not</i> fix a bad frame, leading or ambiguous "
             "questions, or low response with self-selection. The <b>response rate</b> is the share of selected "
             "people who answer. A low rate matters only through <b>nonresponse bias</b>: when non-respondents "
             "differ from respondents on what you measure (for example, very busy employees skip the survey). "
             "Remedies are reminders and small incentives, comparing early and late respondents, checking that "
             "respondents match the frame on known traits, and weighting results to the population."),

            ("h2", "Questionnaire design"),
            ("p",
             "Abstract concepts are broken down before they are measured. The <b>concept</b> <i>life "
             "satisfaction</i> has a <b>dimension</b>, the cognitive judgment of one’s life as a whole; an "
             "<b>indicator</b> of it is the statement “In most ways my life is close to ideal”; and the "
             "<b>variable</b> is the answer on a <b>Likert scale</b> from 1 (strongly disagree) to 5 (strongly "
             "agree). Constructs can be measured with indicators (return on investment for firm performance), "
             "established scales (the Minnesota Satisfaction Questionnaire, MSQ, for job satisfaction) or proxies "
             "(academic performance for general mental ability). A psychological construct needs several items, "
             "because a single item is noisy, cannot cover all facets of the concept, and does not allow "
             "reliability to be computed. Use <b>4–6 items</b> per construct, and when developing a new scale "
             "write twice as many at first, because weak items will be dropped."),
            ("p",
             "Most surveys use closed questions (fixed options), which are easier to analyze than open ones. "
             "Avoid <i>leading</i> questions (“Don’t you agree with the new policy?” → “Do you support or oppose "
             "the policy?”), <i>double-barreled</i> questions that ask two things (“Is the course useful and well "
             "taught?” → two questions), <i>loaded terms</i> (“the outdated policy”) and <i>non-exhaustive "
             "options</i> (income “under 30k / 30–60k” needs “60k or more”). Order matters because earlier "
             "questions frame later ones and long surveys cause fatigue: start with consent and easy warm-ups, then "
             "core questions, then sensitive ones, and demographics last, and keep scales identical across related "
             "items. A <b>pilot test</b> on a small group finds unclear wording before fieldwork. Online surveys "
             "are cheapest but have lower response; face-to-face costs most but reaches hard-to-reach groups and "
             "suits sensitive topics; mixing modes can bias comparisons. Ethics requires informed consent, "
             "privacy, no harm, honest reporting and ethics (IRB) review where required."),

            # ------------------------------------------------------------------ 2. MEASUREMENT QUALITY
            ("h2", "Measurement error and the bathroom scale"),
            ("p",
             "Every <b>observed score</b> is the <b>true score</b> (what perfect measurement would give) plus "
             "<b>measurement error</b>. <i>Random error</i> (“noise”: mood, fatigue, motivation) moves scores up "
             "and down and tends to cancel out over repetitions; it damages reliability. <i>Systematic error</i> "
             "(“bias”: a confusing term everyone misreads, illiteracy) pushes scores in one direction; it damages "
             "validity. Errors come from the respondent, the situation, the measurer and the instrument. Think of a "
             "bathroom scale. If it shows 70, 74 and 67 kg on three tries, it is <b>unreliable</b>. If it shows "
             "75 kg every time but you weigh 70 kg, it is <b>reliable but not valid</b>. A good scale shows 70 kg "
             "every time."),
            ("h2", "Reliability"),
            ("p",
             "<b>Reliability</b> is consistency of measurement across time and judges, that is, the degree to "
             "which a measure is free from random error. Total variance of scores = true-score variance + error "
             "variance, and reliability is the true-score share. A common guideline is that a reliability above "
             ".70 is acceptable. <b>Test–retest reliability</b> (stability) correlates scores from the same test "
             "given twice to the same people; .50–.60 can be acceptable because people really change. <b>Parallel "
             "forms reliability</b> (equivalence) correlates two versions with the same mean, variance and "
             "correlations with other measures. <b>Internal consistency</b> asks whether the items of one scale "
             "agree; the split-half method treats two halves of the items as parallel forms, and the usual index "
             "is <b>Cronbach’s alpha</b>: .80–1.0 acceptable, .70–.80 marginal, below .70 questionable, so alpha "
             "should be at least .70. <b>Inter-rater reliability</b> is agreement between judges, such as two "
             "coders rating the same interviews."),
            ("h2", "Validity"),
            ("p",
             "<b>Validity</b> is whether an instrument measures what it claims to measure, so that scores reflect "
             "true differences. <i>Construct validity</i> is the match between scores and the construct’s "
             "definition; <i>internal validity</i> means that changes in X really cause changes in Y; "
             "<i>external validity</i> means findings are generalized appropriately (Schwab, 1999). Construct "
             "validation is a continual process with three steps: define the construct, develop or choose a "
             "measure consistent with the definition, and test empirically (content validity, factor analysis, "
             "reliability, and criterion-related, convergent, discriminant and nomological validity) whether the "
             "observations fit the definition. No single method is enough; item–total correlations and factor "
             "analysis (Chapter 4) are standard tools."),
            ("p",
             "<b>Face validity</b>: the instrument looks valid to the people answering it. <b>Content "
             "validity</b>: the items cover all parts of the construct and nothing else; it is mainly a judgment "
             "call, supported by the proportion of substantive agreement (Anderson &amp; Gerbing, 1991), item "
             "re-translation (Schriesheim et al., 1990) and content adequacy tests (Schriesheim et al., 1993). "
             "<b>Construct validity</b> has two sides: <i>convergent</i> (strong correlation with other measures "
             "of the same construct) and <i>discriminant</i> (no correlation with unrelated constructs). "
             "<b>Criterion-related validity</b>: scores correlate with an outcome, measured at the same time "
             "(<i>concurrent</i>) or later (<i>predictive</i>). The table gives examples."),
            ("table", ([
                ["Type", "The question it asks", "Example"],
                ["Face", "Does the measure look valid to the people answering it?",
                 "African American students take a history test written by Euro-Americans only about European history"],
                ["Content", "Do the items cover every part of the concept, and nothing else?",
                 "Helping behavior at work (OCB) has five parts: altruism, conscientiousness, sportsmanship, civic "
                 "virtue, courtesy; a depression scale (GCS) must not measure self-esteem"],
                ["Convergent", "Does it correlate strongly with other measures of the same construct?",
                 "A communication anxiety scale agrees with a communication apprehension scale"],
                ["Discriminant", "Does it fail to correlate with measures of unrelated constructs?",
                 "An anxiety scale should not simply measure intelligence"],
                ["Criterion (concurrent / predictive)", "Does it correlate with an outcome it should relate to?",
                 "Reported income predicts credit score; a first-day SEM exam correlates with the final grade"],
            ], [27, 60, 88], None)),
            ("p",
             "The two qualities are linked in one direction. An unreliable measure cannot be valid, because noise "
             "hides true differences: low reliability guarantees low validity. A reliable measure <i>might</i> be "
             "valid, but it may consistently measure the wrong thing, like the scale that always shows 75 kg. A "
             "valid measure must be reliable. So reliability is <b>necessary but not sufficient</b> for "
             "validity."),
            # ------------------------------------------------------------------ 3. MEDIATION
            ("figure", ("c3_targets", 140, "Figure 3.1 · The target analogy. The centre is the true value of the construct and each dot is one measurement. A tight cluster means reliable; a cluster on the centre means valid. A tight cluster away from the centre (left) is reliable but not valid, which is why reliability is necessary but not sufficient.")),
            ("h2", "Beyond “Does X affect Y?”: mediators and moderators"),
            ("p",
             "Most research starts with the question “Does X predict or cause Y?” Suppose we find that training "
             "(X) improves job performance (Y). Good research must go further and ask two more questions. "
             "<b>How</b> or <b>why</b> does X affect Y? Perhaps training builds skills, and skills raise "
             "performance. Skills are then a <b>mediator</b>: a variable that explains the relationship between a "
             "predictor and an outcome by sitting between them (X → M → Y). <b>When</b> or <b>for whom</b> does X "
             "affect Y? Perhaps training helps more when employees have the freedom to use what they learned. "
             "Autonomy is then a <b>moderator</b>: a variable that changes the direction or strength of the X → Y "
             "relationship. These two ideas are the most important topic of this course, and confusing them is a "
             "serious mistake."),
            ("h2", "Mediation: the paths a, b, c and c′"),
            ("p",
             "Mediation analysis (Judd &amp; Kenny, 1981; Baron &amp; Kenny, 1986) labels four effects and "
             "estimates them with three regression equations:<br/>"
             "(1) Y = i<sub>1</sub> + cX + e<sub>1</sub><br/>"
             "(2) M = i<sub>2</sub> + aX + e<sub>2</sub><br/>"
             "(3) Y = i<sub>3</sub> + c′X + bM + e<sub>3</sub><br/>"
             "Here i is an intercept and e an error term. <b>c</b> is the <b>total effect</b> of X on Y, "
             "estimated without the mediator. <b>a</b> is the effect of X on the mediator M. <b>b</b> is the "
             "effect of M on Y while X is held constant. <b>c′</b> (“c prime”) is the <b>direct effect</b> of X "
             "on Y that remains once M is in the model. The product <b>a × b</b> is the <b>indirect effect</b>: "
             "the part of X’s effect that travels through M. In ordinary least-squares regression the pieces add "
             "up exactly: <b>c = c′ + a × b</b>, that is, total effect = direct effect + indirect effect. So the "
             "indirect effect can also be computed as c − c′."),
            ("p",
             "Mediation is a causal story, and the equations alone do not prove it. In the ideal design, X is a "
             "treatment to which people are randomly assigned, M is measured after X and before Y, and Y is the "
             "dependent variable. Without such a causal argument, the three equations are nothing more than "
             "regression equations, not a strong case for mediation; social psychologists have stressed this "
             "point (e.g., Spencer, Zanna &amp; Fong, 2005). An important assumption is that the outcome Y does "
             "not cause the mediator M. If performance could raise skills as easily as skills raise performance, "
             "the arrow could run the other way and the analysis would be misleading."),
            ("figure", ("c3_mediation", 125, "Figure 3.2 · The paths of a mediation model, with the illustrative numbers of the hopefulness example below. Adding M splits the total effect c into a direct part c′ and an indirect part a × b.")),
            ("h2", "The Baron and Kenny (1986) causal steps"),
            ("p",
             "Baron and Kenny proposed testing mediation with a series of regressions, each of which checks one "
             "condition. In their logic, mediation should only be tested if X is significantly related to Y, "
             "because otherwise there is no relationship to mediate."),
            ("p",
             "<b>Step 1: X must predict Y.</b> Regress Y on X (equation 1) and check that the total effect c is "
             "significant. This step exists to show that there is an effect to be explained."),
            ("p",
             "<b>Step 2: X must predict M.</b> Regress M on X (equation 2) and check that path a is significant. "
             "This step exists because a variable can only carry the effect of X if X actually changes it. If "
             "training does not change skills, skills cannot be the channel through which training works."),
            ("p",
             "<b>Step 3: M must predict Y, controlling for X.</b> Regress Y on X and M entered together "
             "(equation 3) and check that path b is significant. X must be in the same equation, because M and Y "
             "could be correlated only because both depend on X. Controlling for X shows that M has its own link "
             "to Y."),
            ("p",
             "<b>Step 4: the effect of X must shrink.</b> In equation 3, compare c′ with c. The direct relationship "
             "between X and Y must be weaker (less significant) than it was without the mediator. This step "
             "exists because, if M carries part of the effect, controlling for M removes that part, and only the "
             "direct remainder c′ is left. If c′ becomes non-significant (close to zero), we speak of <b>full "
             "mediation</b>: X affects Y only through M. If c′ is smaller than c but still significant, we speak "
             "of <b>partial mediation</b>: M carries part of the effect, and X also has a direct effect or works "
             "through other mediators. (Some texts list the X → M equation first and the X → Y equation second; "
             "the four conditions are the same.)"),
            ("h2", "Worked example: hopefulness, social support and well-being"),
            ("p",
             "Yarcheski, Scoloveno and Mahon (1994, <i>Nursing Research</i>) asked whether hopefulness explains "
             "why social support improves well-being in adolescents. There was theoretical and empirical "
             "evidence linking social support with well-being, social support with hope, and hope with well-being. "
             "The hypothesis was that hopefulness mediates, and therefore helps explain, the relationship between "
             "perceived social support (X) and general well-being (Y). Data came from 99 adolescents aged 15 to "
             "17. All three variables were correlated: support and well-being r = .55, support and hopefulness "
             "r = .57, hopefulness and well-being r = .60."),
            ("p",
             "The authors ran the three equations. Regressing hopefulness on social support was significant, "
             "F(1, 97) = 45.90, p &lt; .001; support explained 32% of the variance in hopefulness (path a). "
             "Regressing well-being on social support was also significant, F(1, 97) = 41.84, p &lt; .001; support "
             "explained 30% of the variance in well-being (path c). The third equation regressed well-being on "
             "hopefulness and social support together, and the effect of support became weaker once hopefulness "
             "was included, which supports mediation."),
            ("p",
             "To show how the numbers fit together, the table uses <i>illustrative</i> standardized coefficients "
             "in the spirit of this study (they are not the published values). The indirect effect is a × b = "
             "0.55 × 0.40 = 0.22. The direct effect is c′ = 0.28. Together they give the total effect: 0.28 + "
             "0.22 = 0.50 = c. The share of the total effect that travels through hopefulness is 0.22 / 0.50 = "
             "44%. Because c′ dropped from 0.50 to 0.28 but is still significant, the conclusion is <b>partial "
             "mediation</b>. If c′ had dropped to about zero, the conclusion would be full mediation."),
            ("caption", "Baron and Kenny steps with illustrative numbers (X = social support, M = hopefulness, Y = well-being)"),
            ("table", ([
                ["Step", "Regression", "Condition to meet", "Illustrative result"],
                ["1", "Y on X", "Total effect c is significant", "c = 0.50***"],
                ["2", "M on X", "Path a is significant", "a = 0.55***"],
                ["3", "Y on X and M", "Path b is significant", "b = 0.40***"],
                ["4", "Same as step 3", "c′ is smaller than c", "c′ = 0.28** (partial)"],
            ], [14, 38, 70, 53], None)),
            ("note", "*** p &lt; .001, ** p &lt; .01. Numbers are illustrative, chosen so that c = c′ + a × b."),
            ("h2", "The Sobel test: testing the indirect effect directly"),
            ("p",
             "The causal steps show a pattern of significant paths, but they never test the indirect effect "
             "itself. They do not tell us whether the drop from c to c′ is larger than chance. The <b>Sobel test</b> "
             "(Sobel, 1982) fills this gap. It tests whether the relationship between X and Y has been "
             "significantly reduced after the mediator is included, which is the same as asking whether the "
             "indirect effect a × b is significantly different from zero. The test divides the indirect effect by "
             "its estimated standard error:<br/>"
             "z = a·b / √(b²·s<sub>a</sub>² + a²·s<sub>b</sub>²)<br/>"
             "where s<sub>a</sub> and s<sub>b</sub> are the standard errors of a and b. The result is read as a "
             "z-value: if |z| &gt; 1.96, the indirect effect is significant at p &lt; .05. With the illustrative "
             "values a = 0.55 (s<sub>a</sub> = 0.08) and b = 0.40 (s<sub>b</sub> = 0.09), z = 0.22 / √(0.16 × "
             "0.0064 + 0.3025 × 0.0081) = 0.22 / 0.059 ≈ 3.73, so p &lt; .001 and the mediation effect is "
             "significant. Online calculators (for example quantpsy.org/sobel) do this computation."),
            ("p",
             "The Sobel test is more accurate than the Baron and Kenny steps, but it has low statistical power. "
             "The reason is its key assumption: it treats a × b as normally distributed. In fact, the product of "
             "two coefficients usually has a skewed sampling distribution, especially in small samples, so the "
             "normal-based p-value is wrong and real effects are often missed. Large samples are therefore needed. "
             "The rule of thumb of MacKinnon et al. (2002) is about 1,000 cases to detect a small effect, 100 "
             "cases for a medium effect and 50 cases for a large effect."),
            ("h2", "Bootstrapping the indirect effect"),
            ("p",
             "The <b>bootstrap method</b> (Preacher &amp; Hayes, 2004) tests the same indirect effect without "
             "assuming normality. Its main advantage over the Sobel test is higher power. The idea is to let the "
             "data show how much a × b would vary from sample to sample. The procedure has four steps. First, from "
             "your sample of N cases, draw a new sample of the same size N at random <i>with replacement</i>, so "
             "that some cases appear twice and others not at all. Second, estimate a and b in this resample and "
             "compute a × b. Third, repeat this many times, for example 5,000 times; the 5,000 values approximate "
             "the sampling distribution of the indirect effect, whatever its shape. Fourth, sort the values and "
             "take the middle 95% (from the 2.5th to the 97.5th percentile) as the 95% confidence interval. The "
             "mean of the bootstrap values is the point estimate."),
            ("p",
             "The decision rule is simple: if zero does <i>not</i> fall inside the confidence interval, the "
             "indirect effect is significant and mediation is supported. For example, an interval of [0.10, 0.36] "
             "excludes zero, so the indirect effect of 0.22 is significant. An interval of [−0.03, 0.30] includes "
             "zero, so mediation is not supported. Hayes provides a macro (PROCESS) that runs the bootstrap "
             "directly in SPSS. Bootstrapping is preferred today for three reasons: it does not assume a normal "
             "distribution of a × b, it has more power, and it works with moderate sample sizes. Because the "
             "resamples are random, results can differ slightly between runs, so report the number of resamples."),
            ("figure", ("c3_bootstrap", 145, "Figure 3.3 · Bootstrapping the indirect effect (illustrative). Each bar counts resamples with a given value of a × b. The middle 95% of the values forms the confidence interval; it does not include zero, so the indirect effect is significant. The distribution is slightly skewed, which the Sobel test ignores.")),
            ("h2", "The modern view of Baron and Kenny"),
            ("p",
             "Methodologists now criticize Step 1. The total effect c does not have to be significant for "
             "mediation to exist. For example, if X has a positive indirect effect through one mediator and a "
             "negative direct effect, the two can cancel out so that c is close to zero, even though a real "
             "mediation process is present. Small samples can also leave c non-significant while a × b is "
             "significant. For this reason, current practice (for example Hayes, and Zhao, Lynch and Chen, 2010) "
             "treats the significance of the indirect effect a × b, tested with a bootstrap confidence interval, "
             "as the main evidence for mediation, and uses c and c′ to describe the type of mediation. The causal "
             "steps remain useful as a clear description of the paths, and they are still what exam questions ask "
             "you to explain."),
            ("h2", "Writing up a mediation result"),
            ("p",
             "A results paragraph should report every path with its coefficient and significance, the indirect "
             "effect with its confidence interval, and the conclusion. Example: “Social support was positively "
             "related to hopefulness (a = 0.55, p &lt; .001), and hopefulness was positively related to "
             "well-being when controlling for social support (b = 0.40, p &lt; .001). The total effect of social "
             "support on well-being was significant (c = 0.50, p &lt; .001) and decreased but remained significant "
             "when hopefulness was included (c′ = 0.28, p &lt; .01). The indirect effect was 0.22, 95% bootstrap "
             "CI [0.10, 0.36], based on 5,000 resamples; the Sobel test agreed (z = 3.73, p &lt; .001). Thus "
             "hopefulness partially mediated the effect of social support on well-being, supporting Hypothesis "
             "2.” Mediation can also be tested within structural equation modeling (Chapter 4), where several "
             "mediators and latent variables can be modeled together with the same bootstrap logic."),
            ("p",
             "<b>Common mistakes.</b> Claiming mediation only because steps 1–3 are significant, without testing "
             "a × b. Calling mediation “full” in a small sample just because c′ is not significant, when low "
             "power may be the reason. Ignoring the time order: measuring X, M and Y at the same moment and still "
             "claiming a causal chain, or ignoring that Y might cause M. Forgetting to control for X when testing "
             "b. Reporting the Sobel test alone in a small sample instead of a bootstrap interval."),

            # ------------------------------------------------------------------ 4. MODERATION
            ("h2", "Moderation: when and for whom"),
            ("p",
             "A <b>moderator</b> (Z) is a variable that alters the direction or strength of the relationship "
             "between a predictor X and an outcome Y. Statistically, moderation is simply an <b>interaction</b>: "
             "the effect of one variable depends on the level of another. The difference from mediation is "
             "fundamental. A mediator is caused by X and lies on the path from X to Y; a moderator is not caused "
             "by X and does not lie on the path, but acts on the arrow from X to Y. Gender, for example, can "
             "moderate the effect of support, but support cannot change a person’s gender."),
            ("p",
             "The running example in this section asks whether the effect of <b>unhelpful social support</b> (X; "
             "for example criticism disguised as advice) on <b>depression</b> (Y) differs between men and women "
             "(Z = gender). The hypothesis comes from theory: because relationships are more important to women "
             "than to men (Cross &amp; Madson, 1997), the positive relationship between unhelpful support and "
             "depression should be stronger for women. Moderators, and the expected type of interaction, must be "
             "chosen <i>a priori</i> from theory, not found by trying many variables after the data are in."),
            ("p",
             "There are three types of interaction. In an <b>enhancing</b> interaction, increasing the moderator "
             "further increases the effect of the predictor; the gender hypothesis is of this type if women are "
             "coded higher. In a <b>buffering</b> interaction, increasing the moderator decreases (lessens) the "
             "effect of the predictor; for example, social support may weaken the effect of stress on illness. In "
             "an <b>antagonistic</b> interaction, increasing the moderator reverses the effect of the predictor; "
             "for example, counselling may help people with low support but become harmful for people with high "
             "support."),
            ("h2", "Testing moderation with regression, step by step"),
            ("p",
             "Moderation is tested with multiple regression. This keeps continuous variables continuous. A very "
             "common but poor practice is to split a continuous variable into “high” and “low” groups so that an "
             "ANOVA can be run; this throws away information and lowers power. In the simulated data for the "
             "example, both measures had good reliability (alpha = 0.8), support was rated on a 5-point Likert "
             "scale, depression on a 10-point Likert scale, and there were equal numbers of men and women."),
            ("p",
             "<b>Step 1: code categorical variables.</b> A categorical variable is represented by code (dummy) "
             "variables, and the number needed is the number of categories minus one. Gender has two levels, so "
             "one code variable is enough: female = 1, male = 0. The group coded 0 (men) becomes the reference "
             "group."),
            ("p",
             "<b>Step 2: center or standardize continuous variables.</b> To <i>center</i> a variable, subtract its "
             "mean from every score; to <i>standardize</i> it, also divide by the standard deviation: std_support "
             "= (actual score − mean score) / SD. There are two reasons. First, a product term is usually highly "
             "correlated with the variables it is made from, and highly correlated predictors cause many problems "
             "in multiple regression (multicollinearity: unstable coefficients and large standard errors). "
             "Centering reduces this correlation. Second, after centering, zero means “average,” so the main "
             "effects become meaningful: each one is the effect of a variable at the average level of the other."),
            ("p",
             "<b>Step 3: create the product term.</b> Multiply the predictor by the moderator: interact = "
             "std_support × gender. This new variable carries the interaction."),
            ("p",
             "<b>Step 4: enter the variables in two steps.</b> In the first regression, enter the predictor and "
             "the moderator (std_support and gender) with depression as the outcome. In the second regression, "
             "add the product term. Entering the product term last shows how much it adds beyond the two main "
             "effects."),
            ("p",
             "<b>Step 5: test and interpret.</b> Interpretation has three parts: interpret the effects of the "
             "predictor and the moderator, test the significance of the moderator effect, and plot a significant "
             "moderator effect. To test it, check whether the coefficient of the product term is significant and "
             "whether R² (the share of variance in depression explained by the model) increases significantly "
             "from the first to the second regression. This increase is called ΔR². If the interaction improves "
             "the model, R² must rise, and the rise must be significant."),
            ("caption", "Worked example (illustrative numbers) · Dependent variable: depression"),
            ("table", ([
                ["Variable", "Regression 1: main effects", "Regression 2: + interaction"],
                ["Unhelpful support (standardized)", "0.40***", "0.25**"],
                ["Female (1 = female, 0 = male)", "0.30*", "0.28*"],
                ["Unhelpful support × Female", "", "0.35**"],
                ["R² / ΔR²", "0.20", "0.24 / ΔR² = 0.04**"],
            ], [65, 55, 55], 1)),
            ("note", "* p &lt; .05, ** p &lt; .01, *** p &lt; .001. Numbers are illustrative."),
            ("h2", "Reading the coefficients and simple slopes"),
            ("p",
             "The interaction coefficient is 0.35 and significant, and R² rises from 0.20 to 0.24 (ΔR² = 0.04, "
             "p &lt; .01). So gender moderates the effect of unhelpful support on depression. The positive sign "
             "means that the slope of support is 0.35 higher for women than for men: an enhancing effect for "
             "women, as hypothesized."),
            ("p",
             "Now the most important rule. In a model with an interaction, every regression coefficient is the "
             "effect of that variable when all other variables are 0. What 0 means depends on the coding. For "
             "gender, 0 means male, so the support coefficient in regression 2 (0.25) is the effect of support "
             "<i>for men</i>, not for everyone. For a centered continuous variable, 0 means average, so the gender "
             "coefficient (0.28) is the difference between women and men at average support. For this reason, "
             "main effects should be interpreted only after the interaction term has been added, in the full "
             "model, and only with this conditional meaning."),
            ("p",
             "A <b>simple slope</b> is the effect of X at one chosen value of the moderator. For men (female = 0) "
             "the slope is 0.25. For women (female = 1) it is 0.25 + 0.35 = 0.60. So one standard deviation more "
             "unhelpful support goes with 0.25 points more depression for men and 0.60 points more for women. To "
             "plot the interaction, compute predicted depression at low support (−1 SD) and high support (+1 SD) "
             "for each group and draw one line per group. From −1 SD to +1 SD, the men’s line rises by 2 × 0.25 = "
             "0.50 points and the women’s line by 2 × 0.60 = 1.20 points: a flat line and a steep line that "
             "diverge. Lines that are not parallel show an interaction. When the moderator is continuous, you "
             "compute and plot the slope of X at low (−1 SD), medium (mean) and high (+1 SD) values of the "
             "moderator, and you can test whether each simple slope differs from zero."),
            ("figure", ("c3_interaction", 120, "Figure 3.4 · Interaction plot for the worked example. From −1 SD to +1 SD of unhelpful support, predicted depression rises by 0.50 for men and by 1.20 for women. The lines are not parallel: gender moderates the effect.")),
            ("h2", "A management example and writing up moderation"),
            ("p",
             "In management research, moderation hypotheses are very common. Li and Tang (2010) studied CEOs of "
             "Chinese firms and argued that CEO hubris (exaggerated self-confidence) increases firm risk taking, "
             "and that this effect is stronger when managers have more <i>managerial discretion</i>, that is, more "
             "freedom of action. Hubris is X, risk taking is Y and discretion is the moderator Z: hubris matters "
             "more when the CEO has room to act on it. This is an enhancing interaction, tested with a product "
             "term of hubris and discretion."),
            ("p",
             "A write-up reports the product term, ΔR² and the simple slopes. Example: “In Model 2, the interaction "
             "between unhelpful support and gender was positive and significant (β = 0.35, p &lt; .01) and "
             "explained additional variance in depression (ΔR² = 0.04, p &lt; .01). Simple slope analysis showed "
             "that unhelpful support was more strongly related to depression for women (b = 0.60) than for men "
             "(b = 0.25), as shown in Figure 1. Hypothesis 3 is supported.”"),
            ("p",
             "<b>Common mistakes.</b> Splitting a continuous variable at the median and running an ANOVA. "
             "Forgetting to center or standardize, which makes main effects meaningless and inflates "
             "multicollinearity. Reading a main effect in the interaction model as an overall effect, when it is "
             "the effect at zero of the other variable. Concluding moderation from a significant product term "
             "without checking ΔR² or plotting the slopes. Choosing moderators after looking at the data. "
             "Confusing a moderator with a mediator."),

            # ------------------------------------------------------------------ 5. COMPARISON
            ("h2", "Mediator or moderator? A side-by-side comparison"),
            ("p",
             "The table brings the two ideas together. To decide which role a third variable plays, ask two "
             "questions. First, can X change the third variable? Training can change skills, so skills can be a "
             "mediator; training cannot change gender or a firm’s industry, so those can only be moderators. "
             "Second, what does the theory say: does the variable <i>explain</i> the effect (mediator) or "
             "<i>condition</i> it (moderator)? The same variable can play different roles in different studies, "
             "so the theory, not the variable, decides."),
            ("table", ([
                ["", "Mediation", "Moderation"],
                ["Question answered", "How or why does X affect Y?", "When, or for whom, does X affect Y?"],
                ["Place of the third variable", "Between X and Y: X → M → Y", "Acts on the arrow X → Y"],
                ["Caused by X?", "Yes, X changes M", "No, Z is independent of X"],
                ["Statistical model", "Three regressions: Y on X; M on X; Y on X and M",
                 "Y on X and Z, then add the product X × Z"],
                ["Key result", "Indirect effect a × b with Sobel z or bootstrap CI",
                 "Product term coefficient, ΔR², simple slopes"],
                ["Types", "Full or partial mediation", "Enhancing, buffering, antagonistic"],
                ["Typical example", "Support → hopefulness → well-being",
                 "Gender changes the effect of unhelpful support on depression"],
            ], [37, 69, 69], None)),
            ("terms", [
                ("Cronbach’s alpha", "Index of internal consistency: how well the items of one scale agree; at least .70, ideally .80 or higher."),
                ("Convergent / discriminant validity", "A measure correlates strongly with measures of the same construct and weakly with unrelated ones."),
                ("Indirect effect", "a × b: the part of X’s effect on Y that passes through the mediator; c = c′ + a × b."),
                ("Full / partial mediation", "The direct effect c′ drops to zero (full) or only becomes smaller (partial)."),
                ("Bootstrap CI", "Confidence interval for a × b from thousands of resamples; mediation if it excludes zero."),
                ("Interaction (product) term", "X × Z added to the regression; if significant, Z moderates the effect of X."),
                ("Simple slope", "The effect of X at one chosen value of the moderator, such as men, women, or ±1 SD."),
            ]),
            ("remember",
             "A measure must be reliable (consistent) before it can be valid (correct). A mediator explains "
             "<i>how</i> X affects Y (X → M → Y): follow Baron and Kenny’s steps, then test the indirect effect "
             "a × b with the Sobel test or, better, a bootstrap confidence interval that excludes zero. A "
             "moderator explains <i>when</i> X affects Y: center the variables, add the product term X × Z, "
             "check its coefficient and ΔR², and interpret simple slopes, remembering that each main effect is the "
             "effect when the other variable is zero."),
        ],
    },
]
