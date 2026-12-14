"""Text of the study book. Paragraph markup: <b>, <i>, <br/>; write '<' as '&lt;'."""

COURSE_MAP = [
    ["Session", "Chapter", "Topic", "Assigned paper"],
    ["1 · Sep 15", "1", "Introduction; scientific research process", "Wellman et al. (2023), multimethod research in AMJ"],
    ["2 · Sep 20", "2", "Theory development; research design", "Whetten (1989); Sutton and Staw (1995); Weick; DiMaggio; Davis (1971); Tihanyi (2020)"],
    ["3 · Sep 22", "3", "Survey research; mediation and moderation", "Li and Tang (2010), CEO hubris and risk taking"],
    ["4 · Sep 29", "4", "Structural equation modeling (AMOS)", "Li, Yi and Cui (2017), inward and outward activities"],
    ["5 · Oct 13", "5", "Experimental research", "Jia et al. (2024), AI and employee creativity"],
    ["6 · Oct 20", "6", "Longitudinal design; panel data (Stata)", "Chatterjee and Hambrick (2007), narcissistic CEOs"],
    ["7 · Oct 27", "7", "Endogeneity; instrumental variables", "Jeong, Kang and Byron (2026), female strategic leadership"],
    ["8 · Nov 3", "8", "Quasi-experiments: difference-in-differences", "Bai and Ru (2024), carbon emissions trading"],
    ["9 · Nov 10", "9", "Regression discontinuity design", "Flammer (2015), CSR and financial performance"],
    ["10 · Nov 17", "10", "Event study", "Martin, Borah and Palmatier (2017), data privacy"],
    ["11 · Nov 24", "11", "Qualitative research; grounded theory", "Bednar and Brown (2024), organizational ghosts"],
    ["12 · Dec 1", "12", "Case study", "Su, Gao and Tan (2024), optimal distinctiveness"],
    ["13 · Dec 8", "13", "LLM-based research methods", "Yang et al. (2025), geopolitical risk and supply chains"],
]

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

RESULTS_PAGES = [
    {
        "title": "Chapter R · Reading results of the models (part 1: what each number means)",
        "topics": "Extra skill chapter used in Sessions 3–10 · dependent variable, coefficient, standard error, "
                  "t-value, p-value, confidence interval, stars, R², N, fixed effects, clustered errors",
        "blocks": [
            ("p", "Almost every quantitative paper in this course has a moment of truth: a table full of numbers. "
                  "The authors say that training raises performance, or that a new law changed firm value, and the "
                  "table is their evidence. Many students look at the table, see stars, and stop there. This chapter "
                  "shows a calmer way. You read the table in five steps, always in the same order, and at the end "
                  "you can say in one plain sentence whether the hypothesis is supported."),
            ("h2", "Step 1 · What is being explained, and in which sample?"),
            ("p", "Start with the title and the notes, not with the numbers. Find the <b>dependent variable</b> (DV), "
                  "the outcome the model explains, for example team performance. Then check the sample: who or what "
                  "is observed (people, teams, firms, firm-years) and how many observations there are (<b>N</b>). "
                  "Finally look at the columns. Model 1 usually contains only control variables. Later models add the "
                  "main variable and then interactions. Each column is a separate regression."),
            ("h2", "Step 2 · The coefficient: direction and size"),
            ("p", "The number next to a predictor is its <b>coefficient</b> (written b or β). The sign gives the "
                  "direction. A positive value means that when X goes up, Y tends to go up; a negative value means Y "
                  "tends to go down. The size tells how much Y changes when X rises by one unit, holding the other "
                  "variables in the model constant. If training is measured in hours and the coefficient is 0.38, one "
                  "extra hour goes with a 0.38-point higher performance score. For a dummy variable (0/1), the "
                  "coefficient is the difference from the reference group. If both X and Y are in logarithms, the "
                  "coefficient is roughly a percent-to-percent effect. The <b>constant</b> is the predicted Y when all "
                  "predictors are zero; it is rarely interesting."),
            ("h2", "Step 3 · Uncertainty: standard error, t, p and the confidence interval"),
            ("p", "The number in parentheses is usually the <b>standard error (SE)</b>. It tells how much the "
                  "estimate would move if we drew another sample. Dividing the coefficient by its SE gives the "
                  "<b>t-value</b> (in SEM and logit models it is called z or critical ratio). A |t| above about 1.96 "
                  "means the estimate is far from zero compared with its noise. Software turns t into a "
                  "<b>p-value</b>: if the true effect were zero, the p-value is the chance of getting an estimate at "
                  "least this far from zero. A small p is evidence against “no effect.” It is <i>not</i> the "
                  "probability that the hypothesis is true, and it says nothing about how large the effect is. The "
                  "<b>95% confidence interval</b> is about b ± 1.96 × SE. For 0.38 (0.10) it is 0.18 to 0.58. When "
                  "the interval does not include zero, the result is significant at the 5% level."),
            ("h2", "Step 4 · Stars: a short code for p-values"),
            ("table", ([
                ["Symbol", "Meaning", "How to say it in your text"],
                ["no mark", "p ≥ .10 (or ≥ .05)", "not statistically significant; no reliable evidence of an effect"],
                ["†", "p &lt; .10", "marginal, weak evidence; most journals do not count it as support"],
                ["*", "p &lt; .05", "significant at the 5% level"],
                ["**", "p &lt; .01", "significant at the 1% level; strong evidence"],
                ["***", "p &lt; .001", "significant at the 0.1% level; very strong evidence against zero"],
            ], [22, 34, 124], None)),
            ("p", "Always read the note under the table, because some journals use * for p &lt; .10. More stars mean "
                  "stronger evidence against zero. They do <i>not</i> mean a bigger or more important effect."),
            ("h2", "Step 5 · Fit and the fine print"),
            ("p", "<b>R²</b> is the share of variation in Y that the model explains; in panel models you often see "
                  "<b>within R²</b>, which counts only change inside each unit over time. <b>ΔR²</b> shows what a new "
                  "block of variables adds. The notes tell you which <b>fixed effects</b> are included (firm, year, "
                  "industry) and whether standard errors are <b>robust</b> or <b>clustered</b> (for example by firm). "
                  "These details tell you which comparison produces the coefficient, so they matter as much as the stars. "
                  "<b>Adjusted R²</b> corrects R² for the number of predictors, and the <b>F-test</b> at the bottom asks "
                  "whether all predictors together explain anything. Some tables also report <b>standardized "
                  "coefficients</b>, where every variable is measured in standard deviations, so sizes can be compared "
                  "across predictors. In logit models the coefficients are log-odds; authors often add odds ratios or "
                  "marginal effects to make the size easier to read."),
        ],
    },
    {
        "title": "Chapter R · Reading results of the models (part 2: a synthetic table, step by step)",
        "topics": "Practice table with made-up numbers · main effect, moderation, simple slopes, "
                  "supported or not supported, common mistakes, writing the Results paragraph",
        "blocks": [
            ("p", "Imagine 640 team-year observations from manufacturing firms. <b>H1:</b> training hours are "
                  "positively related to team performance. <b>H2:</b> team autonomy strengthens this relation."),
            ("caption", "Synthetic Table S1 · Dependent variable: team performance (1–7 scale) · OLS with fixed effects "
                        "· numbers are invented for practice"),
            ("table", (SYNTH_TABLE, [70, 36.6, 36.6, 36.6], 1)),
            ("note", "Notes: standard errors clustered by firm in parentheses. † p &lt; .10; * p &lt; .05; ** p &lt; .01; "
                     "*** p &lt; .001. Autonomy is standardized (mean 0, SD 1)."),
            ("h2", "Reading the table line by line"),
            ("p", "<b>Model 1</b> contains autonomy and the controls. None of them has a star, so none of them has a "
                  "reliable relation with performance on its own. That is normal for a baseline model. <b>Model 2</b> adds "
                  "training hours. The coefficient is 0.38 with SE 0.10, so t ≈ 3.8 and p &lt; .001 (three stars). The "
                  "sign is positive, as H1 predicted, so <b>H1 is supported</b>. Within R² rises from 0.09 to 0.16, and "
                  "ΔR² = 0.07*** says this improvement is itself significant."),
            ("p", "<b>Model 3</b> adds the product term Training × Autonomy. Its coefficient is 0.22 (SE 0.07, p &lt; .01). "
                  "A positive interaction on top of a positive main effect means the training effect becomes stronger "
                  "when autonomy is higher, which is exactly H2. So <b>H2 is supported</b>. Because autonomy is "
                  "standardized, the training coefficient in Model 3 (0.31) is now the effect of training for a team "
                  "with <i>average</i> autonomy. <b>Simple slopes</b>: at one SD above average autonomy the effect is "
                  "0.31 + 0.22 = 0.53; at one SD below it is 0.31 − 0.22 = 0.09. Firm size and tenure never have stars, "
                  "so do not build a story about them. Firm and year fixed effects mean the estimates come from changes "
                  "within the same firm over time."),
            ("h2", "Six common mistakes"),
            ("p", "(1) Reading stars as size: 0.04*** can matter less than 0.40* if the scales are different. "
                  "(2) Treating “not significant” as proof of zero: with a small sample a real effect can be missed. "
                  "(3) Forgetting practical size: with a very large N, tiny effects become significant. "
                  "(4) Ignoring the sign: a significant coefficient with the wrong sign means the hypothesis is "
                  "<i>not</i> supported. (5) Interpreting a main effect in an interaction model as if it were general; "
                  "it is the effect when the moderator equals zero. (6) Calling an association a cause; only the "
                  "design (experiment, IV, DiD, RDD) can carry a causal claim."),
            ("h2", "Writing the Results paragraph"),
            ("p", "“Table S1 reports fixed-effects regressions of team performance. In Model 2, training hours are "
                  "positively related to performance (b = 0.38, SE = 0.10, p &lt; .001), supporting H1. In Model 3, the "
                  "interaction between training and autonomy is positive and significant (b = 0.22, SE = 0.07, "
                  "p &lt; .01): the effect of training is 0.53 at high autonomy and 0.09 at low autonomy, supporting "
                  "H2. All models include firm and year fixed effects (N = 640).”"),
            ("remember", "Read in the same order every time: DV and sample → sign → size → SE, p and stars → fit and "
                         "notes. Then say plainly “supported” or “not supported.”"),
        ],
    },
]

