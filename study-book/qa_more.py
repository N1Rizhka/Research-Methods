"""Additional practice questions with model answers, appended to each chapter section of qa_content.QA."""

_NEW_A = {
    # ------------------------------------------------------------------ Chapter R
    0: [
        ("A regression of firm sales gives the coefficients below. Interpret the size of each one in plain words, "
         "paying attention to dummy variables and logarithms.",
         [("caption", "Practice table · Dependent variable: ln(sales) · OLS · numbers are illustrative"),
          ("table", ([["Variable", "Coefficient (SE)"],
                      ["State-owned (1 = state-owned, 0 = private)", "−0.12** (0.04)"],
                      ["ln(advertising spending)", "0.30*** (0.06)"],
                      ["Board size (number of directors)", "0.02* (0.01)"],
                      ["Industry dummies (reference: manufacturing)", "Yes"],
                      ["Observations", "1,850"]],
                     [110, 50], 1)),
          ("note", "* p &lt; .05; ** p &lt; .01; *** p &lt; .001."),
          ("p",
           "A coefficient is the change in the dependent variable (DV) for a one-unit rise in a predictor, holding "
           "the other variables constant. But “one unit” depends on how each variable is measured, so the first "
           "job is to check the measurement. Here the DV is the natural log of sales, which changes the reading "
           "from units to percentages."),
          ("p",
           "<b>Dummy variable.</b> State-owned is 0/1, so its coefficient compares the group coded 1 with the "
           "<b>reference group</b> coded 0. Because the DV is logged, −0.12 means that state-owned firms have "
           "about 12% lower sales than private firms with the same advertising, board size and industry. "
           "<b>Both sides logged.</b> When X and Y are both in logs, b is an <b>elasticity</b>: a 1% rise in "
           "advertising goes with about 0.30% more sales, so a 10% larger advertising budget goes with about 3% "
           "more sales. <b>Only Y logged.</b> Board size is in plain units, so one extra director goes with "
           "about (100 × 0.02)% = 2% higher sales. The industry dummies work like the state-owned dummy: each "
           "industry coefficient (not shown) is a difference from manufacturing, the left-out category."),
          ("p",
           "If the authors had reported <b>standardized coefficients</b> (β), each would read “a one-SD rise in X "
           "goes with a β-SD change in Y,” which helps to compare predictors measured in different units. Always "
           "check the table note to see which kind is printed."),
          ("p",
           "Two cautions. First, the percentage readings are approximations that work well for small "
           "coefficients; for large ones the exact change is bigger or smaller. Second, the stars only say the "
           "estimates are unlikely to be zero; they do not make the relations causal. Larger firms may simply "
           "advertise more, so the 0.30 is an association unless the design rules out reverse causality.")],
         False),
        ("In a sample of 120 firms, the coefficient of CSR spending on employee turnover is b = −0.18 with SE = "
         "0.11. Compute the t-value and the 95% confidence interval, decide whether the hypothesis “CSR reduces "
         "turnover” is supported, and explain what the p-value does and does not tell us.",
         [("p",
           "The <b>standard error</b> (SE) shows how much the coefficient would change from sample to sample. "
           "Dividing the coefficient by its SE gives the <b>t-value</b>: t = −0.18 / 0.11 ≈ −1.64. For large "
           "samples, |t| must be above about 1.96 for p &lt; .05, so this estimate is not significant at the 5% "
           "level; it is only marginal (p is roughly .10, the “†” level). The <b>95% confidence interval</b> is "
           "about b ± 1.96 × SE = −0.18 ± 0.22, that is, from about −0.40 to +0.04. The interval includes zero, "
           "which gives the same conclusion: the data are consistent with a sizeable reduction in turnover, but "
           "also with no effect at all."),
          ("p",
           "The sign is negative, as predicted, but the evidence is weak. In the Results section you would write: "
           "“The coefficient of CSR spending is negative but not significant (b = −0.18, SE = 0.11, p &gt; .05). "
           "The hypothesis is not supported.” If the journal counts p &lt; .10, you may call it “marginally "
           "supported,” but most journals do not treat this as support."),
          ("p",
           "The <b>p-value</b> is the probability of getting an estimate at least this far from zero <i>if the "
           "true effect were zero</i>. Three things it does not mean. It is not the probability that the "
           "hypothesis is true. It does not measure the size or importance of the effect; the CI does that much "
           "better. And a p-value above .05 does not prove that CSR has no effect: with only 120 firms the "
           "estimate is imprecise, and a real effect can easily be missed. With the same b and a sample four "
           "times larger, the SE would be roughly half as large, and the same −0.18 would likely be significant."),
          ("p",
           "The honest conclusion is therefore “no reliable evidence yet,” not “CSR does not matter.” A larger "
           "sample or a more precise measure of turnover would be needed to settle the question.")],
         False),
        ("Explain R², adjusted R², ΔR² and the F-test. A researcher adds five organizational-culture variables to a "
         "model; R² rises from 0.12 to 0.13, ΔR² = 0.01 (not significant), and adjusted R² falls from 0.11 to "
         "0.10. What should he conclude?",
         [("p",
           "<b>R²</b> is the share of the variation in the DV that the model explains, from 0 to 1. An R² of 0.12 "
           "means the predictors explain 12% of the differences in the outcome. In fixed-effects panel models, "
           "papers often report <b>within R²</b>, which counts only the variation inside each unit over time. A "
           "low R² is normal in management research. It does not make a significant coefficient wrong; it only "
           "shows that many other factors also affect the DV."),
          ("p",
           "R² never falls when a variable is added, even a useless one, so it always rewards bigger models. "
           "<b>Adjusted R²</b> corrects for the number of predictors and can fall when a new variable adds "
           "nothing. It is therefore the better number for comparing models of different size. <b>ΔR²</b> is the "
           "change in R² when a new block of variables is entered in a hierarchical regression, and its "
           "significance test shows whether the block adds real explanatory power. The <b>F-test</b> asks whether "
           "all predictors together explain any variation at all; a significant F means the model is better "
           "than a model with no predictors."),
          ("p",
           "In the example, the rise from 0.12 to 0.13 is what we would expect from adding any five variables. "
           "ΔR² = 0.01 is not significant, and adjusted R² falls from 0.11 to 0.10, so after the penalty for five "
           "extra predictors the model is slightly worse. The researcher should conclude that the culture "
           "variables, as a block, add no explanatory power beyond the first model. He should not claim that "
           "culture “improves the model” because R² went up. If a hypothesis concerns one of these variables, he "
           "still reports its coefficient, but the overall verdict is that the block is not supported."),
          ("p",
           "One limitation: fit statistics describe prediction, not causation. A model with a high R² can still "
           "have a biased coefficient, and a model with a low R² can give a clean causal estimate if the design "
           "is strong.")],
         False),
    ],

    # ------------------------------------------------------------------ Chapter 1
    1: [
        ("Compare quantitative, qualitative and mixed-methods strategies of inquiry. Why do many management "
         "researchers prefer quantitative methods, and when is a qualitative approach the better choice?",
         [("p",
           "A <b>strategy of inquiry</b> is the overall way a study collects and analyzes evidence. "
           "<b>Quantitative</b> strategies, such as surveys and experiments, use instruments with fixed questions "
           "and statistical analysis to test relations between variables. <b>Qualitative</b> strategies, such as "
           "ethnographies (long observation of a group in its natural setting), case studies and narrative "
           "research, use emergent methods, open-ended questions and interviews. <b>Mixed-methods</b> approaches "
           "combine the two."),
          ("table", ([["", "Quantitative", "Qualitative"],
                      ["Typical methods", "Surveys, experiments", "Ethnography, case study, interviews"],
                      ["Questions", "Fixed in advance", "Open-ended, can change during the study"],
                      ["Analysis", "Statistics on numbers", "Interpretation of words and observations"],
                      ["Best for", "Testing hypotheses about known variables", "New or poorly understood issues"],
                      ["Usual logic", "Theory-testing (deductive)", "Theory-building (inductive)"]],
                     [35, 70, 70], None)),
          ("p",
           "There are three reasons for doing quantitative research. Its methods are <b>standardized</b>, so "
           "researchers share the same procedures. They are <b>public</b>: in principle anyone can repeat the "
           "study and should get the same findings. And they <b>force careful measurement</b>, because the "
           "researcher must decide exactly how each variable is measured. These features make results easier to "
           "check and compare across studies."),
          ("p",
           "A qualitative approach is better when the issue is new and we do not yet know which variables "
           "matter, so a fixed questionnaire would ask the wrong questions. For example, when hybrid work first "
           "spread, interviews with team leaders could reveal how trust is built without face-to-face contact. A "
           "mixed-methods study could then use these insights to write a survey and test, across many teams, "
           "whether the factors found in the interviews really relate to team trust."),
          ("p",
           "Each strategy has limits. Quantitative work can measure precisely but miss meaning and context; "
           "qualitative work gives depth but usually from small samples that do not represent a population. The "
           "research question, not the researcher’s habit, should decide the strategy.")],
         False),
        ("A study asks whether weekly overtime hours increase employees’ turnover intention through fatigue, "
         "whether this effect is stronger for employees with young children, and controls for age and pay. "
         "Identify the role and the measurement type of each variable, and explain why both matter.",
         [("p",
           "Variables have two separate features. Their <b>role</b> says what they do in the theory; their "
           "<b>type</b> says what kind of values they take, which decides the statistics we may use. The table "
           "classifies the variables in this study (the measures are one reasonable choice)."),
          ("table", ([["Variable", "Role", "Possible measure", "Type"],
                      ["Overtime hours per week", "Independent (X)", "Hours from time records", "Metric (ratio)"],
                      ["Turnover intention", "Dependent (Y)", "1–5 Likert items", "Ordinal (often treated as metric)"],
                      ["Fatigue", "Mediator", "1–5 Likert items", "Ordinal (often treated as metric)"],
                      ["Has young children", "Moderator", "1 = yes, 0 = no", "Categorical (binary)"],
                      ["Age, pay", "Controls", "Years; yuan per month", "Metric (ratio)"]],
                     [38, 32, 50, 55], None)),
          ("p",
           "The <b>independent variable</b> is the proposed cause and the <b>dependent variable</b> the outcome. "
           "Fatigue is a <b>mediator</b> because it is the process through which overtime is expected to raise "
           "turnover intention (overtime → fatigue → turnover intention). Having young children is a "
           "<b>moderator</b>: overtime cannot change it, but it can change how strongly overtime matters. Age and "
           "pay are <b>controls</b>, alternative causes of turnover intention; older or better-paid employees may "
           "both work more overtime and want to stay. Fatigue and turnover intention are <b>endogenous</b> "
           "(explained inside the model); overtime and the controls are treated as <b>exogenous</b>."),
          ("p",
           "Types matter for analysis. A binary moderator is entered as a 0/1 dummy, so its interaction with "
           "overtime compares two groups. Ratio variables have a true zero, so “ten more hours” has a clear "
           "meaning. Likert answers are strictly ordinal, but multi-item scales are usually averaged and treated "
           "as metric."),
          ("p",
           "Getting roles right prevents serious errors. Controlling for fatigue as if it were a control "
           "variable would remove the very channel the study wants to show, and treating children as a mediator "
           "would make no sense because overtime cannot cause it. The theory, not the data, decides each role.")],
         False),
        ("Distinguish propositions from hypotheses, and explain direct, indirect and reciprocal causal paths. "
         "Give an example of each.",
         [("p",
           "<b>Propositions</b> link <i>constructs</i>, abstract ideas that cannot be measured directly, with a "
           "stated relationship. <b>Hypotheses</b> link <i>variables</i>, the measured forms of those constructs. "
           "Kerlinger (1986) defines a hypothesis as a statement containing two or more variables that are "
           "measurable or potentially measurable and that specifies how they are related. A good hypothesis "
           "therefore names its variables and states the direction of the relation. Example: the proposition "
           "“organizational trust increases knowledge sharing” becomes the hypothesis “employees who score higher "
           "on a five-item trust scale post more answers on the company’s internal forum per month.” Theory "
           "papers, such as those in AMR, end with propositions; empirical papers test hypotheses."),
          ("p",
           "Causal relations can take three forms. In a <b>direct causal path</b>, X affects Y (X → Y): more "
           "training hours raise sales performance. In an <b>indirect path</b>, X affects Y through a third "
           "variable Z (X → Z → Y), which is then a mediator: training raises product knowledge, and product "
           "knowledge raises sales. In <b>reciprocal causation</b>, X and Y affect each other: trust leads people "
           "to share knowledge, and receiving shared knowledge raises trust in turn."),
          ("p",
           "The distinction matters for design. A direct path can be tested with one regression. An indirect "
           "path needs the mediator to be measured and tested, ideally with time order X, then Z, then Y. A "
           "reciprocal relation is the hardest: with cross-sectional data, collected at one time, the researcher "
           "cannot tell which direction produced the correlation, so writing “trust causes sharing” would be an "
           "over-interpretation. Measuring both variables at several points in time, or manipulating one of them "
           "in an experiment, helps to separate the two directions."),
          ("p",
           "A common weakness is a hypothesis that is too vague, such as “trust is related to sharing.” It gives "
           "no direction and no measures, so it is hard to test and hard to reject.")],
         False),
    ],

    # ------------------------------------------------------------------ Chapter 2
    2: [
        ("Explain Whetten’s (1989) four building blocks of a theory and the ways a paper can make a theoretical "
         "contribution. Apply them to a theory of your choice.",
         [("p",
           "Whetten argues that a complete theory answers four questions. <b>What</b>: which factors should be "
           "part of the explanation? The list must be comprehensive enough to explain the phenomenon but "
           "parsimonious enough to stay simple. <b>How</b>: how are the factors related, which causes which and "
           "in which direction? <b>Why</b>: which psychological, economic or social dynamics justify the factors "
           "and the relations? This is the heart of the theory. <b>Who, where, when</b>: the <b>boundary "
           "conditions</b> that limit where the propositions hold."),
          ("p",
           "Take a theory that abusive supervision reduces employee voice (speaking up with ideas or concerns). "
           "<i>What</i>: abusive supervision, employees’ fear, and voice. <i>How</i>: abusive supervision raises "
           "fear, and fear lowers voice. <i>Why</i>: employees who have been treated badly expect speaking up to "
           "bring more punishment, so they protect themselves by staying silent. <i>Who, where, when</i>: the "
           "effect may be stronger in high power-distance cultures, or when employees have few job "
           "alternatives. Without the “why,” the model would only be a diagram; without boundaries, it would "
           "claim to hold everywhere."),
          ("p",
           "From the blocks Whetten derives three legitimate contributions. A paper can <b>alter the core "
           "logic</b> of a model, changing the what or the how (for example, adding a second mechanism such as "
           "loss of commitment). It can <b>challenge the assumptions</b> behind the model, changing the why. Or "
           "it can <b>add moderators</b> that specify who, when and where the relations hold. Simply adding one "
           "more variable to a list, or testing the same model in a new country without a reason why the country "
           "should matter, is usually a weak contribution."),
          ("p",
           "Whetten also gives reviewers seven questions for conceptual papers: what’s new, so what, why so, well "
           "done, done well, why now, and who cares. The blocks are a strong checklist, but they describe what a "
           "finished theory looks like; they do not tell the researcher how to find a good idea in the first "
           "place.")],
         False),
        ("Explain the three purposes of scientific research and Popper’s principle of falsification. Why is "
         "“leadership matters in some way” a poor hypothesis?",
         [("p",
           "Scientific research is a systematic, controlled, empirical and critical investigation of phenomena "
           "with commonly accepted methods. It serves three purposes. <b>Exploration</b> satisfies curiosity, "
           "checks whether a larger study is feasible, and develops methods for later studies. "
           "<b>Description</b> reports situations and events through careful observation; it answers what, "
           "where, when and how. <b>Explanation</b> answers why. Take remote work: interviews with a few remote "
           "teams to learn how they coordinate are exploration; a survey reporting what share of firms allow "
           "remote work is description; a study of why remote work raises performance in some teams but not in "
           "others is explanation. The purpose decides the design, so it should be stated first."),
          ("p",
           "Karl Popper argued that theories can never be verified absolutely and forever, but they can be "
           "<b>falsified</b>: shown to be wrong with a certain degree of certainty or probability. However many "
           "times a prediction succeeds, the next test may fail, so testing improves theories but never proves "
           "them right. Criticism and openness are therefore central to science, and a theory that cannot be "
           "tested, re-tested and changed when it fails should be dismissed."),
          ("p",
           "“Leadership matters in some way” is a poor hypothesis because no possible result could show it to "
           "be false. Any pattern, positive, negative or mixed, can be read as leadership “mattering.” A "
           "falsifiable version names measurable variables and a direction: “Teams whose leaders score higher on "
           "empowering leadership submit more improvement ideas per quarter.” Now a zero or negative result "
           "would count against it."),
          ("p",
           "Falsification has a practical meaning for writing. When the data agree with a hypothesis, we write "
           "“supported,” never “proved,” because a later study may still reject it. One limitation of the strict "
           "view is that a single failed test rarely kills a theory in practice; the measure or the sample may be "
           "blamed instead, so evidence accumulates over many studies.")],
         False),
        ("Compare the views of Sutton and Staw (1995), Weick (1995) and DiMaggio (1995) on theory. What can a "
         "doctoral student learn from this debate?",
         [("p",
           "<b>Sutton and Staw</b> define theory by what it is <i>not</i>. Data, lists of variables, diagrams, "
           "hypotheses and literature reviews can support a theory, but none of them is a theory. The essence "
           "of theory is explanation: it defines the key variables, specifies their relations, explains the "
           "mechanisms and states the boundary conditions. For example, “firms with high employee satisfaction "
           "have higher profits” is a finding; the theory is the argument about why satisfaction should raise "
           "profits."),
          ("p",
           "<b>Weick</b> replies that theory should be seen as a process as well as a product. He separates "
           "<b>theory</b>, a finished, static framework, from <b>theorizing</b>, the ongoing activity of making "
           "sense of a phenomenon by thinking, combining ideas and explaining relations. Research should value "
           "the doing of theorizing; even an incomplete theory can offer useful insights, while a theory "
           "produced without careful theorizing is hollow. <b>DiMaggio</b> makes four comments: Sutton and Staw "
           "have merit but are too restrictive; theory serves several roles, not only explanation; Weick’s "
           "process view is important but should pay more attention to how knowledge accumulates; and research "
           "should be judged in its context."),
          ("table", ([["", "Main claim", "Focus"],
                      ["Sutton and Staw", "Five things are not theory; theory explains why", "The finished product"],
                      ["Weick", "Theorizing is a valuable process", "The process of building theory"],
                      ["DiMaggio", "Theory has several roles; judge it in context", "Balance and accumulation"]],
                     [35, 85, 55], None)),
          ("p",
           "For a doctoral student, the lesson is to combine the three. Use Sutton and Staw as a strict checklist "
           "before submission: does every arrow in the model have a written argument about why it should hold? "
           "Use Weick to accept that early drafts, rough models and half-formed ideas are normal steps, not "
           "failures. Use DiMaggio to remember that a paper can contribute in different ways and that reviewers "
           "will judge it against the state of its field. The debate also shows a limitation of any single "
           "definition: a rule that is too strict can discourage new ideas, while one that is too loose lets "
           "descriptions pass as theory.")],
         False),
    ],

    # ------------------------------------------------------------------ Chapter 3
    3: [
        ("A researcher tests whether supervisor support (Z) moderates the effect of workload (X) on burnout (Y), "
         "using 300 nurses. Explain the steps of the moderation test and interpret the output below.",
         [("caption", "Practice table · Dependent variable: burnout · OLS · numbers are illustrative"),
          ("table", ([["Variable", "Model 1: main effects", "Model 2: + interaction"],
                      ["Workload (centered)", "0.45***", "0.45***"],
                      ["Supervisor support (centered)", "−0.20**", "−0.18**"],
                      ["Workload × Support", "", "−0.15**"],
                      ["R² / ΔR²", "0.22", "0.25 / ΔR² = 0.03**"]],
                     [65, 55, 55], 1)),
          ("note", "** p &lt; .01; *** p &lt; .001. Both continuous variables are mean-centered; support has SD = 1."),
          ("p",
           "A <b>moderator</b> changes the strength or direction of the X → Y relation; statistically this is an "
           "interaction. The test has five steps. First, code categorical variables as dummies (not needed here). "
           "Second, <b>center</b> the continuous X and Z by subtracting their means. This reduces the correlation "
           "between the product term and its parts (multicollinearity), and it makes zero mean “average,” so the "
           "main effects become meaningful. Third, create the product term workload × support. Fourth, enter the "
           "variables hierarchically: X and Z in Model 1, the product term in Model 2. Fifth, test whether the "
           "product term is significant and whether R² rises significantly (ΔR²), and then plot the simple "
           "slopes."),
          ("p",
           "In Model 2 the interaction is negative and significant (b = −0.15, p &lt; .01), and R² rises from "
           "0.22 to 0.25 (ΔR² = 0.03, p &lt; .01). Support therefore moderates the effect of workload. Because "
           "the variables are centered, 0.45 is the effect of workload for a nurse with <i>average</i> support, "
           "not for everyone. The <b>simple slopes</b> are 0.45 + (−0.15 × −1) = 0.60 at low support (−1 SD) and "
           "0.45 − 0.15 = 0.30 at high support (+1 SD). Workload raises burnout at both levels, but only half as "
           "much when support is high. This is a <b>buffering</b> interaction: more of the moderator weakens the "
           "effect of the predictor. Drawn as a graph, the two lines rise with different steepness and are not "
           "parallel."),
          ("p",
           "Limitations: the moderator must be chosen from theory before seeing the data; a significant product "
           "term needs its simple slopes tested before saying where the effect exists; and with survey data "
           "measured at one time, the result shows when the association is stronger, not that support causally "
           "protects nurses.")],
         False),
        ("Explain the main ways of assessing reliability. When would you use each one, and what are the usual "
         "thresholds?",
         [("p",
           "<b>Reliability</b> is the consistency of a measure across time, items and judges, that is, how free "
           "it is from random error. Every observed score is a true score plus error; reliability is the share "
           "of the total score variance that is true-score variance. It matters because random error hides real "
           "differences between people: a noisy measure weakens correlations and makes real effects harder to "
           "detect. A common guideline is that reliability above .70 is acceptable."),
          ("table", ([["Type", "What it checks", "How", "Use it when"],
                      ["Test–retest", "Stability over time", "Same test twice, correlate scores",
                       "The trait should be stable (e.g., personality)"],
                      ["Parallel forms", "Equivalence of two versions", "Correlate two versions with same mean and variance",
                       "Repeated testing where memory is a problem"],
                      ["Internal consistency", "Do the items of one scale agree?", "Split-half; Cronbach’s alpha",
                       "Multi-item survey scales"],
                      ["Inter-rater", "Agreement between judges", "Two coders rate the same material",
                       "Coding interviews or observations"]],
                     [30, 40, 50, 55], None)),
          ("p",
           "<b>Cronbach’s alpha</b> is the usual index for survey scales: .80–1.0 is acceptable, .70–.80 "
           "marginal, and below .70 questionable, so alpha should be at least .70. The split-half method treats "
           "two halves of the items as parallel forms. For test–retest, a correlation of .50–.60 can be "
           "acceptable, because people really change between the two measurements."),
          ("p",
           "Example: a firm builds a five-item “work engagement” scale. It reports alpha = .84 from the main "
           "survey, so the items agree well. If it wants to use the scale before and after a training "
           "programme, it can also give it twice to a control group a month apart to check stability. If "
           "managers’ open comments are coded into engagement categories, two coders should code the same "
           "comments and their agreement should be reported."),
          ("p",
           "Two limits. High reliability does not mean validity: a scale can consistently measure the wrong "
           "thing, like a bathroom scale that always shows 75 kg for a 70 kg person. And alpha depends on the "
           "number of items, so a long scale can reach a high alpha even when the items are not very closely "
           "related.")],
         False),
        ("You have developed a new scale for “digital leadership.” Explain the different forms of validity and "
         "how you would provide evidence for each one.",
         [("p",
           "<b>Validity</b> is whether an instrument measures what it claims to measure. Construct validation is "
           "a continual process with three steps: define the construct, develop a measure consistent with the "
           "definition, and test empirically whether the observations fit the definition. No single test is "
           "enough, so evidence is collected from several sources."),
          ("p",
           "<b>Face validity</b>: the items look appropriate to the people who answer them. I would ask a few "
           "employees whether the items look like questions about digital leadership. This is the weakest form, "
           "because looking right is not proof. <b>Content validity</b>: the items cover every part of the "
           "construct and nothing else. If digital leadership is defined as promoting digital tools, building "
           "digital skills and leading remote collaboration, each part needs items, and items about general "
           "charisma should be removed. Evidence comes mainly from expert judgment, for example the proportion "
           "of substantive agreement among experts who sort items into the intended parts."),
          ("p",
           "<b>Convergent validity</b>: the scale should correlate strongly with other measures of the same or "
           "very close constructs, such as an existing e-leadership scale. <b>Discriminant validity</b>: it "
           "should not simply duplicate a different construct; if it correlates very highly with a general "
           "transformational leadership scale, it may add nothing new. Factor analysis helps here: the "
           "digital-leadership items should load on their own factor (Chapter 4 gives CFA criteria such as AVE). "
           "<b>Criterion-related validity</b>: the scores should relate to an outcome they ought to predict, "
           "such as the team’s use of digital tools measured at the same time (<i>concurrent</i>) or six months "
           "later (<i>predictive</i>)."),
          ("p",
           "Reliability must come first: an alpha of at least .70 is needed, because an unreliable measure "
           "cannot be valid. A limitation is that validation is never finished. Each new study, sample or culture "
           "adds evidence, and a scale validated with managers in one country may need new checks before it is "
           "used elsewhere.")],
         False),
        ("A company emails a survey to all 1,000 employees on its list; 180 reply. The analyst says: “The response "
         "rate is low, so the results are biased.” Is this necessarily true? Explain response rate, nonresponse "
         "bias and how to deal with them.",
         [("p",
           "The <b>response rate</b> is the share of selected people who answer, here 180 / 1,000 = 18%. A low "
           "rate is a warning sign, but it is not bias by itself. <b>Nonresponse bias</b> appears only when "
           "non-respondents differ from respondents on what the survey measures. If the 820 people who did not "
           "reply are similar to the 180 who did, the results can still be accurate. If, for example, the most "
           "overloaded or most dissatisfied employees ignored the survey, the results will look too positive, "
           "however carefully the 180 answers are analyzed. So the analyst is right to worry but wrong to be "
           "certain."),
          ("p",
           "Sample size and bias are different problems. With 180 respondents the 95% margin of error for a "
           "proportion is roughly ±7% (between ±10% for 100 and ±5% for 400), which is random error and shrinks "
           "with more cases. Nonresponse bias is systematic error: doubling the number of the same kind of "
           "respondents would not remove it."),
          ("p",
           "There are two kinds of remedies. To <b>raise the rate</b>: send reminders, offer small incentives, "
           "keep the questionnaire short, and explain how privacy is protected. To <b>check and correct "
           "bias</b>: compare early and late respondents, because late respondents tend to resemble "
           "non-respondents; compare respondents with the full list on known traits from HR records, such as "
           "department, age and tenure; and, if some groups are under-represented (say, factory staff), weight "
           "the results so that each group counts in its true population share."),
          ("p",
           "Also check the sampling frame. An email list may miss staff without company email, and no response "
           "rate can fix a group that never had a chance to be asked. In the report, state the response rate, "
           "the results of the bias checks and any weighting, and limit conclusions to the population the "
           "respondents really represent.")],
         False),
    ],

    # ------------------------------------------------------------------ Chapter 4
    4: [
        ("Explain the basic logic of structural equation modeling (SEM): what is compared with what, and what "
         "are the four steps of an SEM analysis?",
         [("p",
           "SEM models <b>latent variables</b>, concepts that cannot be observed directly, together with the "
           "relations between them. Each latent variable is measured by several items. SEM combines factor "
           "analysis (building latent variables from items) with regression (testing how variables predict each "
           "other), and it gives both significance tests for single paths and measures of overall fit."),
          ("p",
           "The core idea is a comparison of two covariance matrices. The data are summarized in the <b>sample "
           "covariance matrix S</b>, which holds the variances and covariances of all p items, p(p + 1)/2 unique "
           "elements. The model predicts how strongly the items should covary; this prediction is the "
           "<b>model-implied matrix Σ(θ)</b>, where θ stands for the loadings, variances and paths. Estimation, "
           "usually by maximum likelihood, chooses θ so that Σ(θ) is as close as possible to S. What is left, "
           "S − Σ(θ), is the <b>residual matrix</b>. Small residuals mean the model reproduces the data well. "
           "For example, if two job-satisfaction items both load .80 on a factor with variance 1, the model "
           "implies their covariance is .80 × 1 × .80 = .64 (tracing rule); if the data show .63, the residual "
           "is small."),
          ("p",
           "An SEM analysis has four steps. (1) <b>Specification</b>: draw the model from theory and write it as "
           "equations, deciding which parameters are free and which are fixed to zero. (2) "
           "<b>Identification</b>: check that df = unique elements − estimated parameters is at least zero, "
           "ideally above zero, and fix the scale of each factor. (3) <b>Estimation</b>: obtain each parameter "
           "with its standard error. (4) <b>Evaluation</b>: first judge overall fit with χ² and indices such as "
           "CFI (above .90–.95), RMSEA (below .08) and SRMR (below .05); only if the model fits, test single "
           "parameters with the critical ratio (above 1.96 means p &lt; .05)."),
          ("p",
           "The logic has limits. Good fit shows that the model is consistent with the data, not that it is "
           "true; other models may fit equally well. SEM is correlational unless the design is experimental, and "
           "it needs large samples, about 200 cases and at least 10 cases per estimated parameter.")],
         False),
        ("A CFA gives standardized loadings of .72, .68 and .81 for the three items of “job crafting.” Its "
         "correlation with work engagement is .70 and with proactive personality .78. Calculate CR and AVE and "
         "judge convergent and discriminant validity.",
         [("p",
           "After a CFA model fits, researchers show the quality of each construct. <b>Convergent validity</b> "
           "means the items of one construct agree because they measure the same thing. It is supported when "
           "standardized loadings are significant and at least .50 (ideally .70), when <b>composite "
           "reliability</b> CR = (Σλ)² / [(Σλ)² + Σ(1 − λ²)] is at least .70, and when <b>average variance "
           "extracted</b> AVE = Σλ² / n is at least .50. <b>Discriminant validity</b> means the construct differs "
           "from the others; by the <b>Fornell–Larcker criterion</b>, √AVE must exceed the construct’s "
           "correlation with every other construct."),
          ("p",
           "<b>Calculation.</b> Σλ = .72 + .68 + .81 = 2.21, so (Σλ)² = 4.884. The squared loadings are .518, "
           ".462 and .656, which sum to 1.637, so Σ(1 − λ²) = 3 − 1.637 = 1.363. CR = 4.884 / (4.884 + 1.363) = "
           "4.884 / 6.247 ≈ .78. AVE = 1.637 / 3 ≈ .55. √AVE ≈ .74."),
          ("table", ([["Criterion", "Value", "Threshold", "Verdict"],
                      ["Loadings", ".68–.81", "≥ .50 (ideally .70)", "Met (one item slightly below .70)"],
                      ["CR", ".78", "≥ .70", "Met"],
                      ["AVE", ".55", "≥ .50", "Met"],
                      ["√AVE vs r with engagement", ".74 vs .70", "√AVE &gt; r", "Met, but narrowly"],
                      ["√AVE vs r with proactive personality", ".74 vs .78", "√AVE &gt; r", "Not met"]],
                     [55, 30, 40, 50], None)),
          ("p",
           "<b>Interpretation.</b> Convergent validity is supported: the construct explains about 55% of the "
           "variance of its items, and the items are internally consistent. Discriminant validity is a problem. "
           "Job crafting shares more variance with proactive personality (.78² ≈ .61) than with its own items "
           "(AVE .55), so the two may not be clearly distinct in this sample. A further check is to compare the "
           "two-factor model with a model that merges the two constructs; if the merged model does not fit "
           "significantly worse in a χ² difference test, the constructs are not distinct."),
          ("p",
           "Possible remedies are to review the item wording for overlap with personality, drop or rewrite a "
           "weak item, or argue from theory why the high correlation is expected. A limitation is that these "
           "cut-offs are conventions, not laws, and three items give little room to remove one.")],
         False),
        ("Two SEM models are estimated on the same data. Model A (full mediation: leadership → trust → "
         "performance) gives χ²(52) = 148.6; Model B adds a direct path from leadership to performance and gives "
         "χ²(51) = 139.1. Which model should be preferred? Explain nested model comparison and its alternatives.",
         [("p",
           "Two models are <b>nested</b> when one contains a subset of the other’s parameters, that is, it is "
           "the larger model with some paths fixed to zero. Model A is nested in Model B, because it is Model B "
           "with the direct path set to zero. The nested model estimates fewer parameters, so it always has a "
           "higher χ² and more degrees of freedom. The question is whether its worse fit is larger than chance."),
          ("p",
           "The <b>χ² difference test</b> answers this: Δχ² = χ²<sub>nested</sub> − χ²<sub>target</sub> and "
           "Δdf = df<sub>nested</sub> − df<sub>target</sub>. Here Δχ² = 148.6 − 139.1 = 9.5 with Δdf = 52 − 51 = "
           "1. With one degree of freedom, Δχ² ≥ 3.84 is significant at p &lt; .05, and 9.5 is well above this. "
           "So dropping the direct path makes the fit significantly worse, and Model B is preferred. In "
           "mediation terms, leadership affects performance both through trust and directly: the evidence "
           "points to <b>partial</b> rather than full mediation. If Δχ² had been, say, 2.1, the models would "
           "not differ, and the simpler Model A would be preferred because of parsimony."),
          ("p",
           "Before comparing, both models should have acceptable overall fit (CFI, RMSEA, SRMR); comparing two "
           "poor models only shows which is less bad. The size and significance of the indirect effect should "
           "also be tested, ideally with a bootstrap confidence interval, as in Chapter 3."),
          ("p",
           "Two related tools help in model modification. The <b>Lagrange multiplier test</b> shows which fixed "
           "parameters would improve fit if freed, and the <b>Wald test</b> shows which free parameters could be "
           "dropped. Any change must make theoretical sense and should be confirmed in a new sample. When models "
           "are <b>not nested</b>, because their variables or structures partly differ, the χ² difference test "
           "cannot be used; researchers compare AIC, BIC or ECVI instead, and the model with the smaller value "
           "is preferred. A limitation of all these comparisons is that they choose between the models "
           "proposed; an untested model may fit better still.")],
         False),
    ],
}