CHAPTERS = [
    # ------------------------------------------------------------------ 1
    {
        "title": "Chapter 1 · Introduction to empirical research in management",
        "topics": "Session 1 · why quantitative research, where good papers are published, constructs and variables, "
                  "hypotheses, operational definitions, types of variables, the research process, common problems in manuscripts",
        "blocks": [
            ("p", "Imagine a manager who says, “Flexible working hours make people more productive.” That is an opinion. "
                  "A researcher asks how we could check it with data that other people can also inspect. Session 1 is "
                  "about this first step. <b>Empirical</b> research means research based on observation and data. In "
                  "management it is a public craft: you ask a clear question, define the ideas you study, measure them, "
                  "choose a design and present evidence that others can check and repeat. The slides give three reasons "
                  "for quantitative work: the methods are standardized, they are public, so in principle anyone can "
                  "repeat your study, and they force you to think hard about how to measure each key factor."),
            ("p", "Good research lives in good journals. The A-list includes Academy of Management Journal (AMJ), Academy "
                  "of Management Review (AMR), Administrative Science Quarterly (ASQ), Strategic Management Journal, "
                  "Organization Science, Journal of Applied Psychology and Journal of International Business Studies. "
                  "AMJ accepts only about 10–12% of submissions and publishes both theory-building and theory-testing "
                  "work. Its best-paper awards show what the field values: an important problem, strong theory and "
                  "rigorous methods. You find papers through the library, Google Scholar and working-paper sites such "
                  "as SSRN and NBER."),
            ("h2", "The vocabulary of research"),
            ("p", "A <b>construct</b> is an abstract idea that we cannot observe directly, such as “academic ability.” A "
                  "<b>variable</b> is something we can measure and give a number. In the lecture example, socioeconomic "
                  "status is measured by income and job prestige, ability by math and language skills, and achievement "
                  "by grades and years of schooling. <b>Propositions</b> link constructs; <b>hypotheses</b> link "
                  "measurable variables and say how they are related. Causal paths can be direct (X → Y), reciprocal "
                  "(X and Y affect each other) or indirect (X → Z → Y). An <b>operational definition</b> states exactly "
                  "how a variable will be measured. Even age can be measured in many ways: guessing, checking an ID card, "
                  "asking the number of years, or asking for an age category. Justify your choice and keep the unit "
                  "and level of analysis consistent."),
            ("p", "Variables come in types. <b>Categorical</b> variables are binary (student or not) or nominal "
                  "(ethnicity). <b>Ordinal</b> variables have an order, like a Likert scale. <b>Metric</b> variables are "
                  "interval (distances are meaningful) or ratio (distances plus a true zero). In a model, variables "
                  "also have roles: the <b>independent</b> variable is the proposed cause, the <b>dependent</b> "
                  "variable is the effect, a <b>mediator</b> is the process in between, a <b>moderator</b> is the "
                  "context that changes the relation, and <b>controls</b> stand for alternative causes."),
            ("h2", "The research process and common problems"),
            ("p", "The simplified process runs: research question → literature review → theory and hypotheses → "
                  "empirical study. <b>Theory-testing</b> (deductive) research begins with a theory and tests it. "
                  "<b>Theory-building</b> (inductive) research begins with data and ends with a theory. Wallace’s "
                  "wheel of science joins the two: theories give hypotheses, hypotheses guide observations, "
                  "observations become empirical generalizations, and these feed back into theory. An AMR paper "
                  "stops at theory; an AMJ theory-testing paper goes from theory to data; an AMJ theory-building "
                  "paper goes from data to theory. Reviewers often "
                  "reject papers for the same reasons: a vague question, too many poorly defined constructs, hypotheses "
                  "without theory, measures that do not match constructs, cross-sectional data used for causal claims, "
                  "weak controls, no sampling plan, common method variance, and conclusions that go beyond the results. "
                  "This list is a useful checklist for your own proposal."),
            ("terms", [
                ("Construct", "An abstract idea (e.g., job satisfaction) that must be measured through indicators."),
                ("Operational definition", "The exact procedure used to measure a variable in one study."),
                ("Hypothesis", "A testable statement that two or more measurable variables are related in a stated way."),
                ("Unit of analysis", "Who or what is studied: individual, team, firm, country."),
                ("Common method variance", "Shared bias when X and Y come from the same person or the same survey."),
            ]),
            ("remember", "Write the question, name the constructs, and say how each construct becomes a variable. "
                         "Every later week builds on this habit."),
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "title": "Chapter 2 · Theory development and research design",
        "topics": "Session 2 · purposes of research, Popper and falsification, what a theory is, Whetten’s building "
                  "blocks, judging contributions, what theory is not, “interesting” versus “important”, from question to proposal",
        "blocks": [
            ("p", "A student says, “I want to study AI at work.” That is a topic, not yet a question, and far from a "
                  "theory. Session 2 shows how to move from a topic to a theory and then to a research design. The goal "
                  "of science is to explain, predict and control phenomena, and its truth rests on logic and evidence "
                  "that agree with each other. Research has three purposes. <b>Exploration</b> satisfies curiosity, "
                  "checks whether a bigger study is feasible and develops methods. <b>Description</b> answers what, "
                  "where, when and how. <b>Explanation</b> answers why."),
            ("p", "Karl Popper added a key idea: a theory can never be proven true forever, but it can be "
                  "<b>falsified</b>, shown to be wrong with some degree of certainty. Testing improves theories; theories "
                  "that cannot be tested and revised should be dismissed. Social theory is about what <i>is</i>, not "
                  "what <i>should be</i>. A theory is a system of logically connected, non-contradictory statements "
                  "from which testable hypotheses can be derived."),
            ("h2", "Building blocks and contribution"),
            ("p", "Whetten (1989) says a complete theory has four elements. <b>What</b>: which factors belong in the "
                  "explanation, enough to be complete but few enough to be simple. <b>How</b>: how the factors are "
                  "related. <b>Why</b>: the psychological, economic or social logic behind the relations. <b>Who, "
                  "where, when</b>: the boundary conditions. A real contribution changes the what or how, challenges "
                  "the why, or adds moderators for who, where and when. Reviewers ask: What is new? So what? Why so? "
                  "Is it well done and well written? Why now? Who cares? A good theory explains many phenomena, is "
                  "simple and is supported by evidence. Upper echelons theory is the lecture example: executives’ "
                  "values and thinking, visible in age or education, shape how they read situations, which shapes "
                  "strategic choices and finally performance."),
            ("p", "Sutton and Staw (1995) list what theory is <b>not</b>: data, a list of variables, a diagram, a set "
                  "of hypotheses, or a literature review. Each can support theory, but none explains <i>why</i>. Weick "
                  "replies that theorizing is a process and imperfect steps still have value; DiMaggio adds that "
                  "theory has several roles, not only explanation."),
            ("h2", "Interesting and important"),
            ("p", "Davis (1971) argues that theories are remembered because they are <b>interesting</b>: they deny one "
                  "assumption the audience takes for granted (“what seems X is really non-X”). Denying nothing is "
                  "obvious; denying everything is absurd. Tihanyi (2020) warns that the field now chases surprise too "
                  "much and asks for <b>important</b> questions with real impact on organizations and society."),
            ("h2", "From question to design"),
            ("p", "A good research question is one you care about and others care about, is neither too broad nor "
                  "too narrow, can be done with your time and resources, and can be measured with available data. "
                  "Ideas for an angle come from personal experience, theory, observation, current events and reading; "
                  "narrowing the question is a repeated process. The question points to an approach: a new issue "
                  "suggests qualitative work, a causal relation suggests an experiment, a correlation suggests a survey. "
                  "Designing the project then follows nine steps: define the purpose (exploratory, descriptive or "
                  "explanatory), specify the concepts, choose a method, decide how to measure, decide whom to study, "
                  "collect, process and analyze the data, and report. A proposal contains the problem, literature "
                  "review, subjects, measurement, data collection, analysis, schedule, budget and ethics review. "
                  "Contributions can be theoretical (new constructs, phenomena, findings or perspectives) or "
                  "methodological (new measures or methods)."),
            ("terms", [
                ("Falsification", "Testing a theory by trying to show it is wrong; a theory is never finally proven."),
                ("Proposition / hypothesis", "A proposition links abstract constructs; a hypothesis links measurable variables."),
                ("Boundary conditions", "The who, where and when that limit where a theory holds."),
                ("Parsimony", "Explaining as much as possible with as few factors as possible."),
                ("Contribution", "What a paper changes in what scholars know: what, how, why, or boundaries."),
            ]),
            ("remember", "A design is only as clear as the theory behind it. State what, how, why and the boundaries "
                         "before you choose a method."),
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "title": "Chapter 3 · Survey research, measurement, mediation and moderation",
        "topics": "Session 3 · what a survey is, sampling, sample size, question wording and order, survey modes, "
                  "nonresponse, reliability and validity, mediation (Baron–Kenny, Sobel, bootstrap), moderation (interactions)",
        "blocks": [
            ("p", "A company wants to know how satisfied its 20,000 employees are, but it cannot talk to all of them. "
                  "A <b>survey</b> is the standard answer: a fixed set of questions asked in the same way to a sample, "
                  "in order to estimate attitudes, behavior and attributes of a larger population. A survey is good "
                  "for estimating and comparing. It is not a deep conversation, not a record of real behavior, not "
                  "representative by default, and not a substitute for an experiment when the question is causal."),
            ("p", "Quality is built at six stages: question, instrument, sampling, fieldwork, data cleaning and "
                  "analysis. Three links decide whether you can generalize: the <b>population</b> (everyone the question "
                  "is about), the <b>sampling frame</b> (the list you can actually draw from) and the <b>sample</b>. "
                  "Probability sampling (simple random, stratified, cluster) allows statistical inference; convenience, "
                  "quota or snowball samples are fine for pilots only. With a random sample the margin of error is about "
                  "±10% for n = 100, ±5% for 400, ±3% for 1,000. A bigger sample does not fix a bad frame, leading "
                  "questions or self-selection."),
            ("h2", "Asking good questions"),
            ("p", "An abstract concept is broken into dimensions and indicators: “life satisfaction” becomes items like "
                  "“In most ways my life is close to ideal,” rated 1–5. Use 4–6 items per construct and write twice as "
                  "many at first. Avoid leading, double-barreled and loaded questions and answer options that do not "
                  "cover all cases. Put easy questions first, sensitive ones late and demographics last. Online surveys "
                  "are cheap but get lower response; face-to-face is costly but best for sensitive topics. Nonresponse "
                  "is a problem only if non-responders differ from responders; reminders, comparing early and late "
                  "responders, and weighting help. Ethics means consent, privacy, no harm and honest reporting."),
            ("p", "Every observed score is <b>true score + error</b>. <b>Reliability</b> is consistency (test–retest, "
                  "parallel forms, internal consistency). Cronbach’s alpha of .80 or more is acceptable, .70–.80 "
                  "marginal, below .70 questionable. <b>Validity</b> means measuring the right thing: content, face, "
                  "convergent, discriminant and criterion validity. An unreliable measure cannot be valid, but a "
                  "reliable one can still measure the wrong thing."),
            ("h2", "Mediation: how and why"),
            ("p", "A <b>mediator</b> explains how X affects Y. Baron and Kenny use three regressions: Me = aX, Y = cX, "
                  "and Y = c′X + bMe. Mediation needs a significant a and b, and c′ smaller than c. The <b>Sobel test</b> "
                  "checks whether the indirect effect a × b differs from zero, but it needs large samples. The "
                  "<b>bootstrap</b> (Preacher and Hayes) resamples the data thousands of times; if the 95% interval "
                  "of a × b does not include zero, the indirect effect is significant. Lecture example: hopefulness "
                  "mediates the link between social support and well-being in 99 adolescents."),
            ("h2", "Moderation: when and for whom"),
            ("p", "A <b>moderator</b> changes the strength or direction of the X–Y relation; statistically it is an "
                  "interaction. The effect can be enhancing, buffering or antagonistic. Steps: code categories as "
                  "dummies, center or standardize continuous variables, create the product X × Z, enter main effects "
                  "first and the product second, check whether R² rises significantly, and plot simple slopes at low, "
                  "medium and high Z. Do not cut a continuous variable into groups. The assigned paper by Li and Tang "
                  "(2010) tests whether managerial discretion moderates the effect of CEO hubris on risk taking."),
            ("terms", [
                ("Sampling frame", "The list or reachable set of units from which the sample is actually drawn."),
                ("Cronbach’s alpha", "Internal consistency of a multi-item scale; .80+ is acceptable."),
                ("Indirect effect", "The part of X’s effect on Y that passes through the mediator (a × b)."),
            ]),
            ("remember", "Mediation answers how or why; moderation answers when or for whom. Surveys estimate well "
                         "but carry causal claims only weakly."),
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "title": "Chapter 4 · Structural equation modeling (SEM), EFA and CFA",
        "topics": "Session 4 · latent variables, measurement and structural models, covariance logic, specification, "
                  "identification, estimation, fit indices, EFA versus CFA, nested model comparison, limitations",
        "blocks": [
            ("p", "Many ideas in management, such as self-esteem, commitment or trust, cannot be measured with one "
                  "question. We use several items and assume they all reflect one hidden concept. <b>Structural "
                  "equation modeling</b> lets you model these hidden (latent) concepts and the relations between them "
                  "in one step. SEM has many names: covariance structure analysis, causal modeling, path analysis, "
                  "confirmatory factor analysis, latent variable modeling. In short, it combines factor analysis and "
                  "regression, works with continuous and discrete variables, and gives both significance tests and "
                  "measures of overall model fit."),
            ("p", "The logic is simple to say. Your data give a <b>sample covariance matrix S</b>. Your model implies "
                  "a covariance matrix <b>Σ(θ)</b>. Estimation, usually maximum likelihood, chooses the parameters "
                  "that make Σ(θ) as close as possible to S; the differences form the residual matrix. A good model "
                  "uses fewer parameters than the p(p + 1)/2 unique variances and covariances, and its implied matrix "
                  "is not significantly different from S. In diagrams, boxes are measured variables, ovals are latent "
                  "variables, single-headed arrows are loadings or regression paths, and double-headed arrows are "
                  "covariances. The <b>measurement model</b> links items to latent factors; the <b>structural "
                  "model</b> links factors to each other."),
            ("h2", "Four steps: specify, identify, estimate, evaluate"),
            ("p", "<b>Specification</b> means drawing the model and writing one equation for every variable that "
                  "receives an arrow, for example S1 = λ1 × Academic self-esteem + e1. <b>Identification</b> asks whether "
                  "the model can be solved: degrees of freedom = unique elements − estimated parameters. With four "
                  "items there are 4 × 5 / 2 = 10 elements; four loadings and four error variances give df = 2. "
                  "Over-identified models (df > 0) are ideal because fit can be tested; just-identified models (df = 0) "
                  "cannot test fit; under-identified models cannot be estimated. A single factor needs at least three "
                  "indicators and a fixed scale (factor variance or one loading set to 1)."),
            ("p", "<b>Evaluation</b> happens at two levels. First, overall fit: χ² = fit function × (N − 1) should be "
                  "non-significant, but it grows with sample size, so we also use indices. GFI and AGFI above .90 are "
                  "good; standardized RMR below .05 is good; <b>CFI</b> above .90 is good, .93 better, .95 great; "
                  "<b>RMSEA</b> below .08 is good and below .05 better. If the model is rejected, do not interpret the "
                  "parameters. Second, each parameter: estimate ÷ SE gives a critical ratio read like a z-value."),
            ("h2", "EFA, CFA and comparing models"),
            ("p", "<b>Exploratory factor analysis</b> “takes what the data give you”: it searches for structure "
                  "without fixing the number of factors. <b>Confirmatory factor analysis</b> tests a structure stated in "
                  "advance, for example items S1–S4 for academic self-esteem and S5–S8 for relationship self-esteem, "
                  "with the two factors allowed to correlate. Once the CFA fits, the structural model is path analysis "
                  "with latent variables, such as illness perceptions → coping → depression. Nested models (one is a "
                  "restricted version of the other) are compared with the <b>χ² difference test</b>: with Δdf = 1, a "
                  "Δχ² of 3.84 or more means the fuller model fits better; otherwise keep the simpler one. Non-nested "
                  "models are compared with AIC, BIC or ECVI, where smaller is better."),
            ("p", "SEM is confirmatory and needs theory first. It is correlational, not causal by itself, and it needs "
                  "large samples: about 200 cases, or at least 10 per estimated parameter. A fancy technique does not "
                  "repair a weak design. The assigned paper by Li, Yi and Cui (2017) uses this kind of modeling."),
            ("terms", [
                ("Latent variable", "A concept not observed directly, measured through several indicators."),
                ("Factor loading", "How strongly an item reflects its latent factor."),
                ("Degrees of freedom", "Unique variances/covariances minus estimated parameters; must be ≥ 0."),
                ("CFI / RMSEA", "Fit indices: CFI ≥ .90–.95 is good; RMSEA ≤ .08 good, ≤ .05 better."),
                ("Nested models", "One model is the other with some paths removed; compare them with the χ² difference test."),
            ]),
            ("remember", "Check the measurement model first, then the structure. Do not read paths from a model that "
                         "does not fit."),
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "title": "Chapter 5 · Experiments and threats to validity",
        "topics": "Session 5 · classical experiment, random assignment, matching, double-blind designs, true, quasi, "
                  "natural and naturalistic experiments, pre-experimental designs, internal and external validity",
        "blocks": [
            ("p", "A bank wants to know if a new training program really improves service quality. If it gives the "
                  "training only to volunteers, better results may simply reflect who volunteered. The cleanest answer "
                  "is an <b>experiment</b>: take an action, assign it by chance, and observe the consequences. "
                  "Experiments suit limited, well-defined concepts and hypothesis testing. They are better for "
                  "explanation than for description, and they are the main tool for studying cause and effect."),
            ("p", "The <b>classical experiment</b> has three parts: an independent variable (the stimulus) and a "
                  "dependent variable (the effect); a pretest and a posttest; and an experimental group and a control "
                  "group. The five steps are: form at least two groups, assign people to them at random, measure the "
                  "outcome (pretest), introduce the treatment, and measure again (posttest). <b>Randomization</b> can use "
                  "a coin, a random number table or software; larger groups make the groups more similar. "
                  "<b>Matching</b> pairs similar people and puts one in each group. In a <b>double-blind</b> design "
                  "neither participants nor experimenters know who gets the treatment, which protects against the "
                  "Hawthorne effect and experimenter expectations."),
            ("h2", "Four kinds of experiments"),
            ("p", "A <b>true experiment</b> follows all five steps, in the lab or in the field. A <b>quasi-experiment</b> "
                  "lacks full random assignment. Example from the slides: one branch office adopts TQM and another keeps "
                  "the old method; after a year the TQM branch has higher quality. This is a quasi-experiment because "
                  "the branches were not randomly chosen, so other differences may explain the result. A <b>natural "
                  "experiment</b> happens by itself (a disaster, a new law) and the researcher only evaluates it. A "
                  "<b>naturalistic experiment</b> is arranged by the researcher in a real setting, such as measuring "
                  "drivers’ patience behind a car that does not move at a green light, or sending matched pairs of "
                  "applicants to test hiring discrimination. Natural experiments just happen; naturalistic ones are "
                  "made to happen."),
            ("p", "Weaker <b>pre-experimental</b> designs are common in practice: the one-shot case study (treatment, "
                  "then one measurement), the one-group pretest–posttest design (no control group), and the static-group "
                  "comparison (control group but no pretest and no randomization)."),
            ("h2", "Internal and external validity"),
            ("p", "<b>Internal validity</b> asks whether the treatment really caused the change. Threats include "
                  "<i>history</i> (outside events), <i>maturation</i> (people grow tired or learn), <i>testing</i> "
                  "(the pretest changes behavior; the Hawthorne effect), <i>placebo</i> and <i>experimenter "
                  "expectancy</i> (Pygmalion effect), <i>instrumentation</i> (measures change over time), "
                  "<i>regression to the mean</i> (extreme scores move toward average), <i>selection bias</i>, "
                  "<i>attrition</i> (if the worst cases drop out of one group, that group looks better), "
                  "<i>diffusion</i> of the treatment, <i>compensation</i> of the control group, "
                  "<i>compensatory rivalry</i> and <i>demoralization</i>."),
            ("p", "<b>External validity</b> asks whether the result holds for other people, settings and measures. "
                  "Students as subjects, sensitization by the pretest and narrow operationalizations all limit it. "
                  "Experiments isolate the effect and are easy to replicate, but lab settings can feel artificial. "
                  "Jia et al. (2024), the assigned paper, uses an experimental design to study when AI assistance "
                  "increases employee creativity."),
            ("terms", [
                ("Random assignment", "Using chance to decide who is treated, so groups are similar on average."),
                ("Control group", "Similar group that does not receive the treatment; shows what would happen anyway."),
                ("Hawthorne effect", "People change behavior because they know they are being studied."),
                ("Attrition", "Participants dropping out unevenly, which can bias the comparison."),
                ("Quasi-experiment", "An experiment-like comparison without full random assignment to groups."),
            ]),
            ("remember", "Random assignment is the strongest basis for a causal claim. If you did not randomize, name "
                         "the design honestly and list the threats that remain."),
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "title": "Chapter 6 · Longitudinal research and panel data",
        "topics": "Session 6 · cross-sectional versus longitudinal data, time series, pooled cross sections, panels, "
                  "long form and xtset, fixed effects, random effects, Hausman and other tests, clustered standard errors",
        "blocks": [
            ("p", "A cross-sectional study is a single photograph: one moment, different people. A longitudinal study "
                  "is a film: several moments, often the same people or firms. With one photo you can see that big "
                  "firms trade more, but you cannot see what happens to a firm when its trade grows. Session 6 is about "
                  "the film. There are three types of longitudinal data. <b>Time series</b> have many periods for few "
                  "units, such as one country’s GDP. <b>Pooled cross sections</b> draw a new sample each period. "
                  "<b>Panel data</b> follow the same units (people, firms, countries) over several periods. Panels let "
                  "us describe change, get better estimates of trends and move closer to causal analysis, for example "
                  "in policy evaluation."),
            ("p", "Before any model, the data must be in <b>long form</b>: one row per unit and period, variables in "
                  "columns. Wide data must be reshaped. In Stata you turn text IDs into numbers (encode), declare the "
                  "panel with <i>xtset country year</i>, and look at the data with <i>xtline</i>. A panel is "
                  "balanced if every unit appears in every year. <i>xtsum</i> splits variation into “between” (across "
                  "units) and “within” (over time inside a unit). Skewed variables such as GDP are often logged."),
            ("h2", "Fixed effects: comparing each unit with itself"),
            ("p", "The main problem panels solve is <b>unobserved heterogeneity</b>. Firms differ in culture or "
                  "business practices that we cannot measure. If these traits are linked to both X and Y, a simple "
                  "regression is biased. <b>Entity fixed effects</b> give each unit its own intercept: "
                  "Y<sub>it</sub> = α<sub>i</sub> + βX<sub>it</sub> + u<sub>it</sub>. They absorb everything stable about a unit, so β "
                  "reads: for a given firm, when X rises by one unit over time, Y changes by β. <b>Time fixed effects</b> "
                  "absorb shocks common to all units in a year, such as a national policy or a crisis. The price is "
                  "that variables that never change within a unit (for example industry or founding country) cannot be "
                  "estimated."),
            ("h2", "Random effects and choosing between models"),
            ("p", "<b>Random effects</b> assume the unit-specific part is not correlated with the predictors. Then the "
                  "model is more efficient and can include time-invariant variables, but if the assumption is wrong "
                  "the estimates are biased. The <b>Hausman test</b> compares FE and RE: if p &lt; .05, use fixed effects. "
                  "A joint test of year dummies (<i>testparm i.year</i>) with p &lt; .05 means time fixed effects are "
                  "needed. The Breusch–Pagan LM test compares random effects with simple pooled OLS; p &lt; .05 means "
                  "there are real panel effects."),
            ("p", "Panels also need checks on the errors. Heteroskedasticity (modified Wald test) calls for robust "
                  "standard errors. Serial correlation (Wooldridge test) makes standard errors too small and R² too "
                  "high, which matters in long panels. Cross-sectional dependence (Pesaran CD test) matters in long "
                  "macro panels and can be handled with Driscoll–Kraay errors. In practice, cluster standard errors "
                  "by unit. Commands: <i>xtreg, fe</i>; <i>xtreg, re</i>; <i>reghdfe</i> with absorb()."),
            ("p", "When you read Stata output from <i>xtreg, fe</i>, look at three R² values. <b>Within R²</b> shows how "
                  "well the model explains change inside units over time, and it is the one that matters for fixed "
                  "effects. <b>Between R²</b> and <b>overall R²</b> describe differences across units and the pooled "
                  "data. The line “corr(u_i, Xb)” shows how strongly the unit effects are related to the predictors. "
                  "The same fixed-effects model can be run as OLS with a dummy for every unit (LSDV), with "
                  "<i>xtreg</i>, or with <i>reghdfe</i>; the coefficients are the same."),
            ("p", "The assigned paper, Chatterjee and Hambrick (2007), follows CEOs and firms over years. CEO narcissism "
                  "is measured without asking the CEO: the size of the CEO’s photo in annual reports, prominence in "
                  "press releases, use of “I” in interviews, and pay relative to the second-highest executive. "
                  "Narcissistic CEOs choose bolder strategies and produce more extreme, less stable performance."),
            ("terms", [
                ("Long form", "Data layout with one row per unit and period, variables in columns."),
                ("Within variation", "Change inside the same unit over time; what fixed-effects models use."),
                ("Random effects", "Treats unit differences as random and unrelated to X; more efficient if true."),
                ("Fixed effects", "Unit (and/or time) intercepts that absorb stable unobserved differences."),
                ("Hausman test", "Compares FE and RE; p &lt; .05 means random effects are biased, so use FE."),
            ]),
            ("remember", "Panels turn a photo into a film. Fixed effects compare each unit with itself; always state "
                         "which fixed effects and which clustering you used."),
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "title": "Chapter 7 · Endogeneity and instrumental variables (IV / 2SLS)",
        "topics": "Session 7 · what endogeneity is, omitted variables, simultaneity, measurement error, ways to address "
                  "endogeneity, relevance and exclusion, two-stage least squares, finding instruments, panel methods",
        "blocks": [
            ("p", "Suppose you find that larger firms pay their CEOs more. Is it because large firms are harder to "
                  "manage, or because skilled managers both grow firms and earn more? If managerial skill is hidden "
                  "in the error term and is related to firm size, the size coefficient mixes two stories. This is "
                  "<b>endogeneity</b>: an explanatory variable is correlated with the error term of the regression. "
                  "The estimates become biased and inconsistent, and more data does not fix it. The first step is "
                  "always to say which variable is endogenous and why."),
            ("h2", "Three sources of endogeneity"),
            ("p", "<b>Omitted variables.</b> A variable that belongs in the model is missing, often because it cannot "
                  "be measured, like ability. If it is correlated with an included X, the coefficient on X picks up its "
                  "effect. The bias equals the omitted variable’s effect on Y times its covariance with X (divided by "
                  "the variance of X). If both have the same sign, the bias is positive; if they differ, it is "
                  "negative."),
            ("p", "<b>Simultaneity.</b> X and Y are decided at the same time and affect each other. Do antitakeover "
                  "provisions lower firm value, or do managers of low-value firms adopt them to protect themselves? "
                  "Both arrows run at once, so OLS cannot separate them."),
            ("p", "<b>Measurement error.</b> Researchers often use proxies, such as book debt instead of market debt, or "
                  "an approximate value of stock options. Error in the dependent variable mostly adds noise and makes "
                  "estimates less precise. Error in an independent variable is more serious: it biases the "
                  "coefficient, usually toward zero."),
            ("h2", "Ways to address endogeneity"),
            ("p", "The slides give two families. The first relies on a clear source of <b>exogenous variation</b>: "
                  "instrumental variables, difference-in-differences and regression discontinuity. The second relies "
                  "more on <b>modeling assumptions</b>: panel methods (fixed and random effects), matching and "
                  "measurement-error methods. Firm, industry and year fixed effects remove stable hidden differences, "
                  "but not hidden factors that change over time."),
            ("p", "An <b>instrument</b> z must meet two conditions. <b>Relevance</b>: z is correlated with the "
                  "endogenous X after the controls (its coefficient in the first-stage regression is not zero; check the "
                  "first-stage F-statistic). <b>Exclusion</b>: z affects Y only through X, so it is uncorrelated with "
                  "the error. Relevance can be tested; exclusion cannot, so it must be argued from theory and "
                  "institutional knowledge. <b>Two-stage least squares</b> works like this: stage one regresses X on z "
                  "and the controls and saves the predicted X̂; stage two regresses Y on X̂ and the controls. Use the "
                  "built-in command, because running the two stages by hand gives wrong standard errors. More "
                  "instruments are not always better; in small samples they can increase bias. Lagged variables are "
                  "popular instruments but are weak if the hidden problem is persistent over time."),
            ("p", "The lecture example is Bennedsen et al. (2007). Does handing the CEO job to a family member hurt "
                  "performance? Families who choose a family heir may differ in many hidden ways. The instrument is "
                  "the <b>gender of the departing CEO’s first-born child</b>: families with a first-born son are more "
                  "likely to appoint a family CEO (relevance), while a child’s gender should not affect firm "
                  "performance directly (exclusion). The IV estimate shows a negative effect of family succession, "
                  "larger than OLS. The assigned paper, Jeong, Kang and Byron (2026), studies how female strategic "
                  "leaders affect firm performance through employees, where such endogeneity concerns are central."),
            ("terms", [
                ("Endogeneity", "Correlation between a regressor and the error term; makes OLS biased."),
                ("Exclusion restriction", "The instrument affects Y only through X; must be argued, cannot be tested."),
                ("2SLS", "Two-stage least squares: predict X from the instrument, then use the prediction for Y."),
            ]),
            ("remember", "Name the endogeneity story first (omitted variable, simultaneity or measurement error). A "
                         "valid instrument needs both relevance and a convincing exclusion argument."),
        ],
    },
    # ------------------------------------------------------------------ 8
    {
        "title": "Chapter 8 · Difference-in-differences (DiD)",
        "topics": "Session 8 · before–after problem, treatment and control groups, the 2×2 table, parallel trends, "
                  "the DiD regression, two-way fixed effects, testing pre-trends, staggered adoption and event-study plots",
        "blocks": [
            ("p", "A group of countries introduces a new policy in 2009. Afterwards their GDP per capita grows. Was it "
                  "the policy, or would they have grown anyway? Looking only at the treated group before and after "
                  "mixes the policy with general time trends. <b>Difference-in-differences</b> adds a comparison group "
                  "that did not receive the policy and uses its change as the estimate of what would have happened "
                  "without treatment. The slides call it perhaps the most popular identification strategy in applied "
                  "work: it imitates random assignment with a treatment group and a comparison group, and it is an "
                  "application of the two-way fixed effects model."),
            ("h2", "The 2 × 2 logic"),
            ("p", "Write the four group averages in a table. The change for the treated group is Y<sub>T,after</sub> − "
                  "Y<sub>T,before</sub>; the change for the control group is Y<sub>C,after</sub> − Y<sub>C,before</sub>. The "
                  "treatment effect is the difference between these two changes. In regression form, "
                  "Y = β0 + β1·Treat + β2·After + β3·(Treat × After) + ε. The control group before is β0, after is "
                  "β0 + β2; the treated group before is β0 + β1, after is β0 + β1 + β2 + β3. Subtract the changes and "
                  "only <b>β3</b> remains: β3 is the DiD estimate. β1 captures permanent differences in level between "
                  "groups, β2 the common time change. The slides show the same idea in three forms: a table of four "
                  "means, a graph of two lines (the control line’s slope is drawn through the treated group’s starting "
                  "point to show what would have happened), and the regression above. The graph is often the most "
                  "convincing for readers."),
            ("h2", "The key assumption: parallel trends"),
            ("p", "DiD does not need the two groups to have the same level of Y. It needs them to have the <b>same "
                  "trend</b> in the absence of treatment. If the policy was adopted in places where Y was already falling "
                  "faster, DiD will overstate or understate the effect. You cannot prove parallel trends for the "
                  "post-period, but you can check the pre-period: plot the group means over time, and test whether "
                  "treated-by-year interactions before the event are close to zero. In the lecture example, Stata’s "
                  "<i>estat ptrends</i> gave p = .0495, a warning that linear pre-trends may not be parallel."),
            ("h2", "Many periods and staggered timing"),
            ("p", "With many units and years, the general model is Y<sub>it</sub> = β3·D<sub>it</sub> + u<sub>i</sub> + "
                  "λ<sub>t</sub> + ε<sub>it</sub>, where D = 1 for treated units after treatment, u<sub>i</sub> are unit "
                  "fixed effects (permanent differences, for example policies adopted where Y is higher) and "
                  "λ<sub>t</sub> are time fixed effects (shocks common to all). In Stata: <i>xtdidregress</i> or "
                  "<i>xtreg y did i.year, fe vce(cluster id)</i>. In the slide example the DiD coefficient was 1,164 with "
                  "p = .059. Read correctly, that is “not significant at the 5% level”, so we cannot claim an effect."),
            ("p", "When units are treated in different years (<b>staggered adoption</b>), build a “time to event” "
                  "variable and estimate leads (years before) and lags (years after), with the year just before the "
                  "event as the reference. The event-study plot shows each coefficient with a 95% confidence band. A "
                  "coefficient is significant when its band does not cross zero. Leads should be near zero; if they "
                  "are not, the groups were already moving apart. Lags show how the effect builds up over time. "
                  "Cluster standard errors at the level where treatment is assigned. Units that are never treated serve "
                  "as controls, and very distant leads and lags are often grouped into end bins. In the slide example the "
                  "leads were negative and significant, a clear warning that pre-trends were not flat."),
            ("p", "The assigned paper, Bai and Ru (2024), uses this logic across countries to study whether carbon "
                  "emissions trading systems improve environmental outcomes."),
            ("terms", [
                ("Parallel trends", "Without treatment, treated and control groups would have changed in the same way."),
                ("β3 (Treat × After)", "The difference-in-differences estimate of the treatment effect."),
                ("Leads and lags", "Coefficients for periods before and after treatment in an event-study DiD."),
                ("Two-way fixed effects", "Unit and time fixed effects together: permanent differences and common shocks removed."),
                ("Clustered standard errors", "Errors that allow correlation within a group (e.g., a country) over time."),
            ]),
            ("remember", "DiD is a double difference resting on parallel trends. Show the pre-trends, report β3 with "
                         "clustered errors, and say plainly whether it is significant."),
        ],
    },
    # ------------------------------------------------------------------ 9
    {
        "title": "Chapter 9 · Regression discontinuity design (RDD)",
        "topics": "Session 9 · the identification challenge, close-call votes, running variable and cutoff, sharp and "
                  "fuzzy RDD, density and balance tests, estimation with rdrobust, robustness, external validity",
        "blocks": [
            ("p", "Do firms gain from a long-term orientation? A naive regression of performance on long-term "
                  "orientation has two alternative stories. Firms that already perform well can afford to think "
                  "long-term (“deep pockets”), and talented CEOs may both think long-term and perform better. In "
                  "strategy research this problem is everywhere, because strategies are chosen by firms. The ideal "
                  "would be to assign long-term orientation at random. Since that is impossible, we look for a "
                  "setting where X changes for reasons unrelated to the outcome. Apart from experiments, the three main "
                  "tools are IV, DiD and RDD, and RDD is seen as the sharpest because it comes closest to a randomized "
                  "experiment (Lee and Lemieux, 2010)."),
            ("p", "Flammer and Bansal use shareholder proposals on long-term executive pay (restricted stock, long "
                  "vesting options, long-term incentive plans) at U.S. firms in 1997–2012: 808 proposals, 65 within 5% "
                  "of the majority threshold and 152 within 10%. At Lucent Technologies in 2005 such a proposal passed "
                  "with 50.1% against 49.9%. A firm where a proposal passes with 50.1% should not differ systematically "
                  "from one where it fails with 49.9%, yet only one of them adopts the policy. This jump at the "
                  "threshold works like random assignment near the cutoff."),
            ("h2", "Core ideas"),
            ("p", "The <b>running variable</b> (vote share) decides treatment at a known <b>cutoff</b> (50%). The key "
                  "assumption is that all other factors change smoothly at the cutoff; only treatment jumps. In a "
                  "<b>sharp RDD</b> crossing the cutoff always gives treatment. In a <b>fuzzy RDD</b> crossing the "
                  "cutoff only raises the probability of treatment (for example, students who qualify for a scholarship "
                  "but do not all take it). Then the cutoff is used as an instrument and the result is a local average "
                  "treatment effect (LATE) for compliers near the cutoff."),
            ("h2", "Testing the “as good as random” assumption"),
            ("p", "Two tests are standard. First, the <b>density test</b> (McCrary, or <i>rddensity</i>) checks that "
                  "the number of observations does not jump at the cutoff; a jump would suggest people manipulated the "
                  "running variable. In Flammer’s data p = 0.997, so continuity cannot be rejected. Second, "
                  "<b>covariate balance</b>: firms just above and just below should look alike on variables measured "
                  "before the vote. Here they do."),
            ("h2", "Estimation and reporting"),
            ("p", "Non-parametric estimation compares average outcomes just above and just below the cutoff; parametric "
                  "estimation fits polynomials on each side. Flammer’s outcome is the abnormal stock return on the vote "
                  "day, with standard errors clustered by firm. In Stata, <i>rdrobust y x, c(0)</i> chooses an optimal "
                  "bandwidth, fits a local linear line on each side and reports conventional, bias-corrected and robust "
                  "results. Report the <b>bias-corrected estimate</b> with the <b>robust p-value and confidence "
                  "interval</b>. In the slide example the estimate is 0.119, robust p = .009, 95% CI [0.029, 0.209]: a "
                  "positive, significant jump. Show the <b>RD plot</b>: binned points and fitted lines with a visible "
                  "jump at the cutoff."),
            ("p", "Robustness checks: results should hold with half and double the bandwidth, there should be no effect "
                  "at fake (placebo) cutoffs, and a local quadratic fit should give a similar answer. The weak point of "
                  "RDD is <b>external validity</b>: the estimate applies to units near the cutoff. Flammer compares firms "
                  "near the threshold with all other firms and finds them broadly similar. The assigned paper, Flammer "
                  "(2015), uses close votes on CSR proposals to show that CSR improves financial performance."),
            ("terms", [
                ("Running variable", "The score that decides treatment at the cutoff (e.g., vote share)."),
                ("Bandwidth", "How far from the cutoff observations are used; results should not depend on it."),
                ("Density test", "Checks for bunching at the cutoff; p > .05 means no sign of manipulation."),
            ]),
            ("remember", "RDD needs a real cutoff, no manipulation, and balance around it. Report the bias-corrected "
                         "estimate, robust CI and RD plot, and keep the conclusion local."),
        ],
    },
    # ------------------------------------------------------------------ 10
    {
        "title": "Chapter 10 · Event studies",
        "topics": "Session 10 · what an event study is, efficient markets, the seven steps, estimation and event "
                  "windows, normal and abnormal returns, the market model, CAR, design choices and threats",
        "blocks": [
            ("p", "A company announces a data breach at 10 a.m. By the evening its share price is down 3%. But the whole "
                  "market also fell 2% that day. How much of the drop is due to the news? An <b>event study</b> answers "
                  "this. An <b>event</b> is the public announcement of a corporate action or news, such as a merger, a "
                  "share issue, earnings, a new product or a stock split. The event study is an econometric procedure "
                  "that isolates the effect of that news on the stock price, and so on firm value. The first study, "
                  "Fama, Fisher, Jensen and Roll (1969), looked at stock splits; Brown and Warner (1980, 1985) and "
                  "MacKinlay (1997) refined the method."),
            ("p", "The method rests on the <b>efficient market hypothesis</b>: prices quickly reflect available "
                  "information because many investors compete to use it. Since news arrives at random, price changes "
                  "are random (a random walk with a small upward trend). The weak form says prices reflect past prices; "
                  "the semi-strong form, all public information; the strong form, even private information. The "
                  "Grossman–Stiglitz paradox notes that if prices reflected everything, nobody would pay to collect "
                  "information, and then prices could not stay efficient."),
            ("h2", "Seven steps and three windows"),
            ("p", "The steps are: define the event and the event window; select firms; measure normal and abnormal "
                  "returns; estimate the normal-return model; test; check diagnostics; interpret. The timeline has an "
                  "<b>estimation window</b> before the event (to learn normal behavior without contamination by the "
                  "news), an <b>event window</b> around day 0, for example (0, +1) or (−1, +1), and sometimes a "
                  "post-event window. Short windows such as ten days before to ten days after study short-run effects; "
                  "longer windows of months or years study long-run effects. Daily data give far more power than "
                  "monthly data; intraday data are noisy."),
            ("h2", "Normal and abnormal returns"),
            ("p", "The <b>abnormal return</b> is the actual return minus the normal (expected) return. Normal returns "
                  "can come from the constant-mean model (the stock’s average return), the market-adjusted model (the "
                  "market return), or most often the <b>market model</b>: R<sub>it</sub> = α<sub>i</sub> + "
                  "β<sub>i</sub>R<sub>mt</sub> + ε<sub>it</sub>, estimated in the estimation window with an index such as "
                  "the S&amp;P 500. Then AR<sub>it</sub> = R<sub>it</sub> − α̂<sub>i</sub> − β̂<sub>i</sub>R<sub>mt</sub>. "
                  "Multifactor models add little. A matched control portfolio is another option. If a stock rises 4% on "
                  "the day it joins an index but all stocks rise 4%, the abnormal return is zero. Abnormal returns are "
                  "averaged across firms for each day and summed over the window to give the <b>cumulative abnormal "
                  "return (CAR)</b>. The null hypothesis is that the mean abnormal return is zero, tested with t-tests."),
            ("h2", "Design questions and threats"),
            ("p", "The study is more powerful when the date of the news is known precisely, when the event was not "
                  "expected (no rumors or leaks), and when it does not trigger further events, such as a merger leading "
                  "to an antitrust case or a competing bid. Voluntary events reveal more of managers’ private "
                  "information. McWilliams and Siegel (1997) list the main problems in management studies: confounding "
                  "events in the window, outliers, small samples, windows that are too long or not justified, and weak "
                  "explanations of why returns are abnormal. Remove firms with other major news in the window and test "
                  "different window lengths. The assigned paper, Martin, Borah and Palmatier (2017), uses event-study "
                  "logic to show how data breaches and privacy practices affect customers and firm value."),
            ("terms", [
                ("Abnormal return (AR)", "Actual return minus the return expected without the event."),
                ("CAR", "Cumulative abnormal return: abnormal returns added up over the event window."),
                ("Estimation window", "Period before the event used to estimate normal returns."),
                ("Market model", "R = α + β·R_market; gives each firm’s expected return on a normal day."),
            ]),
            ("remember", "AR = actual − expected. Choose a clean, short window, use daily data, remove confounding "
                         "news, and report mean CAR with its test."),
        ],
    },
    # ------------------------------------------------------------------ 11
    {
        "title": "Chapter 11 · Qualitative research and grounded theory",
        "topics": "Session 11 · what qualitative research is, qualitative versus quantitative, action research, case "
                  "study, ethnography, historical research, grounded theory (coding, constant comparison, saturation)",
        "blocks": [
            ("p", "Why do former leaders still shape an organization years after they leave? Before you can measure "
                  "such “ghostly encounters,” you need to understand what they are and how people experience them. "
                  "This is the territory of <b>qualitative research</b>, also called interpretive research. It relies "
                  "on thick verbal descriptions of a social setting and, in Kirk and Miller’s words, on “watching "
                  "people in their own territory and interacting with them in their own language, on their own "
                  "terms.” It is most useful for complex areas where little is known."),
            ("p", "The two traditions answer different questions. Qualitative work asks why and how; quantitative work "
                  "asks how many. Qualitative studies often come early and generate ideas; quantitative studies test "
                  "hypotheses later. Qualitative data are rich but slow to analyze; quantitative data are efficient but "
                  "may miss context. Qualitative designs can change as the study unfolds, use inductive reasoning and "
                  "theoretical sampling, and are strong on validity; quantitative designs are fixed in advance, deductive, "
                  "statistically sampled and strong on reliability. Quantitative scholars have often seen qualitative "
                  "work as less rigorous, so qualitative analysis must be explicit, systematic and traceable. The two "
                  "approaches complement each other, and research is often more complete with both. Qualitative work "
                  "can also define questions that later quantitative studies test."),
            ("h2", "Families of qualitative methods"),
            ("p", "<b>Action research</b> improves practice by doing or changing something. A <b>case study</b> looks "
                  "closely at a bounded system by asking (interviews), watching (observation) and searching (documents). "
                  "<b>Ethnography</b> describes the way of life of a group; the researcher is the main instrument, stays "
                  "a year or more to see a full cycle, and balances involvement with detachment. <b>Historical "
                  "research</b> interprets past events from records. <b>Grounded theory</b> builds theory from data. "
                  "Qualitative studies are judged by believability, trustworthiness, coherence and the logic of the "
                  "interpretation."),
            ("h2", "Grounded theory step by step"),
            ("p", "Glaser and Strauss (1967) studied how hospital staff dealt with dying patients and saw a gap: "
                  "quantitative work relied on preset hypotheses, and qualitative work stopped at description. Grounded "
                  "theory offers a systematic path from data to a <b>middle-range theory</b>. There is usually no "
                  "hypothesis in advance; data collection and analysis alternate. After each interview the categories "
                  "become more refined, and the next cases are chosen to develop them (<b>theoretical sampling</b>), "
                  "until new data add nothing new (<b>theoretical saturation</b>, not a fixed number of interviews)."),
            ("p", "Coding moves from raw text to a core idea. <b>Open coding</b> breaks the data line by line into "
                  "initial concepts and groups them into categories. <b>Axial coding</b> links categories around a main "
                  "one: causes, context, conditions, actions and consequences. <b>Selective coding</b> chooses the core "
                  "category and integrates everything into a storyline. Four techniques run throughout: <b>constant "
                  "comparison</b>, theoretical sampling, <b>memo writing</b> (notes on emerging ideas, the bridge from "
                  "codes to theory) and saturation. The three schools differ: Glaser (theory emerges), Strauss and "
                  "Corbin (open, axial, selective coding), and Charmaz (theory is co-constructed with participants)."),
            ("p", "Grounded theory suits “how” and process questions where existing theory is weak. It does not suit "
                  "testing a hypothesis or estimating a population. A solid study shows data grounding (every concept "
                  "traces back to quotes), conceptual density, a process over time, comparison with negative cases, "
                  "and transparent memos. Common misuse: a coding table with no relations "
                  "between categories, forcing data into a framework chosen in advance, or stopping at a quota of "
                  "interviews. The assigned paper, Bednar and Brown (2024), builds theory on organizational ghosts."),
            ("terms", [
                ("Theoretical sampling", "Choosing the next cases to develop emerging categories, not to represent a population."),
                ("Constant comparison", "Comparing each new piece of data with existing codes and categories."),
                ("Theoretical saturation", "The point where new data no longer add new concepts or relations."),
            ]),
            ("remember", "Qualitative rigor is systematic work with meaning. State your tradition, sampling logic, "
                         "coding steps and why you stopped collecting."),
        ],
    },
    # ------------------------------------------------------------------ 12
    {
        "title": "Chapter 12 · Case study research",
        "topics": "Session 12 · Yin’s definition, when to use a case study, three purposes and three traditions, design "
                  "components, single versus multiple cases, quality tests, six evidence sources, analysis strategies, reporting",
        "blocks": [
            ("p", "How does a firm manage to look different from its competitors and still be accepted as legitimate "
                  "when the market keeps changing? You cannot run an experiment on this, and a survey would miss the "
                  "process. You need to follow a few firms closely. Yin defines a <b>case study</b> as “an empirical "
                  "inquiry that investigates a contemporary phenomenon within its real-life context, when the "
                  "boundaries between phenomenon and context are not clearly evident, and in which multiple sources of "
                  "evidence are used.” It fits when the question is how or why, the phenomenon is current, the "
                  "researcher has no control over events, and a holistic account is needed. Compared with experiments "
                  "(control over events), surveys (frequencies across a sample) and archival analysis (existing "
                  "records), the case study gives a full picture of a process in context."),
            ("p", "Case studies can be <b>exploratory</b> (prepare the ground and generate questions), <b>descriptive</b> "
                  "(describe the phenomenon and its context fully) or <b>explanatory</b> (explain causes and processes). "
                  "Three traditions exist: Yin (structured protocol and explicit validity tests), Eisenhardt (inductive "
                  "theory building through within-case and cross-case analysis) and Stake (understanding the case "
                  "itself; intrinsic, instrumental and collective cases)."),
            ("h2", "Designing the study"),
            ("p", "A design has five components: the study questions, propositions, the unit(s) of analysis, the logic "
                  "linking data to propositions, and criteria for interpreting findings. The <b>unit of analysis</b> "
                  "defines the case: a person, team, firm, decision or process. Cases are chosen <b>purposively</b>, to "
                  "fit the question, not at random. The aim is <b>analytic generalization</b> to theory, not statistical "
                  "generalization to a population. A <b>single case</b> is justified when it is a critical test of a "
                  "theory, revelatory (rare access), extreme or unique, or typical. <b>Multiple cases</b> use "
                  "replication logic, literal (similar results) or theoretical (contrasting results for predicted "
                  "reasons); they support stronger inference but need more time and access."),
            ("p", "Four quality tests guide the design. <b>Construct validity</b>: use multiple sources, keep a chain "
                  "of evidence, let key informants review the draft. <b>Internal validity</b> (for explanatory studies): "
                  "pattern matching, explanation building, addressing rival explanations, logic models. <b>External "
                  "validity</b>: use theory in single cases and replication in multiple cases. <b>Reliability</b>: use a "
                  "case study protocol and build a case study database."),
            ("h2", "Collecting and analyzing evidence"),
            ("p", "Six sources converge: interviews (targeted but open to bias and poor recall), direct observation "
                  "(real and contextual but time-consuming), participant observation (insight into motives, risk of "
                  "influencing events), documents (stable and exact, but selective), archival records (precise, often "
                  "quantitative, access may be limited) and physical artifacts. Three principles: use multiple sources "
                  "(<b>triangulation</b>), create a database, and maintain a chain of evidence so a reader can follow "
                  "each conclusion back to the data. Analysis includes a rich write-up of each case, coding, "
                  "<b>pattern matching</b> (comparing observed with predicted patterns), explanation building, "
                  "time-series analysis and chronologies, logic models, and cross-case synthesis."),
            ("p", "Reports can be linear-analytic, comparative, chronological, theory-building, suspense or unsequenced. "
                  "Case studies capture complex processes and are close to real management problems, but they give "
                  "limited statistical generalization and need care against researcher bias. Avoid anecdotes without a "
                  "protocol, choosing cases to fit a desired conclusion, relying on one informant, and over-generalizing. "
                  "The assigned paper, Su, Gao and Tan (2024), uses cases to study optimal distinctiveness."),
            ("terms", [
                ("Triangulation", "Checking a finding with several types of evidence that point the same way."),
                ("Replication logic", "Treating each extra case like a repeated experiment to confirm or contrast findings."),
                ("Chain of evidence", "A traceable path from research question to data to conclusion."),
            ]),
            ("remember", "Case study = how and why, in real context, with many sources. Select cases on purpose, keep a "
                         "protocol and database, and generalize to theory."),
        ],
    },
    # ------------------------------------------------------------------ 13
    {
        "title": "Chapter 13 · Large language model (LLM) based research methods",
        "topics": "Session 13 · what an LLM is, why management research needs it, six uses, classification prompts, "
                  "qualitative support, literature review, comparison with older text methods, validity checks, ethics, reporting",
        "blocks": [
            ("p", "A researcher has 50,000 customer reviews and wants to know which ones complain about privacy. "
                  "Coding them by hand would take months. A keyword list would miss irony (“great, another data leak”) "
                  "and negation. A <b>large language model</b> offers a third way. It is a generative model trained on "
                  "huge amounts of text to predict the next word (token). Researchers give it tasks through prompts, "
                  "and it returns text, labels or structured output. Four features matter: large-scale pretraining "
                  "(language and general knowledge), in-context learning (new tasks from zero or a few examples, "
                  "without retraining), understanding and generation (classify, summarize, rewrite, extract) and "
                  "abilities that appear at scale (long context, reasoning, many languages)."),
            ("p", "Management research needs this because unstructured text keeps growing: reviews, interviews, emails, "
                  "reports, social media and meeting notes. LLMs capture meaning beyond keywords, lower the cost of "
                  "coding and make new questions possible. The slides list six uses: text classification and coding; "
                  "sentiment and tone; topic and concept extraction; qualitative analysis support; literature review "
                  "and summary; and expert judgment or synthetic data."),
            ("h2", "Coding text with a prompt"),
            ("p", "In <b>zero-shot</b> prompting you give category definitions and the text; in <b>few-shot</b> prompting "
                  "you also add labeled examples to align borderline judgments. A good classification prompt has five "
                  "parts: role and task; category definitions with edge cases; examples; the text to code; and a fixed "
                  "output such as “Label + one-sentence rationale grounded in the text.” Categories should be mutually "
                  "exclusive and cover all cases, with an “uncertain” option. Before running: fill every bracket of the "
                  "template, freeze the scheme and format, save the prompt and model version, and pilot on a sample "
                  "that you check by hand."),
            ("p", "For qualitative data the model can act as a novice assistant (tagging passages within your scheme) "
                  "or a framework collaborator (proposing categories that you accept or reject). Keep original quotes "
                  "and their locations and stay in direct contact with the data. For literature work it can summarize "
                  "and extract question, sample, method and findings, but every summary must be checked against the "
                  "original, and invented papers or claims must never be trusted. As a rater or source of synthetic "
                  "respondents it needs agreement checks against humans, and synthetic data never replace a real population."),
            ("h2", "Compared with older text methods"),
            ("p", "Dictionary methods are transparent and cheap but handle negation and irony poorly. Bag-of-words with "
                  "supervised learning is stable but needs many labels. Embeddings with clustering need no preset "
                  "categories but the number of topics must be tuned. Direct LLM coding needs no training data and "
                  "schemes are easy to revise, but outputs vary and cost grows with scale. <b>Distillation</b> uses LLM "
                  "labels to train a small model, balancing cost and stability."),
            ("h2", "Rigor, risks and reporting"),
            ("p", "A rigorous workflow: define the question and scheme, design the prompt, pilot and validate by hand, "
                  "scale up while recording prompts and versions, check agreement, then interpret with robustness "
                  "checks. Four checks: <b>construct validity</b> (scheme matches the construct), <b>prompt "
                  "sensitivity</b> (wording, examples and temperature change outputs), <b>rating agreement</b> across "
                  "people, models and repeated runs, and a <b>hallucination check</b> (trace every conclusion to the "
                  "source). Risks: models update (lock the version), privacy of interview data, bias from training data, "
                  "authorship (AI is not an author; the researcher is responsible) and the causal boundary (LLMs "
                  "describe and interpret; they do not replace causal designs). Report the model and version, access "
                  "date, full prompts, sample and human review share, agreement metrics and limits. The assigned paper, "
                  "Yang et al. (2025), studies how U.S. firms adjust supply chains amid U.S.–China rivalry."),
            ("terms", [
                ("Few-shot prompt", "A prompt that includes a few labeled examples to guide the model’s judgments."),
                ("Hallucination", "Model output that sounds plausible but is not supported by the source."),
                ("Prompt sensitivity", "Changes in results caused by small changes in wording, examples or settings."),
            ]),
            ("remember", "An LLM is a research assistant, not a judge. Fix the scheme, save the version, validate "
                         "by hand, and report everything."),
        ],
    },
]

CHEAT = [
    ("R · READING RESULTS TABLES", [
        "Order: DV + sample → sign → size → SE, p, stars → R², N, FE, clustering → supported or not.",
        "Coefficient b: change in Y for +1 unit X, others constant. Dummy = gap vs reference group. log–log ≈ % effect.",
        "SE in ( ). t = b/SE; |t| > 1.96 ≈ p &lt; .05. 95% CI ≈ b ± 1.96·SE; CI excludes 0 → significant.",
        "p = chance of an estimate this extreme if true effect = 0. Not P(H true), not effect size.",
        "Stars: † .10 · * .05 · ** .01 · *** .001 (read the note). More stars ≠ bigger effect.",
        "R² explained share; within R² (panels); ΔR² = what a new block adds. Model 1 = controls only.",
        "H “positive” needs significant + ; wrong sign or no stars → not supported.",
        "Interaction X×Z: same sign as main effect → strengthens; opposite → weakens. Main effect = effect at Z = 0.",
        "Simple slopes: b_X ± b_XZ at ±1 SD of Z. SYNTHETIC S1: 0.31 ± 0.22 → 0.53 (high) / 0.09 (low).",
        "S1: Training 0.38*** → H1 supported; Training×Autonomy 0.22** → H2 supported; controls n.s.",
        "Mistakes: stars as size · n.s. as proof of zero · huge N tiny effect · association as cause.",
        "Write: “b = 0.38, SE = 0.10, p &lt; .001, supporting H1 … N = 640, firm and year FE.”",
    ]),
    ("1 · EMPIRICAL RESEARCH INTRO", [
        "Quant: standardized, public, replicable; forces careful measurement.",
        "Inquiry: qualitative · quantitative · mixed. Method follows the question.",
        "Construct (abstract) → variable (measured). Proposition links constructs; hypothesis links variables.",
        "Operational definition = exact measurement procedure (age: guess, ID, ask years, ask category).",
        "Types: categorical (binary, nominal) · ordinal (Likert) · metric (interval, ratio = true zero).",
        "Roles: IV cause · DV effect · mediator process · moderator context · control alternative causes.",
        "Paths: direct X→Y · reciprocal · indirect X→Z→Y. Theory testing (deductive) vs theory building (inductive).",
        "Common problems: vague RQ, too many constructs, hypotheses without theory, cross-section for cause, CMV, over-interpretation.",
        "Journals: AMJ (10–12% acceptance), AMR, ASQ, SMJ, OS, JAP, JIBS. Search: Scholar, SSRN, NBER.",
    ]),
    ("2 · THEORY & RESEARCH DESIGN", [
        "Purposes: explore · describe (what/where/when/how) · explain (why).",
        "Popper: theories can be falsified, never proven forever. Theory = what is, not what should be.",
        "Whetten: What · How · Why · Who/Where/When. Contribute by changing what/how, why, or boundaries.",
        "Judge: What’s new? So what? Why so? Well done? Done well? Why now? Who cares?",
        "Not theory (Sutton & Staw): data, variable lists, diagrams, hypotheses, literature reviews.",
        "Weick: theorizing is a process. DiMaggio: theory has many roles.",
        "Davis: interesting = deny ONE taken-for-granted assumption. Tihanyi: also be important for society.",
        "Upper echelons: executive traits → interpretation → strategic choice → performance.",
        "RQ check: interesting, feasible, right scope, measurable. Proposal: problem, review, subjects, measures, data, analysis, schedule, budget, ethics.",
    ]),
    ("3 · SURVEYS / MEASUREMENT / MED–MOD", [
        "Survey = fixed questions to a sample to estimate a population; weak for causation.",
        "Population → frame → sample. Probability (random, stratified, cluster) for inference; convenience for pilots.",
        "Margin of error: n 100 ±10% · 400 ±5% · 1,000 ±3%. Big n ≠ fix bad frame or wording.",
        "Wording traps: leading, double-barreled, loaded, non-exhaustive. Sensitive late, demographics last.",
        "Nonresponse matters if non-responders differ: reminders, early vs late, weights.",
        "Observed = true + error (random, systematic). Alpha ≥ .80 ok · .70–.80 marginal · &lt; .70 weak.",
        "Validity: content, face, convergent, discriminant, criterion. Unreliable → cannot be valid.",
        "Mediation (Baron–Kenny): Me = aX; Y = cX; Y = c′X + bMe; a, b sig and c′ &lt; c.",
        "Sobel tests a×b (needs large n). Bootstrap CI for a×b excluding 0 → mediation.",
        "Moderation: dummy-code, center, X×Z, enter after main effects, ΔR², plot simple slopes.",
        "Types: enhancing · buffering · antagonistic. Never split continuous variables into groups.",
    ]),
    ("4 · SEM / EFA / CFA", [
        "SEM = factor analysis + regression. Boxes = measured, ovals = latent, arrows = paths, double arrows = covariances.",
        "Fit Σ(θ) to sample S (usually ML). Unique elements = p(p+1)/2.",
        "Steps: specify → identify (df = elements − parameters) → estimate → evaluate.",
        "Over-identified (df > 0) ideal · just (df = 0) no fit test · under: cannot estimate. 1 factor: ≥ 3 items, fix scale.",
        "χ² = F(N−1), want n.s. (large-N sensitive). GFI > .90 · SRMR &lt; .05 · CFI > .90/.93/.95 · RMSEA &lt; .08/.05.",
        "Model rejected → do not interpret parameters. Parameter test: critical ratio = estimate/SE (z).",
        "EFA explores structure; CFA tests a structure fixed in advance; then structural model.",
        "Nested: Δχ² test (Δdf = 1, Δχ² ≥ 3.84 → fuller model better). Non-nested: smaller AIC/BIC/ECVI.",
        "Limits: needs theory, not causal, N ≈ 200 or ≥ 10 per parameter.",
    ]),
    ("5 · EXPERIMENTS", [
        "Classical: IV/DV · pretest/posttest · experimental/control. 5 steps incl. random assignment.",
        "Randomize (coin, table, software) or match pairs. Double-blind vs Hawthorne & expectancy.",
        "True (random) · Quasi (no random; TQM branch) · Natural (just happens) · Naturalistic (arranged in field).",
        "Pre-experimental: one-shot case · one-group pre–post · static-group comparison.",
        "Internal threats: history, maturation, testing, placebo, expectancy, instrumentation, regression to mean, selection, attrition, diffusion, compensation, rivalry, demoralization.",
        "External: subject selection (students), pretest sensitization, operationalization.",
        "Strength: isolation, replication. Weakness: artificiality.",
    ]),
    ("6 · PANEL DATA", [
        "Cross-section = photo; panel = same units over time. Also time series, pooled cross sections.",
        "Long form · encode · xtset id year · xtline · xtsum (between vs within).",
        "Entity FE absorb stable hidden traits; time FE absorb common shocks. β = within-unit change.",
        "FE cannot estimate time-invariant variables. RE assumes no corr(u_i, X); more efficient.",
        "Hausman p &lt; .05 → FE. testparm i.year p &lt; .05 → add year FE. BP-LM p &lt; .05 → RE over OLS.",
        "Diagnostics: heteroskedasticity → robust SE; serial correlation; cross-sectional dependence → Driscoll–Kraay.",
        "Cluster SE by unit. Chatterjee & Hambrick: unobtrusive narcissism → bold, volatile performance.",
    ]),
    ("7 · ENDOGENEITY / IV", [
        "Endogeneity: corr(X, error) → biased, inconsistent OLS; more data does not help.",
        "Sources: omitted variables (bias = γ·cov(X,ω)/var(X)) · simultaneity · measurement error.",
        "Error in Y → noise; error in X → bias (usually toward 0).",
        "Fixes: exogenous variation (IV, DiD, RDD) or modeling (FE/RE, matching).",
        "IV: relevance (first-stage F) + exclusion (argued, not testable).",
        "2SLS: X̂ from z + controls; Y on X̂ + controls; use built-in command for SEs.",
        "Bennedsen: first-born son → family CEO; IV shows larger negative effect than OLS.",
    ]),
    ("8 · DIFFERENCE-IN-DIFFERENCES", [
        "DiD = (T_after − T_before) − (C_after − C_before).",
        "Y = β0 + β1 Treat + β2 After + β3 Treat×After; β3 = DiD effect.",
        "Parallel trends (not equal levels). Check pre-period plots and pre-trend tests.",
        "TWFE: Y = β3 D + u_i + λ_t + ε. Stata: xtdidregress; xtreg y did i.year, fe vce(cluster id).",
        "Staggered: time-to-event leads/lags, ref = −1; leads ≈ 0; band not crossing 0 = significant.",
        "Slide example: DiD = 1,164, p = .059 → not significant at 5%.",
    ]),
    ("9 · REGRESSION DISCONTINUITY", [
        "Cutoff on running variable; only treatment jumps → local randomization. Sharpest quasi-experiment.",
        "Flammer: 808 proposals; close votes 50.1 vs 49.9; outcome = abnormal return.",
        "Sharp (always treated past cutoff) vs fuzzy (probability jumps; LATE via IV).",
        "Tests: density/McCrary (p = .997 → no manipulation) · covariate balance.",
        "rdrobust: report bias-corrected estimate + robust p and CI + bandwidth; rdplot.",
        "Robustness: 0.5h–2h bandwidth, placebo cutoffs, quadratic. Limit: local external validity.",
    ]),
    ("10 · EVENT STUDIES", [
        "Isolate stock-price effect of public news. FFJR (1969) stock splits; MacKinlay (1997).",
        "EMH: weak (past prices) · semi-strong (public info) · strong (all info). Grossman–Stiglitz paradox.",
        "Windows: estimation (before) · event (e.g., −1, +1) · post. Daily data most powerful.",
        "Market model R_it = α_i + β_i R_mt; AR = R − α̂ − β̂R_m; CAR = sum of AR; H0: mean AR = 0.",
        "Power ↑: precise date, no leak, few triggered events. Threats: confounds, outliers, window choice.",
    ]),
    ("11 · QUALITATIVE / GROUNDED THEORY", [
        "Interpretive, thick description; why/how; inductive; theoretical sampling; strong on validity.",
        "Families: action research · case study · ethnography (researcher = instrument, ~1 year) · historical · GT.",
        "GT (Glaser & Strauss 1967): theory from data; collect ↔ analyze; middle-range theory.",
        "Coding: open → axial → selective (core category). Memos, constant comparison, saturation.",
        "Schools: Glaser · Strauss & Corbin · Charmaz. Misuse: code table only, forced framework, interview quota.",
    ]),
    ("12 · CASE STUDY", [
        "Yin: contemporary phenomenon in real context, blurred boundaries, multiple evidence sources.",
        "Use for how/why, no control, holistic view. Exploratory · descriptive · explanatory.",
        "Design: questions, propositions, unit of analysis, linking logic, interpretation criteria.",
        "Single: critical, revelatory, extreme, typical. Multiple: literal & theoretical replication.",
        "Quality: construct (sources, chain, review) · internal (pattern matching, rivals) · external (theory, replication) · reliability (protocol, database).",
        "Sources: interviews, observation, participant observation, documents, archives, artifacts.",
    ]),
    ("13 · LLM METHODS", [
        "LLM: pretrained next-token model; prompts → labels/text; zero-/few-shot.",
        "Uses: coding, sentiment, topics, qualitative support, literature review, raters/synthetic data.",
        "Prompt: role · categories + edge cases · examples · text · fixed output · “uncertain”.",
        "Checks: construct validity, prompt sensitivity, agreement, hallucination. Lock model version.",
        "Report: model, version, date, prompts, sample, human review share, agreement, limits. AI is not an author.",
    ]),
    ("CAUSAL TOOLKIT · EXAM MOVES", [
        "Rough ladder: experiment → clean RDD → good IV → DiD → FE panel → OLS association.",
        "Essay: define → why used → key assumption → threats/tests → read the estimate → example paper.",
        "Grades: attendance 10 · group 20 · individual 30 · final exam 40.",
    ]),
]