_NEW_B = {
    5: [
        ("Describe the classical experiment and its five steps. Why is random assignment better than matching for "
         "forming the groups?",
         [("p",
           "The <b>classical experiment</b> has three pairs of components. The <b>independent and dependent "
           "variables</b>: the independent variable is a stimulus that is present or absent (the cause), and the "
           "dependent variable is the effect. <b>Pretest and posttest</b>: the dependent variable is measured "
           "before and after the stimulus, so we can see the change. <b>Experimental and control groups</b>: only "
           "the experimental group receives the stimulus, and the control group shows what would have happened "
           "without it. A true experiment follows five steps: (1) form at least two groups; (2) assign people to "
           "them at random; (3) pretest; (4) introduce the intervention; (5) posttest. The effect is the change in "
           "the experimental group minus the change in the control group."),
          ("p",
           "Imagine a retailer testing whether a new commission scheme raises sales. With <b>random "
           "assignment</b>, a computer decides by chance which shops get the scheme. Chance spreads every "
           "characteristic, measured or not (manager skill, location, staff motivation), evenly over the groups "
           "on average, so a later difference can be attributed to the scheme. How well this works depends on "
           "group size: with 10 shops per group chance differences can be large, with 200 they are small."),
          ("p",
           "With <b>matching</b>, the researcher pairs shops that are similar on chosen variables, for example "
           "size and last year’s sales, and puts one shop of each pair in each group. Matching balances only the "
           "variables you matched on. If manager skill was not measured, the groups may still differ on it, and "
           "the result is confounded. Matching is therefore weaker than randomization on its own, but it is "
           "useful in small samples when combined with random assignment within each pair: match first, then "
           "flip a coin to decide which member of the pair is treated. The limitation of both methods is the same: "
           "they protect internal validity, but they do not make the sample representative. That needs probability "
           "sampling of subjects, which is a separate step."),
          ],
         False),
        ("Compare the three pre-experimental designs. What does each one lack, and what can go wrong?",
         [("p",
           "Pre-experimental designs are weaker than true experiments because they lack a key element: a "
           "pretest, a control group, or random assignment. They are common in practice because they are cheap, "
           "but they cannot rule out many threats to internal validity. Suppose a hospital introduces a new "
           "shift-planning system to reduce nurse burnout."),
          ("caption", "Pre-experimental designs, illustrated with a nurse-burnout study"),
          ("table", ([
              ["Design", "What it has", "What it lacks", "Main problem"],
              ["One-shot case study", "One group, posttest after the stimulus", "Pretest and control group",
               "Cannot know if anything changed"],
              ["One-group pretest–posttest", "One group, pretest and posttest", "Control group",
               "Change may come from history or maturation"],
              ["Static-group comparison", "Treated and control groups, posttest", "Pretest and random assignment",
               "Groups may have differed from the start"],
          ], [40, 45, 40, 50], None)),
          ("p",
           "In the <b>one-shot case study</b>, the hospital measures burnout only after the new system and finds "
           "it is “moderate”. Without a pretest or comparison, this number means nothing. In the <b>one-group "
           "pretest–posttest</b> design, burnout is measured before and after, and it falls. But a new hospital "
           "director (history), the end of a flu season (maturation), or the fact that the ward with the worst "
           "scores was chosen (regression to the mean) could explain the fall. In the <b>static-group "
           "comparison</b>, a ward with the new system is compared with a ward without it after a year. Burnout "
           "is lower in the new-system ward, but the wards were not randomized and there is no pretest, so the "
           "first ward may always have had lower burnout (selection)."),
          ("p",
           "To improve the study, add the missing elements: a pretest, a control group, and, if possible, random "
           "assignment of wards. If randomization is impossible, a pretest at least shows whether the groups "
           "started at the same level. When writing up such a design, name it honestly and discuss the threats "
           "that remain."),
          ],
         False),
        ("A company randomly assigns half of the teams in one office to a new flexible-working program and keeps "
         "the other half as a control group. After six months it compares productivity. Which threats from contact "
         "between the groups, and from attrition, may bias the result? In which direction?",
         [("p",
           "Random assignment removes selection bias, but it does not protect against what happens <i>after</i> "
           "assignment. Because both groups work in the same office, four threats from contact between groups are "
           "likely. <b>Diffusion or imitation of treatment:</b> control teams hear about the program and copy it, "
           "for example by informally starting later or leaving earlier. The control group then partly receives "
           "the treatment, so the difference shrinks. <b>Compensation:</b> managers feel the control teams were "
           "treated unfairly and give them extra benefits, such as more days off; this also makes the program "
           "look weaker. <b>Compensatory rivalry:</b> control teams work harder to show they do not need the "
           "program, which again hides the effect. <b>Demoralization:</b> control teams feel left out and give "
           "up, so their productivity falls; this makes the program look <i>stronger</i> than it really is."),
          ("p",
           "<b>Attrition</b> is a separate threat. If unhappy employees in the control group quit, the remaining "
           "control group contains more satisfied people, and the comparison is no longer between equal groups. "
           "The direction depends on who leaves, so the researcher should compare the people who left with those "
           "who stayed, and report drop-out rates for each group."),
          ("p",
           "Three design choices reduce these problems. First, randomize at a higher level, for example whole "
           "offices or departments that do not interact, so that groups cannot see each other. Second, tell the "
           "control group it will receive the program later (a waiting-list design), which lowers resentment "
           "and rivalry. Third, monitor what actually happens in both groups during the study. The limitation is "
           "that randomizing whole offices means fewer units, so chance differences between groups become "
           "larger and the estimate less precise."),
          ],
         False),
    ],
    6: [
        ("Compare time-series data, pooled cross sections and panel data. Why do researchers use panel data, and "
         "what are its drawbacks?",
         [("p",
           "All three are longitudinal data, but they differ in how many units are observed and whether the units "
           "stay the same. A cross-sectional study, by contrast, is a single snapshot at one point in time."),
          ("caption", "Three types of longitudinal data"),
          ("table", ([
              ["Type", "Units and periods", "Same units each wave?", "Example"],
              ["Time series", "Few units (small N), many periods (large T)", "Yes (often one unit)",
               "Monthly inflation of one country"],
              ["Pooled cross sections", "Many units, two or more periods", "No, new sample each time",
               "A labor survey with new respondents each year"],
              ["Panel data", "Many units (large N), few periods (small T)", "Yes",
               "The same 800 firms observed 2015–2024"],
          ], [34, 50, 36, 55], None)),
          ("p",
           "Panel data are written (X<sub>it</sub>, Y<sub>it</sub>) for entity i at time t. Researchers use them "
           "for three reasons. First, to <b>describe change</b>: how attitudes, careers or firm strategies develop "
           "over time. Second, to <b>estimate trends better</b>, because several observations on each unit carry "
           "more information than one snapshot. Third, and most important in management research, to "
           "<b>estimate causal models</b>. Panels let us control for unobserved heterogeneity: stable hidden "
           "traits of each firm (culture, business practices) are removed with entity fixed effects, and shocks "
           "common to all firms (a new national regulation) with time fixed effects. A pooled cross section "
           "cannot do this, because each unit is seen only once."),
          ("p",
           "Panels also have drawbacks. Collecting them is expensive and raises sampling and coverage problems. "
           "In micro panels of individuals or households, people stop answering or drop out, and if those who "
           "leave differ from those who stay (for example, failing firms disappear), the sample becomes "
           "selective. In macro panels of countries, units are dependent on each other: a global crisis hits all "
           "of them at once, which causes cross-sectional dependence in the errors. Finally, fixed effects use only "
           "within-unit change, so if a variable barely changes over time, its effect is estimated imprecisely."),
          ],
         False),
        ("Explain entity and time fixed effects. When year dummies are added to the GDP model, the trade "
         "coefficient falls from 0.36 to 0.24 and testparm i.year gives p &lt; .001. What does this tell you?",
         [("p",
           "<b>Entity fixed effects</b> give each unit (country, firm) its own intercept. They control for "
           "hidden variables that differ across units but do not change over time, such as culture or "
           "institutions. <b>Time fixed effects</b> give each year its own intercept. They control for hidden "
           "variables that change over time but are the same for all units, such as a global recession, oil "
           "prices or an international agreement. A model with both is called a two-way fixed-effects model. With "
           "both, β is estimated only from changes within a unit that differ from the average change of all units "
           "in that year."),
          ("p",
           "In the trade example, the one-way model with country effects gives 0.36: a 1% rise in trade within a "
           "country goes with a 0.36% rise in GDP per capita. Adding year dummies reduces it to 0.24 (still "
           "significant, p = .001). The reason is that in some years almost all countries traded more <i>and</i> "
           "grew faster at the same time, for example during global booms. In the one-way model, these common "
           "shocks were partly counted as an effect of trade. The year dummies now absorb them, so 0.24 is a "
           "cleaner estimate. The joint test <i>testparm i.year</i> asks whether all year coefficients are zero; "
           "p &lt; .001 means they are not, so time fixed effects are needed and the two-way model should be "
           "reported. The within R² also rises (from 0.63 to 0.71), because the year effects explain part of the "
           "change over time."),
          ("p",
           "A similar firm example: if wages and training both rise in all firms during a labor shortage, a model "
           "without year effects would attribute the general wage rise to training. The limitation is that fixed "
           "effects remove only stable unit traits and shocks that hit every unit equally. A shock that hits only "
           "some units, or a change inside one unit, such as a new government in one country, can still bias the "
           "estimate."),
          ],
         False),
        ("After a fixed-effects model on 300 firms over 12 years, you run three diagnostic tests. The modified "
         "Wald test gives p &lt; .001, the Wooldridge test p = .002 and the Pesaran CD test p = .41 "
         "(illustrative results). Explain what each test checks and what you should do.",
         [("p",
           "These tests do not change the coefficients; they tell us whether the <b>standard errors</b> can be "
           "trusted. Each one is read the same way: if p &lt; .05, reject the null hypothesis and take action."),
          ("p",
           "The <b>modified Wald test</b> (<i>xttest3</i>) has the null hypothesis that the error variance is "
           "the same in every unit. Here p &lt; .001, so there is <b>heteroskedasticity</b>: some firms, for "
           "example large or volatile ones, have much larger errors than others. Ordinary standard errors are "
           "then wrong, so use the <i>robust</i> option (Huber/White or sandwich standard errors)."),
          ("p",
           "The <b>Wooldridge test</b> (<i>xtserial</i>) has the null hypothesis of no first-order "
           "autocorrelation. Here p = .002, so there is <b>serial correlation</b>: a firm’s error this year is "
           "related to its error last year. This makes standard errors too small and R² too high, so effects look "
           "more certain than they are. The common remedy is to cluster standard errors by firm, which allows "
           "errors to be correlated within each firm over time and also handles heteroskedasticity."),
          ("p",
           "The <b>Pesaran CD test</b> (<i>xtcsd, pesaran abs</i>) has the null hypothesis that residuals are not "
           "correlated across units. Here p = .41, so there is no evidence of <b>cross-sectional dependence</b>; "
           "the firms’ errors do not move together in the same year. If the test had been significant, for "
           "example because of a shared crisis, Driscoll–Kraay standard errors (<i>xtscc</i>) would be suggested. "
           "This result is not surprising: cross-sectional dependence and serial correlation are mainly problems "
           "in macro panels with long time series (over 20–30 years), and 12 years of firm data is a short "
           "panel."),
          ("p",
           "In the paper, write one sentence such as: “Because tests indicate heteroskedasticity and serial "
           "correlation, standard errors are clustered by firm.” The limitation is that clustering works well "
           "only with many clusters; with very few units, clustered standard errors are themselves unreliable."),
          ],
         False),
    ],
    7: [
        ("A study regresses firm sales growth on advertising spending and finds a large positive coefficient. "
         "Manager quality is not measured. Use the omitted-variable bias formula to explain the direction of the "
         "bias.",
         [("p",
           "Omitted variable bias arises when a variable that affects y is left out of the model and is "
           "correlated with an included x. The true model is y = β<sub>0</sub> + β<sub>1</sub>x + γω + u, where ω "
           "is manager quality. Because ω is not observed, we estimate y = β<sub>0</sub> + β<sub>1</sub>x + v, "
           "and the omitted variable moves into the composite error v = γω + u. Now x is correlated with the "
           "error, so x is endogenous and OLS is biased and inconsistent: more data will not remove the problem."),
          ("p",
           "The OLS estimate converges to plim β̂<sub>1</sub> = β<sub>1</sub> + γ·cov(x, ω) / var(x). The second "
           "term is the bias, and its sign depends on two things. First, γ: the effect of the omitted variable on "
           "y. Second, cov(x, ω): how the omitted variable is related to x. If they have the <b>same sign</b>, the "
           "bias is positive and the coefficient is too large; if they have <b>different signs</b>, the bias is "
           "negative and the coefficient is too small. If cov(x, ω) = 0, there is no bias."),
          ("p",
           "In the advertising example, better managers probably raise sales growth directly (γ &gt; 0), and "
           "better managers may also spend more on well-planned advertising (cov &gt; 0). Both are positive, so "
           "the bias is positive: part of the large advertising coefficient is really a manager-quality effect. "
           "Now consider a different omitted variable, the firm’s current market problems. Firms in trouble may "
           "advertise more to win customers back (cov &gt; 0), but their growth is lower (γ &lt; 0). The signs "
           "differ, so this bias is negative and hides some of the true effect. In practice several omitted "
           "variables may push in opposite directions."),
          ("p",
           "The formula is useful in a paper because it lets you argue whether your estimate is an upper or a "
           "lower bound. Its limitation is that it only tells the direction, not the size, of the bias, because γ "
           "and the covariance cannot be measured. To remove the bias you need an instrument, a quasi-experiment, "
           "or, if manager quality is stable, firm fixed effects."),
          ],
         False),
        ("Explain the consequences of measurement error in the dependent variable and in an independent variable. "
         "Why can a badly measured variable hide a real effect?",
         [("p",
           "Management research often uses <b>proxies</b>, observable measures that stand in for concepts that "
           "are hard to measure. Any difference between the true variable and its proxy is <b>measurement "
           "error</b>. It may come from recording mistakes or from a proxy that is conceptually different from the "
           "concept. Its consequences depend on where it occurs."),
          ("p",
           "<b>Error in the dependent variable.</b> Suppose the true outcome is y* and we observe y = y* + w. The "
           "error w becomes part of the regression error. If w is unrelated to the x’s, OLS stays consistent; the "
           "only cost is larger standard errors, so effects are harder to detect. If w is related to an x, it acts "
           "like an omitted variable and OLS is inconsistent. An example is using book leverage instead of market "
           "leverage: if the gap between the two is larger for some types of firms, the estimates are biased."),
          ("p",
           "<b>Error in an independent variable</b> is more serious. Suppose we want the effect of employee "
           "engagement on sales, but engagement is measured with a single noisy survey item, x = x* + w. The "
           "observed x contains w, and w is also in the error term, so x is correlated with the error. With "
           "random (“classical”) error, the coefficient is pushed toward zero. This is called <b>attenuation "
           "bias</b>. The noise makes the relation between x and y look weaker, as if part of the variation in x "
           "had nothing to do with y."),
          ("p",
           "This is why a badly measured variable can hide a real effect: a study may report a small or "
           "non-significant coefficient, and readers conclude that engagement does not matter, when in fact the "
           "measure was poor. Remedies are better measures (multi-item scales with good reliability), several "
           "measures of the same concept, or an instrument for the badly measured variable. The limitation is "
           "that attenuation toward zero is guaranteed only for random error; if the error is systematic, the bias "
           "can go in either direction."),
          ],
         False),
        ("An IV study reports a first-stage F-statistic of 4.2, a Durbin–Wu–Hausman p = .01, and a Hansen J "
         "overidentification test p = .03 with two instruments (illustrative numbers). Interpret each result and "
         "say whether you trust the IV estimate.",
         [("p",
           "<b>First-stage F = 4.2.</b> The first-stage regression of the endogenous variable on the instruments "
           "and controls tests <b>relevance</b>: do the instruments really move x? A common rule of thumb "
           "(Staiger and Stock) is that the F-statistic for the excluded instruments should be above 10. At 4.2 "
           "the instruments are <b>weak</b>. With weak instruments, 2SLS is biased toward OLS, its standard errors "
           "are unreliable, and even a small violation of exclusion causes a large bias. This alone is a serious "
           "warning."),
          ("p",
           "<b>Durbin–Wu–Hausman p = .01.</b> This endogeneity test compares the OLS and IV estimates. A "
           "significant result means they differ, which suggests x is endogenous and OLS is biased. Normally this "
           "would support using IV. But the test relies on the IV estimate, and with weak instruments that "
           "estimate is unreliable, so this result is not convincing either."),
          ("p",
           "<b>Hansen J p = .03.</b> With two instruments for one endogenous variable, the model is "
           "overidentified, and the test checks whether the instruments agree with each other. p &lt; .05 suggests "
           "that at least one instrument violates the <b>exclusion restriction</b>: it affects y through some "
           "other channel than x. Note that the test cannot prove exclusion when it passes, because it assumes "
           "that at least one instrument is valid; but when it fails, as here, it is a clear warning."),
          ("p",
           "Overall, the IV estimate should <b>not</b> be trusted. The instruments are weak and probably not "
           "all valid. The author should search for a stronger instrument with a clear economic argument, such as "
           "an institutional rule or policy change that affects x but not y directly, drop the instrument that "
           "fails the exclusion argument, and report the first-stage regression in full. If no good instrument "
           "exists, another design such as DiD or RDD, or an honest description of the OLS result as a "
           "correlation, is better than a weak IV. A few strong, well-argued instruments are always preferable to "
           "many weak ones."),
          ],
         False),
    ],
    8: [
        ("Write the basic two-period DiD regression, explain the meaning of each coefficient, and explain why T "
         "and A disappear in the two-way fixed-effects version.",
         [("p",
           "The basic DiD regression is Y<sub>it</sub> = β<sub>0</sub> + β<sub>1</sub>T<sub>it</sub> + "
           "β<sub>2</sub>A<sub>it</sub> + β<sub>3</sub>T<sub>it</sub>A<sub>it</sub> + ε<sub>it</sub>. "
           "T<sub>it</sub> = 1 for units that are (or will be) treated, A<sub>it</sub> = 1 for periods after the "
           "intervention, and T<sub>it</sub>A<sub>it</sub> = 1 only for treated units after treatment. Suppose "
           "some provinces introduce a minimum-wage increase and Y is employment in small restaurants."),
          ("caption", "Meaning of the DiD coefficients in the minimum-wage example"),
          ("table", ([
              ["Coefficient", "Meaning", "Minimum-wage example"],
              ["β0", "Control group level before", "Employment in other provinces before the change"],
              ["β1", "Permanent gap between groups", "Treated provinces always have more or fewer jobs"],
              ["β2", "Change over time shared by both groups", "General economic trend in all provinces"],
              ["β3", "Extra change in treated group after treatment", "<b>Effect of the minimum-wage increase</b>"],
          ], [28, 70, 77], None)),
          ("p",
           "Filling in the four combinations shows why β<sub>3</sub> is the effect: the treated group changes by "
           "β<sub>2</sub> + β<sub>3</sub>, the control group by β<sub>2</sub>, and the difference between these "
           "changes is β<sub>3</sub>. So the effect is identified by the interaction term, not by T or A alone."),
          ("p",
           "With many units and periods, the model becomes Y<sub>it</sub> = β<sub>0</sub> + "
           "β<sub>3</sub>T<sub>it</sub>A<sub>it</sub> + u<sub>i</sub> + λ<sub>t</sub> + ε<sub>it</sub>, with unit "
           "fixed effects u<sub>i</sub> and year effects λ<sub>t</sub>. T drops out because it does not change "
           "within a unit, so the unit effects already contain it; they also absorb all other stable differences, "
           "not only the treated–control gap. A drops out because it is the same for all units in a year, so the "
           "year effects contain it; they also absorb every common shock. In Stata, <i>xtreg y did i.year, fe "
           "vce(cluster id)</i> gives the coefficient on <i>did</i>. A further advantage is that treatment need not "
           "be random: it may happen more often in richer provinces or in unusual years, because the fixed effects "
           "may be correlated with treatment. The limitation is that factors that change differently over time in "
           "treated and control units are still not controlled."),
          ],
         False),
        ("Banks in different countries adopt open-banking rules in different years. Explain how a dynamic DiD "
         "(event study) is set up, and interpret these illustrative results: leads −3 and −2 are near zero and "
         "not significant; lags 0 to 4 rise from 0.5 to 2.1 and are significant.",
         [("p",
           "When units are treated at different times, this is <b>staggered adoption</b>, and a <b>dynamic DiD</b> "
           "or <b>event study</b> is used. First, record the year of adoption for each country. Then build a "
           "<b>time-to-event</b> variable: year minus adoption year. Negative values are <b>leads</b> (years "
           "before), zero is the event year, and positive values are <b>lags</b> (years after). Periods far from "
           "the event have few observations, so they are grouped into end bins, for example all years before −5 "
           "set to −5. A dummy is created for each period, and the year just before the event (−1) is left out as "
           "the <b>reference period</b>, so every coefficient is measured relative to it. The model includes unit "
           "fixed effects, and countries that never adopt serve as controls together with the pre-event years of "
           "adopters. Standard errors are clustered by country, the level at which treatment is assigned. In "
           "Stata this can be done with <i>reghdfe</i> or <i>eventdd</i>, and the coefficients are shown in an "
           "event-study plot with 95% confidence intervals."),
          ("p",
           "Read the plot in two halves. The <b>leads</b> test parallel trends: before adoption, treated and "
           "untreated countries should not differ. Here leads −3 and −2 are close to zero and their intervals "
           "cross zero, so there is no sign that adopting countries were already on a different path. This "
           "supports, but does not prove, the parallel trends assumption. The <b>lags</b> show the effect over "
           "time. The outcome is 0.5 higher in the adoption year and 2.1 higher four years later, all significant, "
           "so the effect appears immediately and grows. A growing effect is plausible for a rule that takes time "
           "for banks and customers to use."),
          ("p",
           "If instead the leads had been significant, as in the GDP example where leads −5, −4 and −2 were "
           "negative and significant, the lags could not be read as a causal effect. Limitations remain: "
           "countries may choose the timing because they expect a change, another reform may happen in the same "
           "year, and the far lags rest on few countries, so their intervals are wide."),
          ],
         False),
        ("Discuss the strengths and limitations of DiD compared with a simple before–after comparison and a "
         "treated-versus-control comparison after the event.",
         [("p",
           "Suppose a city introduces a congestion charge in 2022, and we want its effect on retail sales in the "
           "city centre. A <b>before–after comparison</b> looks only at the treated city: sales after minus sales "
           "before. It mixes the charge with <b>secular changes</b> that would have happened anyway, such as the "
           "recovery after a pandemic or the growth of online shopping. A <b>post-only comparison</b> of the "
           "charged city with other cities after 2022 mixes the charge with permanent differences: the charged "
           "city may be larger and richer."),
          ("p",
           "DiD combines the two. The first difference (over time) removes permanent gaps between cities, and the "
           "second difference (between groups) removes changes over time that affect all cities. The control "
           "cities show the counterfactual: how the charged city would have changed without the charge. Its "
           "strengths are that it is simple and transparent (a 2 × 2 table, a graph and a regression all give the "
           "same answer), that it works with observational panel data when randomization is impossible, that "
           "treatment does not need to be random because unit and time fixed effects absorb systematic "
           "differences in levels, and that pre-treatment data allow the key assumption to be checked."),
          ("p",
           "Its limitations follow from the same logic. Everything rests on <b>parallel trends</b>, which can never "
           "be proven for the period after treatment, because the counterfactual is not observed. If the charged "
           "city’s sales were already falling faster, DiD overstates the negative effect. Other problems arise "
           "when <b>another event happens at the same time</b> (for example a new metro line opens in the same "
           "city), when units <b>choose the timing</b> because they expect a change in the outcome, and when "
           "standard errors are <b>not clustered</b> by unit, which makes them too small and effects look "
           "significant when they are not. DiD also estimates the average effect on the treated (ATET), which may "
           "not apply to cities that did not adopt the charge."),
          ("p",
           "A careful reader of a DiD paper should therefore check four things: who is treated and who is the "
           "control group, when treatment starts, the pre-trend evidence, and which fixed effects and clustering "
           "were used."),
          ],
         False),
    ],
    9: [
        ("Compare sharp and fuzzy RDD. How is a fuzzy RDD estimated, and what does its estimate mean?",
         [("p",
           "Both designs use a <b>running variable</b> and a known <b>cutoff</b> c, and both compare units just "
           "above and just below the cutoff. They differ in how strictly the cutoff decides treatment."),
          ("caption", "Sharp versus fuzzy RDD"),
          ("table", ([
              ["", "Sharp RDD", "Fuzzy RDD"],
              ["Rule", "Treatment = 1 if X ≥ c, otherwise 0", "Crossing c only raises the probability of treatment"],
              ["Compliance", "Perfect at the cutoff", "Some units above do not take it, or some below do"],
              ["Estimation", "Jump in the outcome at c", "IV: being above c is the instrument for treatment"],
              ["Estimate", "Effect for units at the cutoff", "LATE for compliers at the cutoff"],
              ["Stata", "rdrobust y x, c(0)", "rdrobust y x, c(0) fuzzy(d)"],
          ], [28, 70, 77], None)),
          ("p",
           "Example: a city gives free business coaching to start-ups that score 60 or more on an application "
           "test. If every start-up above 60 receives coaching and none below does, the design is <b>sharp</b>, "
           "and the jump in survival rates at 60 is the effect. In practice some eligible founders are too busy "
           "to attend, and some below 60 get coaching through an appeal. Then the design is <b>fuzzy</b>."),
          ("p",
           "A fuzzy RDD is estimated in an <b>IV framework</b>. Being above the cutoff is the instrument for "
           "actual treatment. Conceptually, the effect is the jump in the outcome at the cutoff divided by the jump "
           "in the probability of treatment. If survival jumps by 4 percentage points and the share coached jumps "
           "by 50 points, the effect of coaching is about 8 points (illustrative numbers). The result is a "
           "<b>local average treatment effect (LATE)</b>: the effect for <b>compliers</b> near the cutoff, that "
           "is, start-ups that take coaching <i>because</i> they crossed 60. It says nothing about founders who "
           "would never attend."),
          ("p",
           "As in any IV, the first stage must be strong: if crossing the cutoff barely changes treatment, the "
           "estimate is unreliable, so the first-stage F-statistic must be reported. The limitation of both "
           "designs is that the effect is local to the cutoff; a fuzzy design is even narrower, because it also "
           "applies only to compliers."),
          ],
         False),
        ("In an RDD on whether winning a government innovation grant (awarded at an evaluation score of 70) "
         "raises patents, the density test gives p = .02, and one pre-grant covariate, firm age, jumps at the "
         "cutoff (illustrative results). Explain both tests and what you conclude.",
         [("p",
           "RDD rests on the assumption that, near the cutoff, receiving treatment is <b>as good as random</b>. "
           "This is only true if units cannot precisely control their score, and if all other factors are "
           "continuous at the cutoff. Two standard tests check this, similar to the randomization checks in a real "
           "experiment."),
          ("p",
           "The <b>density test</b> (McCrary test, or the newer <i>rddensity</i> command) checks whether the "
           "distribution of the running variable is continuous at the cutoff. H<sub>0</sub>: the density is "
           "continuous. A p-value above .05 means no manipulation was detected; below .05 means the density "
           "jumps. Here p = .02, so there are unusually many firms just above 70. This suggests "
           "<b>manipulation</b>: evaluators may have pushed favored firms from 68 or 69 up to 70, or firms may have "
           "lobbied or reapplied until they passed. The firms just above are then not comparable with those just "
           "below."),
          ("p",
           "The <b>covariate balance</b> test runs the same RDD with each pre-determined variable (measured before "
           "the grant) as the outcome, for example <i>rdrobust firm_age score, c(70)</i>. No such variable should "
           "jump at the cutoff, because the grant cannot change the past. Here firm age jumps: firms just above "
           "70 are older than firms just below. Older firms may patent more anyway, so any jump in patents could "
           "come from age rather than the grant."),
          ("p",
           "The two results point to the same problem, and together they mean the design is not credible: the "
           "estimated effect cannot be read as causal. The honest response is to report both tests, investigate "
           "how scores were assigned, and consider a “donut” check that drops observations very close to the "
           "cutoff, while stating that this only partly fixes the problem. If manipulation is clear, RDD should not "
           "be the main evidence. Compare this with Flammer and Bansal, where the McCrary p-value was 0.997 and "
           "firms on both sides were very similar, which supported their design. The limitation of both tests is "
           "that passing them does not prove randomness; they can only detect visible problems."),
          ],
         False),
        ("Explain the parametric and non-parametric approaches to estimating an RDD, the bandwidth trade-off, and "
         "how to read an RD plot.",
         [("p",
           "The goal of RDD estimation is the size of the jump in the outcome exactly at the cutoff: Δ = "
           "ȳ<sub>above</sub> − ȳ<sub>below</sub>. There are two approaches. The <b>non-parametric</b> (local) "
           "approach uses only observations in a narrow window around the cutoff and compares the outcomes just "
           "above and just below, usually with a local linear fit on each side. The <b>parametric</b> approach "
           "uses all the data and fits a polynomial in the running variable separately on the left and right of "
           "the cutoff; the gap between the two fitted curves at the cutoff is the effect. The parametric approach "
           "uses more data but depends on the chosen polynomial; high-order polynomials can create false jumps. "
           "Modern practice, with <i>rdrobust</i>, is the local approach with a linear fit (p = 1) and a "
           "bias correction (q = 2)."),
          ("p",
           "The <b>bandwidth</b> h is how far from the cutoff observations are used. A narrow bandwidth uses only "
           "very similar units, so <b>bias</b> is small, but there are few observations, so the estimate is "
           "<b>imprecise</b>. A wide bandwidth gives more observations but includes less comparable units, so "
           "bias grows. For example, in a study of a loan-approval credit score cutoff at 650, applicants at 648 "
           "and 652 are very alike, but applicants at 600 and 700 are not. <i>rdrobust</i> chooses the MSE-optimal "
           "bandwidth automatically to balance the two, and the result should be checked with 0.5h, 1.5h and 2h; "
           "it should not depend strongly on the choice."),
          ("p",
           "The <b>RD plot</b> (<i>rdplot y x, c(0)</i>) shows binned averages of the outcome within small ranges "
           "of the running variable, plus fitted lines on each side of the cutoff. A clear jump at the cutoff is "
           "visual evidence of an effect. To read it, ask whether the two lines would connect smoothly apart from "
           "the gap at the cutoff, and whether there are similar jumps elsewhere; jumps at other points, or very "
           "erratic points, suggest a specification problem. The limitation of all these tools is that they "
           "estimate a local effect: whatever bandwidth is used, the answer applies to units near the cutoff."),
          ],
         False),
    ],
}


_NEW_C = {
    10: [
        ("Compare the four models for computing normal (expected) returns in an event study. Which one is used "
         "most often, and why?",
         [("p", "In an event study, the <b>normal return</b> is the return a stock would have earned if the event had "
                "not happened. It is the benchmark: the abnormal return is the actual return minus the normal return. "
                "If the benchmark is wrong, every abnormal return is wrong, so the choice of model matters. There are "
                "four common models."),
          ("caption", "Four normal-return models"),
          ("table", ([
              ["Model", "Normal return", "Strength", "Weakness"],
              ["Constant mean return", "The stock's average return in the estimation window", "Very simple", "Ignores what the market does on the event day"],
              ["Market-adjusted", "The market index return on the same day", "Needs no estimation window", "Assumes beta = 1 for every stock"],
              ["Market model", "α̂<sub>i</sub> + β̂<sub>i</sub>R<sub>mt</sub>, estimated by regression before the event", "Removes market movements and uses each stock's own beta", "Needs a clean estimation window; firm risk may change"],
              ["Control portfolio", "Return of similar firms (size, beta, industry, book-to-market)", "Close benchmark for unusual firms", "Hard to find good matches"],
          ], [33, 50, 46, 46], None)),
          ("p", "The <b>market model</b> is the most common choice. For each firm the researcher regresses the stock's "
                "daily return on the market return over an estimation window of about 100 to 300 trading days "
                "(Armitage, 1995), which ends before the event window so that the news does not affect the estimates. "
                "The model then uses the actual market return on each event day to predict the firm's return. This is "
                "better than the constant mean model, which would treat a general market crash on the event day as "
                "part of the event, and better than the market-adjusted model, which treats a defensive stock "
                "(beta 0.6) and a risky tech stock (beta 1.6) in the same way. Adding more factors, as in the "
                "Fama–French three-factor model, is possible, but the gain over the market model is usually small."),
          ("p", "For example (illustrative numbers), suppose a retailer with β̂ = 0.8 and α̂ ≈ 0 announces a new CEO on a "
                "day when the market rises 2.5%. The market model predicts +2.0%. If the stock rose 3.0%, the abnormal "
                "return is about +1.0%; the constant mean model would wrongly call almost the whole 3% abnormal. The "
                "main limitation of all four models is that they assume the normal relationship stays stable from the "
                "estimation window to the event window.")],
         False),
        ("A study of 80 product-recall announcements reports the following (illustrative numbers): AAR on day −1 = "
         "−0.2% (t = −0.9), day 0 = −1.4% (t = −4.1), day +1 = −0.5% (t = −1.8); CAAR(−1, +1) = −2.1% (t = −3.6). "
         "Explain AR, AAR, CAR and CAAR, and interpret these results.",
         [("p", "The <b>abnormal return (AR)</b> is one firm's actual return on one day minus its normal return. One AR "
                "is very noisy, so ARs are aggregated across firms and over days. The <b>average abnormal return "
                "(AAR)</b> on day τ is the mean AR of all N firms on that event day: AAR<sub>τ</sub> = (1/N) "
                "Σ<sub>i</sub> AR<sub>iτ</sub>. Adding the AARs over the event window gives the <b>cumulative average "
                "abnormal return (CAAR)</b>. Alternatively, we first add each firm's ARs over the window to get its "
                "<b>cumulative abnormal return (CAR)</b> and then average the CARs. Both routes give the same mean. "
                "Days are counted in event time, so day 0 is each firm's own announcement day, even if the "
                "announcements happened in different years."),
          ("p", "The null hypothesis is that the event has no effect, so the mean abnormal return is zero. The test "
                "statistic is the mean (AAR or CAAR) divided by its standard deviation, compared with the standard "
                "normal or t distribution; |t| above about 1.96 is significant at the 5% level. The variance of the "
                "CAAR is the sum of the daily variances."),
          ("p", "Interpretation: on day −1 the AAR is small and not significant, so there is little sign of leaks before "
                "the announcement. On day 0 the AAR of −1.4% is large and clearly significant: this is the main market "
                "reaction. Day +1 adds a further −0.5%, which is only marginally significant (t = −1.8); it may reflect "
                "recalls announced after the market closed. Over the three-day window the CAAR of −2.1% (t = −3.6) is "
                "significant, so on average a recall announcement reduced firm value by about 2% in three days. This "
                "pattern, a jump at day 0 and little movement afterwards, is what an efficient market predicts; a CAAR "
                "plot would show it clearly."),
          ("p", "Limitations: an average can hide very different firms, and one extreme firm can drive the mean, so the "
                "researcher should check outliers, remove firms with confounding news in the window, and test "
                "robustness with other windows such as (0, +1).")],
         False),
        ("You want to know how investors react when a firm suddenly announces that its CEO has resigned. Describe "
         "how you would carry out the study, following the seven steps of an event study.",
         [("p", "An event study measures how the stock price, and therefore firm value, reacts to news. MacKinlay (1997) "
                "describes seven steps, and each step for this question is shown below."),
          ("p", "<b>1. Event definition.</b> The event is the first public announcement of an unplanned CEO resignation, "
                "not planned retirements. Day 0 is the date the news first became public, found in news archives, "
                "because a later official filing date would miss the reaction. The event window is short, for example "
                "(−1, +1) in daily data, to allow for small leaks and after-hours announcements. <b>2. Firm "
                "selection.</b> Listed firms with daily price data around the event, for example over ten years. The "
                "researcher reports the sample and removes firms with confounding news in the window, such as an "
                "earnings release on the same day. <b>3. Normal and abnormal returns.</b> Abnormal return = actual "
                "return − normal return, with the market model as the benchmark."),
          ("p", "<b>4. Estimation procedure.</b> α and β are estimated for each firm in an estimation window of about "
                "100 to 300 trading days that ends before the event window, so the resignation news does not affect "
                "them. <b>5. Testing procedure.</b> H<sub>0</sub>: the resignation has no effect on value. ARs are "
                "averaged across firms and summed over the window into a CAAR, which is tested against zero with a t "
                "test. <b>6. Empirical results.</b> Report AARs by day, the CAAR with its t-value, the number of "
                "firms, and a CAAR plot, together with checks on outliers and alternative windows. <b>7. Interpretation.</b> "
                "Explain the economic meaning. A negative CAR suggests investors see the loss of the CEO as bad news or as "
                "a signal of hidden problems; a positive CAR suggests they welcome a change."),
          ("p", "Main risks: resignations are often preceded by rumors, so part of the reaction may happen before day 0 "
                "and the measured effect will be too small. The resignation may also trigger later events, such as the "
                "choice of a successor, which the price already reflects. Regressing the CARs on firm characteristics "
                "(for example, firm performance before the resignation) helps explain why reactions differ.")],
         False),
    ],
    11: [
        ("Compare the three main schools of grounded theory. Why should a study state which school it follows?",
         [("p", "Grounded theory was created by Barney Glaser and Anselm Strauss in <i>The Discovery of Grounded "
                "Theory</i> (1967). Its aim is to build a middle-range theory inductively from data. Later the two "
                "founders went separate ways, and today three schools exist. They share the core techniques (constant "
                "comparison, theoretical sampling, memos and theoretical saturation) but differ in philosophy, coding "
                "steps and the role of the researcher."),
          ("caption", "Three schools of grounded theory"),
          ("table", ([
              ["", "Classic (Glaser)", "Strauss and Corbin (1990)", "Constructivist (Charmaz, 2014)"],
              ["Philosophy", "Leans toward positivism: theory emerges from data", "Post-positivist; procedural", "Constructivist: theory is co-constructed"],
              ["Coding steps", "Open, selective, theoretical", "Open, axial, selective (coding paradigm)", "Initial, focused, theoretical"],
              ["Researcher", "Stays sensitive but avoids personal influence", "Actively maps links between categories", "Reflects on own position; works with participants"],
          ], [27, 48, 50, 50], None)),
          ("p", "<b>Glaser's classic version</b> asks the researcher to come to the field with as few preconceptions as "
                "possible and let the theory “emerge.” <b>Strauss and Corbin</b> added more structure: axial coding with "
                "a coding paradigm that links causal conditions, the phenomenon, context, intervening conditions, "
                "action strategies and consequences. This makes the method easier for beginners to follow, but "
                "Glaser criticized it for forcing data into a fixed frame. <b>Charmaz</b> argues that the researcher "
                "cannot be a neutral observer; the theory is one interpretation built together with participants, so "
                "the researcher must reflect on how his or her background shapes the analysis."),
          ("p", "Imagine a study of how gig-economy drivers come to trust a ride-hailing app. A Glaserian would let "
                "categories such as “testing the algorithm” emerge freely; a Strauss–Corbin researcher would place "
                "them in the coding paradigm (cause, context, strategy, consequence); a Charmaz researcher would also "
                "discuss how being a former driver influenced the questions asked."),
          ("p", "A study must state its school because the coding terms, the steps and the claims about objectivity "
                "differ. Mixing them, for example claiming that theory simply emerged while using a fixed coding "
                "paradigm, makes the method description blurred and is a common weakness reviewers point out.")],
         False),
        ("How should the quality of a grounded theory study be judged? Discuss the main quality criteria, the "
         "limitations of the method and common misuses.",
         [("p", "Qualitative studies are not judged by p-values but by believability, trustworthiness, coherence and "
                "the logic of the interpretation. For grounded theory, six criteria show whether a study is solid. "
                "<b>Data grounding</b>: every concept, category and proposition can be traced back to original "
                "quotes or observations. <b>Conceptual density</b>: categories have clear properties and dimensions, "
                "and the relations between them are argued, not just labeled. <b>Process presentation</b>: the theory "
                "explains how action and interaction unfold over time, not only a static list of themes. <b>Adequate "
                "comparison</b>: constant comparison runs through the whole study and includes negative or deviant "
                "cases that could contradict the theory. <b>Reflexive transparency</b>: the researcher states his or "
                "her stance, and the coding, memos and integration steps can be followed. <b>Theoretical "
                "saturation</b>: data collection stopped because new data added no new concepts, categories or "
                "relations, not because a quota was reached."),
          ("p", "A reader can check these criteria directly. For example, in a study of how small-business owners decide "
                "to hand over the firm to their children, a good paper shows a chain from quotes to codes, to "
                "categories, to a core category such as “letting go gradually,” explains how the process changes over "
                "time, discusses an owner who did not fit the pattern, and describes when and why interviewing "
                "stopped."),
          ("p", "The method also has built-in limits. It is time-consuming, because collection and analysis must "
                "alternate over many rounds. It produces middle-range theory, so transfer to other settings is "
                "limited and must be argued. It depends heavily on the researcher's sensitivity and analytical skill. "
                "And because three schools exist, method descriptions are sometimes unclear."),
          ("p", "Common misuses are: presenting only a coding table with no relations between categories and no "
                "storyline; forcing data into a framework chosen in advance; stopping at a fixed number of "
                "interviews instead of at saturation; and treating grounded theory as a labeling technique while "
                "ignoring its inductive stance. A study with these problems may still be useful qualitative "
                "description, but it should not be called grounded theory.")],
         False),
        ("What is ethnography, and what is the role of the ethnographic researcher? How does ethnography differ "
         "from grounded theory and phenomenology?",
         [("p", "<b>Ethnography</b> studies the cultural patterns and perspectives of a group in its natural setting, "
                "with the researcher becoming part of that setting. It comes from anthropology, where it is called "
                "“doing fieldwork” or “going native.” The goal is a picture of the “way of life” of an identifiable "
                "group: how its members interact, what they value and what rules they follow without saying them. "
                "Ethnography is both a process and a product; the product is an ethnographic account, a rich and "
                "detailed description of the culture."),
          ("p", "The ethnographer is the <b>primary research instrument</b>. Instead of handing out questionnaires, he "
                "or she observes, takes part, talks informally and collects documents. The researcher usually stays a "
                "year or more in the field, long enough to see a full cycle of activity. For example, a researcher who "
                "wants to understand the culture of a hospital emergency team might work alongside the team for a "
                "whole year, so that seasonal peaks, staff turnover and quiet periods are all observed. The main "
                "challenge is to balance <b>involvement and detachment</b>. The insider view brings familiarity, "
                "empathy and identification with the group, which reveals meanings outsiders miss. The outsider view "
                "keeps a broad, analytical perspective. A researcher who becomes too involved may stop noticing what is "
                "unusual; one who stays too distant may never be trusted with honest answers."),
          ("p", "Ethnography differs from other qualitative methods in its aim. <b>Grounded theory</b> builds a "
                "middle-range theory that explains a social process, by linking categories through coding, constant "
                "comparison and theoretical sampling. <b>Phenomenology</b> describes the common essence of a lived "
                "experience, such as what it means to be laid off, but does not build a theoretical framework. "
                "<b>Ethnography</b> focuses on the whole culture of a group and on long immersion, not on generating "
                "theory. So a question like “through what process do nurses adapt to a new shift system?” fits grounded "
                "theory, while “what are the shared norms of this emergency team?” fits ethnography."),
          ("p", "Limitations of ethnography: it is very time-consuming, access to the group can be hard, the findings "
                "depend strongly on one researcher's interpretation, and the results describe one group and are hard "
                "to generalize.")],
         False),
    ],
    12: [
        ("Explain Yin's four tests of case study quality and the tactics used to meet each test.",
         [("p", "Case studies are often criticized as subjective anecdotes. Yin's answer is that a case study can be "
                "rigorous if the researcher plans for four tests of design quality and uses specific tactics for each. "
                "Being able to name the tests and their tactics is the standard way to show rigor in a case study."),
          ("caption", "Yin's four tests and their tactics"),
          ("table", ([
              ["Test", "Meaning", "Tactics"],
              ["Construct validity", "Correct operational measures for the concepts", "Multiple sources of evidence; chain of evidence; key informants review the draft"],
              ["Internal validity", "A causal relationship is correctly established (explanatory studies)", "Pattern matching; explanation building; addressing rival explanations; logic models"],
              ["External validity", "The domain to which findings can be generalized", "Theory in single-case studies; replication logic in multiple-case studies"],
              ["Reliability", "The operations can be repeated with the same results", "Case study protocol; case study database"],
          ], [33, 62, 80], None)),
          ("p", "<b>Construct validity</b> is a problem because case evidence can be subjective. If a researcher claims "
                "a firm has a “learning culture,” several sources (interviews, training records, meeting notes) should "
                "point the same way, and informants should check the draft. <b>Internal validity</b> matters when the "
                "study makes causal claims about events not directly observed. The researcher states a predicted "
                "pattern, compares it with what happened, and rules out rival explanations. <b>External validity</b> "
                "is a major concern because cases are few and not random; generalization is to theory (analytic "
                "generalization), supported by replication across cases. <b>Reliability</b> means that another "
                "researcher following the same protocol should collect similar evidence; the database lets others "
                "inspect the raw evidence."),
          ("p", "Example: a study of why a bank's digital transformation succeeded. The researcher writes a protocol "
                "with the interview questions, stores transcripts and documents in a database, interviews managers, "
                "IT staff and branch employees and reads project reports (construct validity), tests the explanation "
                "“top-management support drove success” against the rival “a large budget drove success” (internal "
                "validity), and adds a second bank with a smaller budget to see whether the pattern repeats "
                "(external validity)."),
          ("p", "Limitation: the tests make case research more systematic, but analysis still depends partly on the "
                "researcher's judgment. Gibbert, Ruigrok and Wicki (2008) examined how far published case studies "
                "actually report these tests.")],
         False),
        ("Compare single-case and multiple-case designs. When is a single case justified, and what is replication "
         "logic?",
         [("p", "In a <b>single-case design</b> the whole study rests on one case; in a <b>multiple-case design</b> "
                "several cases are studied and compared. The choice is part of the research design and must follow "
                "from the research question, because it decides what kind of conclusions the study can support."),
          ("p", "Yin gives four situations that justify a single case. A <b>critical case</b> tests an established "
                "theory under conditions where it should clearly hold: if it fails here, it fails. A <b>revelatory "
                "case</b> gives access to a phenomenon that researchers could not study before, for example a firm "
                "that lets a researcher observe its board meetings during a crisis. An <b>extreme, deviant or unique "
                "case</b> is so unusual that it is worth documenting. A <b>typical case</b> shows the ordinary "
                "conditions of an everyday situation. A single case can go very deep, but the conclusions depend on "
                "one setting, and a reader may ask whether the case is special."),
          ("p", "A multiple-case design uses <b>replication logic</b>: each case is treated like a repeated experiment, "
                "not like one more respondent in a sample. <b>Literal replication</b> chooses a case expected to give "
                "similar results. <b>Theoretical replication</b> chooses a case expected to give contrasting results "
                "for predictable reasons. For example, a researcher who thinks that a strong local partner helps "
                "foreign firms succeed in a new market might study two firms with strong partners (literal "
                "replication, both expected to succeed) and two without (theoretical replication, both expected to "
                "struggle). If all four cases follow the predicted pattern, the theory is much more convincing than "
                "with one case."),
          ("p", "Multiple cases give stronger cross-case inference and better external generalization, and they allow "
                "comparison across settings. Their cost is more time, access and resources, and less depth per case. "
                "In both designs cases are chosen purposively, not randomly, so the generalization is analytic (to "
                "theory), not statistical (to a population). Adding cases is never a way to reach a representative "
                "sample; it is a way to test whether the theory holds across conditions.")],
         False),
        ("A researcher studies one firm's innovation process using only three interviews with the CEO. Evaluate "
         "the evidence base and explain how the six sources of evidence and Yin's three principles of data "
         "collection would improve the study.",
         [("p", "The evidence base is weak. A single informant gives one view, and a CEO has strong reasons to present "
                "the firm's innovation as planned and successful. Interviews are targeted and insightful, but they "
                "suffer from response bias, poor recall, poorly worded questions and reflexivity (the interviewee being "
                "influenced by the interviewer). Relying on one informant without triangulation is one of the common "
                "pitfalls of case research, and it weakens construct validity."),
          ("p", "Yin lists six sources of evidence, each with different strengths. <b>Documents</b> (project reports, "
                "emails, press releases) are stable and exact, but may be selective. <b>Archival records</b> (R&amp;D "
                "budgets, patent counts, staff records) are precise and often quantitative. <b>Interviews</b> should "
                "include engineers, middle managers and perhaps customers, not only the CEO. <b>Direct "
                "observation</b> of product meetings shows reality in context, though it is time-consuming. "
                "<b>Participant observation</b>, such as joining a project team for some weeks, gives insight into "
                "motives but risks changing events. <b>Physical artifacts</b>, such as prototypes, can reveal how the "
                "technical work was really done."),
          ("p", "Yin's three principles organize this evidence. <b>Principle 1, use multiple sources:</b> if the CEO says "
                "ideas come from frontline staff, check this against meeting minutes and engineer interviews. When "
                "sources converge (triangulation) the finding is stronger; when they conflict, the conflict itself is "
                "a finding. <b>Principle 2, create a case study database:</b> an organized store of notes, documents, "
                "tables and narratives, kept separate from the report, so others can inspect the evidence; this "
                "raises reliability. <b>Principle 3, maintain a chain of evidence:</b> an outside reader should be able "
                "to follow each conclusion back to the data and the circumstances in which it was collected, and "
                "forward from the research question to the conclusion."),
          ("p", "Limitation: more sources cost more time and require skill in several collection methods, and access "
                "to documents or meetings may be refused. The researcher should report which sources could not be used "
                "and how this limits the conclusions.")],
         False),
    ],
    13: [
        ("Explain the four reliability and validity checks for LLM-based research, and how each can be tested "
         "and reported.",
         [("p", "When an LLM codes text, it acts as a measurement instrument. Like a questionnaire, it must be shown to "
                "measure the right concept and to do so consistently. Four checks are central."),
          ("p", "<b>1. Construct validity.</b> The coding scheme must match the definitions of the constructs. If a "
                "study measures “innovation talk” in earnings calls, the definition must say whether a new marketing "
                "slogan counts. The risks are <b>concept drift</b>, where a category slowly changes meaning during the "
                "work, and mixing ideas from different theories. Test it by comparing the model's labels with careful "
                "human coding on a pilot sample and by reading the model's rationales against the text. "
                "<b>2. Prompt sensitivity.</b> Wording, examples and the <b>temperature</b> setting (how random the "
                "output is) all affect results. Fix and document them, and show that the main results still hold "
                "when the wording or examples are changed slightly."),
          ("p", "<b>3. Rating agreement.</b> Check consistency across people, across models and across repeated runs "
                "of the same model, and report reliability coefficients such as Cohen's kappa. For example "
                "(illustrative), two humans and the LLM code the same 400 earnings-call passages; if human–LLM "
                "agreement is close to human–human agreement, the LLM can code the rest. Re-running 200 passages a "
                "week later shows whether the labels are stable. <b>4. Hallucination check.</b> A hallucination is "
                "output that sounds plausible but is not supported by the source. Each label's rationale should "
                "quote the text, and a random sample should be checked by hand to confirm that every conclusion is "
                "traceable to the source, with no invented completion."),
          ("p", "All four checks belong in the methods section, together with the model name and version, the date of "
                "access, the full prompt, the share of outputs reviewed by humans and known limitations. Their limit "
                "is that they show reliability for this model version and these data; when the model is updated, the "
                "checks must be repeated, which is why the version must be locked and all outputs saved.")],
         False),
        ("How can an LLM support the qualitative analysis of interview transcripts? Discuss its roles, the rules "
         "for using it, and its strengths and limitations.",
         [("p", "In qualitative analysis an LLM can help derive themes, extract example quotes and assist the coding of "
                "interview transcripts and open-ended survey answers. It can play two roles. As a <b>novice research "
                "assistant</b>, it works inside a coding scheme the researcher already has: it organizes passages and "
                "tags them with existing themes. As a <b>framework collaborator</b>, it proposes candidate categories, "
                "which the researcher then accepts, merges or rejects. The workflow runs from transcripts to candidate "
                "themes and tagged passages, then to a revised coding scheme, then to the researcher's confirmation, "
                "and finally to archived examples linked to their source."),
          ("p", "Three operating rules keep the analysis rigorous. First, keep the original quotes and their exact "
                "locations, so that every theme can be traced back to the data. Second, theme names must be grounded "
                "in the data, not in the model's general knowledge. Third, the researcher must stay in direct contact "
                "with the data and read the transcripts, not only the model's summaries. For example, in 40 interviews "
                "with nurses about burnout, the LLM might suggest themes such as “staff shortages” and “emotional "
                "labor”; the researcher reads the tagged passages, notices that “feeling unheard by managers” is "
                "missing, adds it, and revises the scheme."),
          ("p", "<b>Strengths:</b> the LLM handles large amounts of text quickly, reads meaning rather than keywords, "
                "and makes it cheap to try and revise coding schemes. It can also act as a second pair of eyes that "
                "points to passages the researcher overlooked. <b>Limitations:</b> it may produce themes that sound "
                "convincing but are not supported by the data (hallucination); it tends toward generic, common "
                "themes and may miss subtle or unusual meanings, which are often the most interesting in qualitative "
                "work; and its output varies with prompt wording and model version. Interview data are also "
                "sensitive, so transcripts must be de-identified and legal compliance checked before uploading. "
                "Finally, the researcher bears full responsibility for the interpretation; the AI is not an author. "
                "Davison (2024) discusses these ethical issues for generative AI in qualitative analysis.")],
         False),
        ("How can LLMs be used in a literature review? Explain what an evidence table is and the boundaries a "
         "researcher must respect.",
         [("p", "LLMs can summarize long documents, compare several papers, extract key information, and point out "
                "disagreements and gaps in a literature. This is useful because the number of published papers on "
                "most management topics is far larger than one person can read quickly. LLMs help at three stages: "
                "the <b>early scan</b> of a field, a <b>draft synthesis</b> of what is known, and building an "
                "<b>evidence table</b>."),
          ("p", "An evidence table has one row per paper and a fixed set of columns: the research question and "
                "theoretical lens; the sample, data and method; the main findings and conclusions; the limitations and "
                "boundaries; and the points of agreement and disagreement with other papers. For example, a researcher "
                "reviewing 60 studies on remote work and productivity could ask the LLM to fill these columns for each "
                "paper. The finished table quickly shows that, say (illustrative), most studies use surveys of "
                "knowledge workers, few use objective output data, and findings differ between short-term and "
                "long-term studies. Such a pattern points to a research gap."),
          ("p", "The boundaries are strict. First, every summary must be checked against the original paper, because "
                "the model may misstate a finding, for example turning “no significant effect” into “a positive "
                "effect.” Second, every citation must be traced to its source. LLMs can produce references that look "
                "real, with plausible authors, journals and years, but do not exist. Citing such a paper is a serious "
                "error. Third, claims or papers invented by the model must never be trusted; the model is a reading "
                "assistant, not a source of evidence."),
          ("p", "The main strength is speed: the LLM turns a large pile of papers into a structured overview. The main "
                "limitations are hallucination, uneven coverage (the model only sees the papers the researcher gives "
                "it, or what it learned in training) and loss of nuance in short summaries. The researcher remains "
                "responsible for the review and should report how the LLM was used, which model and version, and how "
                "outputs were checked.")],
         False),
    ],
}


MORE_QA = {}
for _part in (_NEW_A, _NEW_B, _NEW_C):
    for _sec, _items in _part.items():
        MORE_QA.setdefault(_sec, []).extend(_items)
