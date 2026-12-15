"""Practice exam questions with model answers, one section per chapter.

Same markup rules as content.py. Each item is (question, blocks, from_past_exam).
The answers deliberately use new examples and angles instead of repeating the chapter text.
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
    "The final exam has four essay questions worth 25 points each. Past papers use three kinds: <b>explain a "
    "method</b>, <b>compare two methods</b>, and <b>write a Results section</b> from a paper’s hypotheses and table. "
    "The 2025–2026 paper had four essay questions; the three that were visible in the exam photo are included here with their <b>exact wording</b> and model answers (Q1 mediation / Baron &amp; Kenny / Sobel / bootstrap in Chapter 3; Q2 EFA vs CFA in Chapter 4; Q3 write a Results section for the ESG geopolitics paper in Chapter R). Questions marked <b>[past exam]</b> are those items. Question 4 was not visible in the photo. Practice questions for every chapter stay in place as well. The answers here do not repeat the "
    "chapters. They use new examples, everyday comparisons and the traps examiners like, so reading them is a "
    "second, different pass through the material. A safe structure for any essay: define it, say why it is "
    "needed, give the steps or the key assumption, say how to test or read it, and add one example."
)

QA = [
    ("Chapter R · Reading results of the models", [
        ("A classmate says: “The coefficient has three stars, so it is a very big effect.” What is wrong with this, "
         "and how should a coefficient be judged?", [
            ("p", "Stars only say how sure we are that the effect is not zero; they say nothing about how big it is. "
                  "With 100,000 observations, an effect of 0.001 can get three stars and still be meaningless. With 60 "
                  "observations, a large effect can miss the 5% level. So judge a coefficient in three separate steps. "
                  "<b>Direction:</b> is the sign the one the hypothesis predicts? <b>Size:</b> what does a one-unit change "
                  "in X mean in real units of Y, and is that large or small in practice? <b>Certainty:</b> the standard "
                  "error, p-value and confidence interval tell you how precisely it is estimated. Only when the sign is "
                  "right and p is below the chosen level (usually .05) do you write “supported.” And even then, a "
                  "correlation from a survey is still an association; the design, not the stars, earns a causal claim."),
        ], False),
        ("In a model with an interaction, a student reads the main effect of X as “the effect of X for everyone.” "
         "Explain the mistake with a small numerical example.", [
            ("p", "Suppose sales training (X) predicts sales, and region (Z: 1 = city, 0 = rural) moderates it. The "
                  "model gives X = 0.10 and X × Z = 0.30. The 0.10 is the effect of training when Z = 0, that is, in "
                  "rural shops only. In city shops the effect is 0.10 + 0.30 = 0.40, four times larger. Reading 0.10 as "
                  "“the” effect of training would badly understate it for the city. The rule: once a product term is in "
                  "the model, each main effect is the effect when the other variable equals zero. That is why "
                  "continuous moderators are centered first, so that “zero” means “average” and the main effect "
                  "becomes the effect at the average level. To present the result, calculate and plot the effect of X "
                  "at a few meaningful values of Z (the simple slopes)."),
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
            ("p", "<i>Model answer.</i> “Table Q reports fixed-effects regressions of subsidiary ESG performance, based "
                  "on 8,412 subsidiary-year observations from Refinitiv Eikon. All models include subsidiary and year "
                  "fixed effects and controls for size, ROA, leverage and subsidiary age; standard errors are clustered "
                  "by subsidiary. Model 1 contains the controls and the two conflict dummies, neither of which is "
                  "significant."),
            ("p", "Hypothesis 1 predicts that interstate tension increases a subsidiary’s ESG performance. In Model 2, "
                  "media-reported tension has a positive and significant coefficient (b = 0.142, SE = 0.031, "
                  "p &lt; .001): a one-standard-deviation rise in tension goes with a 0.14 SD higher ESG score, and "
                  "within R² rises from 0.21 to 0.23. Hypothesis 1 is supported."),
            ("p", "Hypothesis 2 predicts a stronger effect when the countries have a history of conflict. In Model 3 "
                  "the interaction of tension and conflict history is positive and significant (b = 0.087, SE = 0.029, "
                  "p &lt; .01); the effect of tension is 0.118 without such a history and 0.205 with one. Hypothesis 2 "
                  "is supported. Hypothesis 3 predicts a weaker effect when the countries are already in conflict. In "
                  "Model 4 the interaction of tension and ongoing conflict is negative and significant (b = −0.104, "
                  "SE = 0.046, p &lt; .05); the effect of tension falls from 0.151 to 0.047. Hypothesis 3 is supported. "
                  "Taken together, subsidiaries appear to use ESG as a nonmarket strategy when tension rises, especially "
                  "after past conflict, but much less once open conflict has begun.”"),
            ("p", "<i>What earns the marks:</i> sample and model first; one paragraph per hypothesis; b, SE and p for "
                  "the key coefficient; the size explained in words; the interaction turned into two concrete effects; "
                  "and a clear “supported / not supported” at the end of each paragraph."),
        ], False),
        ("<b>Past exam 2025–2026 · Question 3 (exact wording).</b> Write the “Results” section according to the "
         "following information of a paper.<br/><br/>"
         "<b>Title:</b> ESG as a nonmarket strategy to cope with geopolitical tension: Empirical evidence from "
         "multinationals’ ESG performance<br/><br/>"
         "<b>Hypothesis 1:</b> As media-reported interstate tension between its home and host countries increases, "
         "a foreign MNE’s (Multinational Enterprise) host-country subsidiary will enhance its ESG performance.<br/><br/>"
         "<b>Hypothesis 2:</b> If its home country has a history of conflict with its host country, a subsidiary of a "
         "foreign MNE will enhance its ESG performance even more in the wake of media-reported interstate tension.<br/><br/>"
         "<b>Hypothesis 3:</b> If its home and host countries are already involved in interstate conflict, the "
         "relationship between media-reported interstate tension and an MNE subsidiary’s ESG activities in the host "
         "country will diminish.<br/><br/>"
         "<b>Data and sample:</b> Our main data source is the Refinitiv Eikon database, which provides comprehensive "
         "organizational, financial, and ESG data on publicly traded firms in global market. To the best of our "
         "knowledge, no previous study has examined the ESG performance of foreign MNE subsidiaries across a range of "
         "countries.", [
            ("p", "<i>Model answer (based on the published paper: Kim, Kwak and Park, Strategic Management Journal).</i> "
                  "“We tested the hypotheses with fixed-effects panel regressions of subsidiary ESG scores, using "
                  "Refinitiv Eikon data for 2002–2019. The final sample has 1,433 firm-year observations of 207 unique "
                  "foreign subsidiaries of MNEs, from 23 home countries and located in 34 host countries. Media-reported "
                  "interstate tension is measured with the lagged Goldstein conflict–cooperation scale from GDELT. "
                  "Historical and ongoing conflict are coded from the International Crisis Behavior data. Models include "
                  "firm and other fixed effects and financial controls. Multicollinearity is not a concern (mean VIF = "
                  "1.36)."),
            ("p", "Hypothesis 1 predicts that higher media-reported tension leads to higher subsidiary ESG performance. "
                  "In the main specification, the coefficient of interstate tension is positive and significant "
                  "(β = 1.039, p = .045). Hypothesis 1 is supported: when home–host tension rises in the media, foreign "
                  "subsidiaries raise their ESG activities."),
            ("p", "Hypothesis 2 predicts that a history of conflict strengthens this positive response. The interaction "
                  "of interstate tension with historical conflict is positive and significant (β = 9.036, p = .040). "
                  "Hypothesis 2 is supported: subsidiaries from home countries with a past conflict against the host "
                  "country increase ESG even more when media tension rises."),
            ("p", "Hypothesis 3 predicts that ongoing conflict weakens (and can reverse) the tension–ESG link. The "
                  "coefficient of ongoing conflict is negative (β = −9.042, p &lt; .001), and the interaction of tension "
                  "with ongoing conflict is also negative and significant (β = −10.603, p &lt; .001). Together these "
                  "terms make the overall effect of tension negative when conflict is already under way. Hypothesis 3 is "
                  "supported. In short, ESG works as an insurance-like nonmarket strategy when tension is rising and "
                  "when conflict is historical, but not when the home and host countries are already in active "
                  "conflict.”"),
            ("p", "<i>How to write this in the exam if no numbers are printed:</i> still follow the same order—sample and "
                  "model, then one short paragraph per hypothesis ending with “supported / not supported.” If the exam "
                  "gives a results table, quote b (or β), SE or p for the key coefficient of each hypothesis, as in the "
                  "practice table above."),
        ], True),
    ]),
    ("Chapter 1 · Introduction to empirical research", [
        ("Your manager says: “Happy employees are more productive.” Turn this opinion into something a researcher "
         "could test. Use the terms construct, variable, operational definition and hypothesis.", [
            ("p", "“Happiness at work” and “productivity” are <b>constructs</b>: ideas we cannot see directly. To study "
                  "them we turn each into a <b>variable</b> with an <b>operational definition</b>, an exact recipe for "
                  "measuring it. Happiness could be a five-item job-satisfaction scale rated 1–5; productivity could be "
                  "the number of customer cases closed per week from company records. The opinion then becomes a "
                  "<b>hypothesis</b>: “Employees with higher job-satisfaction scores close more cases per week.” Now "
                  "anyone can repeat the test and check it. Two choices matter. First, the measures must really match "
                  "the ideas (cases closed may miss quality). Second, the unit of analysis must be consistent: if "
                  "satisfaction is measured per person, productivity must be measured per person too, not per team."),
        ], False),
        ("A study uses one survey, at one point in time, in which employees rate both their leader and their own "
         "performance. Which typical reviewer criticisms would it face?", [
            ("p", "At least three. <b>Common method variance:</b> the same person answers all questions at the same "
                  "time, so a generally positive mood can inflate every rating and create a correlation that is partly "
                  "artificial. <b>Causal direction:</b> with cross-sectional data, good performers may simply like their "
                  "leader more; the data cannot say which came first, so causal language is not allowed. <b>Missing "
                  "controls:</b> experience, team size or job type may drive both ratings. Reviewers would also ask "
                  "whether self-rated performance is a valid measure of real performance. Fixes include measuring the "
                  "outcome from another source (supervisor ratings or company records), collecting variables at "
                  "different times, adding controls, and writing conclusions as associations."),
        ], False),
        ("Explain the difference between theory-testing and theory-building research. Where does each appear in "
         "top journals?", [
            ("p", "They travel in opposite directions. <b>Theory-testing</b> (deductive) research starts from an existing "
                  "theory, derives hypotheses, and checks them against data, usually with quantitative methods. "
                  "<b>Theory-building</b> (inductive) research starts from data, often interviews or cases, and ends with "
                  "new concepts and propositions. Wallace’s wheel of science joins them into a circle: theory gives "
                  "hypotheses, hypotheses guide observation, observations become generalizations, and these feed back "
                  "into theory. In journals, AMR publishes pure theory without data; AMJ publishes both empirical types, "
                  "theory-testing papers that go from theory to data and theory-building papers that go from data to "
                  "theory. A good question to ask of any paper: in which direction is it moving?"),
        ], False),
    ]),
    ("Chapter 2 · Theory development and research design", [
        ("A paper has a long literature review, a box-and-arrow figure and six hypotheses. A reviewer still says "
         "“there is no theory.” How can that be?", [
            ("p", "Sutton and Staw (1995) explain exactly this. References, data, lists of variables, diagrams and "
                  "hypotheses can all <i>support</i> a theory, but none of them <i>is</i> a theory. A figure shows that "
                  "A is linked to B; a hypothesis predicts it. A theory explains <b>why</b>: which mechanism makes A lead "
                  "to B, and under what conditions it stops working. The paper above describes relations without "
                  "giving the logic behind them, so it has the skeleton of a theory but not the heart. In Whetten’s "
                  "terms, it has the “what” and the “how” but not the “why” and the boundaries (who, where, when). To "
                  "fix it, each arrow needs an argument. Weick would add a softer note: theorizing is a process, and "
                  "these pieces can be useful steps toward a real theory."),
        ], False),
        ("What makes a theory “interesting” according to Davis (1971), and why does Tihanyi (2020) warn against "
         "chasing interesting results?", [
            ("p", "Davis argues that theories are remembered not because they are true but because they are "
                  "interesting, and a theory is interesting when it denies something the audience takes for granted: "
                  "“what seems to be X is really non-X.” If it denies nothing, it is obvious; if it denies everything the "
                  "audience believes, it is dismissed as absurd. For example, “more choice makes customers less happy” is "
                  "interesting because it denies a common assumption. Tihanyi worries that the field now rewards "
                  "surprise for its own sake. Researchers may hunt for counter-intuitive findings and neglect questions "
                  "that are less surprising but more <b>important</b> for organizations and society. A strong paper "
                  "should be both interesting and important."),
        ], False),
        ("A student wants to study “AI at work.” Show how to move from this topic to a research design.", [
            ("p", "“AI at work” is a topic, not a question. First narrow it to a question that is neither too broad "
                  "nor too narrow and can be answered with available data: “Does using an AI writing assistant change "
                  "the creativity of marketing employees?” Next decide the purpose. This is explanatory (it asks why or "
                  "whether X affects Y), not exploratory or descriptive. The purpose points to the method: a causal "
                  "question suggests an experiment, for example randomly giving the assistant to half of a team. Then "
                  "define the concepts (what counts as creativity?), choose measures (expert ratings of ideas), decide "
                  "whom to study, and plan analysis and ethics. If the topic were new and poorly understood, interviews "
                  "would come first; if the goal were to describe how many firms use AI, a survey would fit."),
        ], False),
    ]),
    ("Chapter 3 · Surveys, measurement, mediation and moderation", [
        ("<b>Past exam 2025–2026 · Question 1 (exact wording).</b> Introduce that how to use the Baron "
         "&amp; Kenny (1986)’s method to test the mediation effect, and explain the functions of Sobel’s test and "
         "bootstrapping method in the mediation testing.", [
            ("p", "Mediation asks <i>how</i> or <i>why</i> an independent variable X affects a dependent variable Y: a "
                  "mediator Me sits between them (X → Me → Y). Baron and Kenny (1986) test this with three regressions."),
            ("p", "<b>Step 1.</b> Regress Y on X: Y = i₁ + cX + e₁. The total effect c should be significant; otherwise "
                  "there is no relationship to mediate. <b>Step 2.</b> Regress Me on X: Me = i₂ + aX + e₂. The path a "
                  "must be significant, so X really moves the mediator. <b>Step 3.</b> Regress Y on X and Me together: "
                  "Y = i₃ + c′X + bMe + e₃. Two things must hold: (a) Me predicts Y (b is significant), and (b) the "
                  "direct effect of X becomes smaller or less significant than in Step 1 (c′ &lt; c). If c′ becomes "
                  "non-significant, mediation is full; if it only shrinks, mediation is partial. The indirect effect is "
                  "a × b, and in ordinary regression c = c′ + a × b. Important assumptions: Y must not cause Me, and the "
                  "time order should be X → Me → Y. Without a causal argument these are only regressions."),
            ("p", "The three steps show a pattern but do not formally test whether a × b differs from zero. "
                  "<b>Sobel’s test</b> fills that gap: it divides the indirect effect a × b by its standard error and "
                  "asks whether the result is significantly different from zero (like a z-test). It is more accurate "
                  "than the step logic alone, but it assumes that a × b is normally distributed. That assumption often "
                  "fails, so the test has low statistical power and needs large samples (about 1,000 cases for a small "
                  "effect, 100 for a medium effect, and 50 for a large effect)."),
            ("p", "The <b>bootstrapping</b> method (Preacher and Hayes, 2004) is preferred today. It repeatedly draws "
                  "samples with replacement from the data (for example 5,000 times), computes a × b in each sample, and "
                  "builds a confidence interval from that empirical distribution. If the 95% confidence interval does "
                  "not include zero, the indirect effect is significant. Bootstrapping does not need the normality "
                  "assumption, has higher power than Sobel’s test, and is the standard way to report mediation in "
                  "current papers."),
        ], True),
        ("Introduce how to use the Baron and Kenny (1986) method to test the mediation effect, and explain the "
         "functions of Sobel’s test and the bootstrapping method in mediation testing.", [
            ("p", "<i>Exam-style answer with a new example:</i> does ethical leadership (X) raise team performance (Y) "
                  "<i>because</i> it builds trust (M)? A mediator explains how X affects Y. Baron and Kenny use three "
                  "regressions. First, regress performance on leadership; the total effect c must be significant, "
                  "otherwise there is nothing to explain. Second, regress trust on leadership; the effect a must be "
                  "significant. Third, regress performance on leadership and trust together; trust must be significant "
                  "(b), and the effect of leadership must drop (c′ &lt; c). If c′ becomes non-significant, trust carries "
                  "the whole effect (full mediation); if it shrinks but stays significant, the mediation is partial. The "
                  "order must make sense in time, and performance must not be the cause of trust."),
            ("p", "The weakness of the steps is that they never test the indirect effect a × b directly. The <b>Sobel "
                  "test</b> does: it divides a × b by its standard error and checks whether it differs from zero. But "
                  "it assumes a × b is normally distributed, which is usually false, so it has low power and needs large "
                  "samples. The <b>bootstrap</b> fixes this. It resamples the data thousands of times, computes a × b each "
                  "time, and builds a 95% confidence interval from the results; if zero is outside the interval, the "
                  "indirect effect is significant. It needs no normality assumption, has more power, and is today’s "
                  "standard."),
        ], False),
        ("For each case, say whether the third variable is a mediator or a moderator, and why: (a) job stress "
         "between workload and burnout; (b) gender in the link between criticism and depression; (c) industry "
         "growth in the link between R&amp;D spending and firm performance.", [
            ("p", "(a) <b>Mediator.</b> Workload can raise stress, and stress can cause burnout, so stress lies on the "
                  "path and explains <i>how</i> workload leads to burnout. (b) <b>Moderator.</b> Criticism cannot change a "
                  "person’s gender; gender can only change how strongly criticism affects depression, so it answers "
                  "<i>for whom</i>. (c) <b>Moderator.</b> A firm’s R&amp;D spending does not change the growth of its "
                  "industry, but R&amp;D may pay off more in fast-growing industries, so growth answers <i>when</i>. The "
                  "quick test: if X can cause the third variable and the theory says it explains the effect, it is a "
                  "mediator; if it stands outside the X → Y path and changes its strength, it is a moderator. In the "
                  "analysis, (a) needs the indirect effect a × b with a bootstrap interval, while (b) and (c) need an "
                  "X × Z product term, ΔR² and simple slopes."),
        ], False),
        ("A scale has Cronbach’s alpha of .92 but correlates .85 with an intelligence test, although it is meant to "
         "measure customer orientation. What can you say about its reliability and validity?", [
            ("p", "The scale is highly <b>reliable</b>: an alpha of .92 means its items agree strongly with each other, "
                  "so it measures <i>something</i> consistently. But its <b>discriminant validity</b> is doubtful. A "
                  "measure of customer orientation should not correlate so strongly with a measure of a different "
                  "concept like intelligence; a correlation of .85 suggests the items may really capture general mental "
                  "ability, perhaps because they are long and complicated to read. This is the classic case of a "
                  "measure that is consistent but wrong, like a scale that always shows 75 kg for a 70 kg person. Next "
                  "steps: check convergent validity (does it correlate with other customer-orientation measures?), "
                  "check content validity (do the items cover the concept?), simplify the wording, and run a factor "
                  "analysis with both scales to see if they separate."),
        ], False),
        ("A survey of 2,000 people was collected through an online panel that reached only internet users. The "
         "researcher says the large sample makes the results representative. Do you agree?", [
            ("p", "No. Sample size reduces <i>random</i> error, not <i>systematic</i> error. The problem here is the "
                  "<b>sampling frame</b>: people without internet access, often older or poorer, had no chance of being "
                  "selected. A sample can only represent its frame, so 2,000 internet users represent internet users, "
                  "not the whole population. Adding more of the same people would make the estimate more precise but "
                  "not less biased. Self-selection into the panel adds a second bias. Better options: draw a "
                  "probability sample from a full frame, use mixed modes (phone or face-to-face for those offline), "
                  "compare respondents with known population figures, and weight the results. In the report, state "
                  "clearly to whom the results generalize."),
        ], False),
    ]),
    ("Chapter 4 · Structural equation modeling, EFA and CFA", [
        ("<b>Past exam 2025–2026 · Question 2 (exact wording).</b> What are the difference between "
         "exploratory factor analysis (EFA) and confirmatory factor analysis (CFA)?", [
            ("p", "Both EFA and CFA study whether observed items reflect underlying latent factors, but they start from "
                  "opposite positions and answer different questions."),
            ("p", "<b>Exploratory factor analysis (EFA)</b> is used when theory is weak or when the researcher is still "
                  "searching for structure. It “takes what the data give you.” The researcher does not fix in advance "
                  "how many factors there are or which items load on which factor; every item may load on every factor. "
                  "EFA is therefore data-driven. It is useful for developing a new scale or reducing many items to a few "
                  "dimensions. EFA does not provide an overall statistical test of model fit."),
            ("p", "<b>Confirmatory factor analysis (CFA)</b> is used when strong theory or earlier research already "
                  "suggests a structure. The researcher specifies a priori: the number of factors, which items load on "
                  "which factor (other loadings are fixed to zero), and whether the factors are allowed to correlate. "
                  "CFA then tests how well this hypothesized measurement model fits the data, using χ² and fit indices "
                  "such as CFI (good above about .90–.95), RMSEA (good below about .08) and SRMR (good below about .05), "
                  "and it tests each loading with a critical ratio. CFA is theory-driven and is the measurement part of "
                  "SEM."),
            ("p", "In short: EFA discovers a possible structure; CFA tests a stated structure. EFA has no overall fit "
                  "test; CFA does. A sound practice is to run EFA on a pilot sample and then confirm the structure with "
                  "CFA on a new sample. Using the same data both to explore and to confirm is weak evidence."),
        ], True),
        ("What are the differences between exploratory factor analysis (EFA) and confirmatory factor analysis "
         "(CFA)?", [
            ("p", "<i>Think of a new country you visit.</i> EFA is walking around without a map to discover where the "
                  "neighborhoods are; CFA is checking whether the map you brought is correct. In <b>EFA</b> the "
                  "researcher does not fix the number of factors or which item belongs to which factor. Every item may "
                  "load on every factor, and the data reveal a structure. It is used when theory is weak, for example "
                  "when developing a new scale or reducing many items to a few dimensions. It gives no overall test of "
                  "fit."),
            ("p", "In <b>CFA</b> the structure is stated in advance from theory or earlier studies: how many factors, "
                  "which items load on each (all other loadings are fixed to zero), and whether factors correlate. The "
                  "model is then tested with χ² and fit indices (CFI above .90–.95, RMSEA below .08, SRMR below .05), and "
                  "each loading is tested for significance. CFA is the measurement part of SEM. So EFA generates a "
                  "structure and CFA tests one; EFA is data-driven and CFA theory-driven. A sound procedure uses EFA on "
                  "one sample and confirms the structure with CFA on another, because using the same data to discover "
                  "and to confirm proves little."),
        ], False),
        ("A researcher reports: χ²(48) = 135.2, p &lt; .001; CFI = .97; RMSEA = .06; SRMR = .04; N = 650. Should "
         "the model be accepted? Explain.", [
            ("p", "Yes, most likely. The χ² test is significant, which formally says the model-implied covariance "
                  "matrix differs from the data. But χ² grows with sample size, and with 650 cases even tiny, "
                  "unimportant differences become significant. This is why researchers look at fit indices together. "
                  "CFI = .97 is above .95 (great), RMSEA = .06 is below .08 (good), and SRMR = .04 is below .05 (good). "
                  "All three point the same way, so the model fits acceptably and its parameters can be interpreted: "
                  "next, check that loadings are significant (critical ratio above 1.96) and reasonably large. If "
                  "instead CFI were .82 and RMSEA .12, the model should be rejected and no path should be read, however "
                  "many stars the paths show."),
        ], False),
        ("Why must an SEM model be identified, and how do you check it? Use a numerical example.", [
            ("p", "A model is a set of equations, and you cannot solve for more unknowns than you have pieces of "
                  "information. The information is the number of unique variances and covariances, p(p + 1)/2 for p "
                  "observed variables. Take a factor measured by three items: 3 × 4 / 2 = 6 pieces. The model estimates "
                  "three loadings and three error variances, also 6 (after fixing the factor’s scale), so df = 0. The "
                  "model is <b>just-identified</b>: it can be estimated but its fit cannot be tested, because it "
                  "reproduces the data perfectly by construction. With four items there are 10 pieces and 8 parameters, "
                  "so df = 2: <b>over-identified</b>, and fit can be tested. With two items the model is "
                  "<b>under-identified</b> and cannot be estimated. This is why a factor needs at least three indicators "
                  "and why one loading or the factor variance is fixed to 1: a latent variable has no natural unit."),
        ], False),
    ]),
    ("Chapter 5 · Experiments and threats to validity", [
        ("A school tests a new teaching method on its weakest class and finds that test scores rise sharply. Name "
         "the validity threats and design a better study.", [
            ("p", "Several threats explain the rise without the method working. <b>Regression to the mean:</b> the "
                  "class was chosen for very low scores, and extreme scores tend to move toward the average on retest "
                  "anyway. <b>Maturation:</b> students learn over the term regardless. <b>Testing:</b> taking the pretest "
                  "teaches students the format. <b>Hawthorne effect:</b> students and teachers know they are part of a "
                  "trial and try harder. <b>History:</b> something else, such as a new tutoring program, may have started "
                  "at the same time. A better design is a true experiment: take several comparable classes, assign them "
                  "to the new and old method at random, give both groups the same pretest and posttest, and compare the "
                  "change. Because every threat now affects both groups, the difference in change can be attributed to "
                  "the method."),
        ], False),
        ("Explain the difference between natural and naturalistic experiments, and between a true experiment and a "
         "quasi-experiment.", [
            ("p", "A <b>natural experiment</b> happens by itself: a new law, a factory closure or an earthquake changes "
                  "conditions for some people and not others, and the researcher only studies the consequences. A "
                  "<b>naturalistic experiment</b> is set up by the researcher in a real setting, for example sending two "
                  "identical CVs with different names to employers to measure discrimination. One is found; the other "
                  "is made."),
            ("p", "A <b>true experiment</b> assigns units to treatment and control by chance; a "
                  "<b>quasi-experiment</b> compares groups that were not randomly formed, such as two branches where "
                  "management chose which one adopts a new system. Quasi-experiments are common in management because "
                  "random assignment is often impossible, but the researcher must then argue why the groups are "
                  "comparable. DiD and RDD (Chapters 8 and 9) are tools that make such comparisons more convincing."),
        ], False),
        ("Why is internal validity often traded against external validity?", [
            ("p", "Internal validity is about getting the cause right in <i>this</i> study; external validity is about "
                  "whether the result travels to other people and settings. The things that raise internal validity "
                  "often lower external validity. A laboratory gives full control: random assignment, identical "
                  "conditions, no outside events. But participants are often students, tasks are artificial, and people "
                  "know they are observed, so the result may not hold in a real firm. A field experiment in a real "
                  "company is more realistic but harder to control: employees talk to each other, managers interfere, "
                  "people quit. Researchers balance the two by combining a lab study (to establish the cause) with a "
                  "field study or survey (to show it matters in practice), which many top papers do."),
        ], False),
    ]),
    ("Chapter 6 · Longitudinal research and panel data", [
        ("Explain with an example why a cross-sectional regression can give a misleading answer that a fixed-effects "
         "panel model avoids.", [
            ("p", "Suppose we ask whether employee training raises firm profits, using data on 500 firms. In one year, "
                  "firms that train more are more profitable. But well-managed firms may both train more <i>and</i> earn "
                  "more; management quality is hard to measure and is left out, so the training coefficient is too large. "
                  "With panel data we follow each firm over ten years and use <b>firm fixed effects</b>. The question "
                  "becomes: when <i>the same firm</i> increases its training, do <i>its</i> profits rise? Management "
                  "quality, culture or location, as long as they stay stable, are now held constant automatically, even "
                  "without measuring them. Adding <b>year fixed effects</b> also removes shocks that hit all firms, such "
                  "as a recession. The remaining risk is a hidden factor that changes within a firm over time, such as a "
                  "new CEO who raises both training and profits."),
        ], False),
        ("When should you use random effects instead of fixed effects, and how do you decide?", [
            ("p", "The core question is whether the hidden unit traits are related to the predictors. If you study "
                  "countries and believe their culture or institutions affect both trade and GDP, the traits are related "
                  "to X, and only fixed effects give unbiased estimates. Random effects assume no such relation. When "
                  "that is true, RE is more efficient and has a practical advantage: it can estimate the effect of "
                  "time-invariant variables like gender or region, which fixed effects absorb. To decide, run both and "
                  "use the <b>Hausman test</b>. Its null hypothesis is that the two give similar coefficients (RE is "
                  "consistent); p &lt; .05 means they differ systematically, so use FE. Two more checks complete the "
                  "picture: the Breusch–Pagan LM test (is there a panel effect at all, or is pooled OLS fine?) and a "
                  "joint test of year dummies (are time effects needed?)."),
        ], False),
        ("In a fixed-effects regression of log GDP per capita on log trade, the trade coefficient is 0.36, the "
         "within R² is 0.63 and rho is 0.99. Interpret these three numbers.", [
            ("p", "<b>0.36:</b> because both variables are logged, the coefficient is an elasticity. Within a given "
                  "country, a 1% increase in trade over time is associated with about a 0.36% increase in GDP per "
                  "capita. It is a within-country statement, not a comparison between rich and poor countries. "
                  "<b>Within R² = 0.63:</b> the model explains 63% of the year-to-year variation inside countries, which "
                  "is the relevant R² for fixed effects. <b>rho = 0.99:</b> 99% of the unexplained variance comes from "
                  "permanent differences between countries rather than from year-to-year noise. This is why the country "
                  "fixed effects matter so much here: countries differ hugely in their levels of GDP, and ignoring that "
                  "would mix those level differences into the trade coefficient."),
        ], False),
    ]),
    ("Chapter 7 · Endogeneity and instrumental variables", [
        ("Firms with female CEOs show higher sustainability scores. Give one example of each source of endogeneity "
         "that could explain this result.", [
            ("p", "<b>Omitted variable:</b> progressive boards may both appoint female CEOs and invest in "
                  "sustainability; board values are unmeasured, so the CEO coefficient absorbs their effect. "
                  "<b>Simultaneity (reverse causality):</b> firms that already have strong sustainability records may "
                  "attract or choose female candidates, so the outcome influences the predictor. <b>Measurement "
                  "error:</b> sustainability scores from rating agencies are noisy proxies, and if a predictor such as "
                  "“female leadership” is measured roughly (only the CEO, not the top team), its coefficient is biased "
                  "toward zero. Each story needs its own remedy: fixed effects for stable board traits, lagged or "
                  "timed designs for reverse causality, better measures for error, or an instrument or a quasi-"
                  "experiment if one is available."),
        ], False),
        ("What makes a good instrument? Evaluate two candidate instruments for the effect of a CEO’s MBA degree on "
         "firm innovation: (a) the firm’s past innovation; (b) whether a top business school opened near the CEO’s "
         "hometown when the CEO was young.", [
            ("p", "A valid instrument must be <b>relevant</b> (it moves X; check with a first-stage F-statistic) and "
                  "satisfy the <b>exclusion restriction</b> (it affects Y only through X; this cannot be tested and must "
                  "be argued). (a) <b>Past innovation fails.</b> It is related to current innovation directly, through "
                  "firm capabilities, so it violates exclusion. Lagged variables are tempting but usually weak "
                  "instruments when the hidden problem persists. (b) <b>Nearby business school is more promising.</b> "
                  "It plausibly raises the chance of getting an MBA (relevance), and a school opening decades ago near "
                  "someone’s hometown should not affect today’s firm innovation except through education (exclusion). "
                  "Doubts remain, for example if such regions also produce more innovative people in general, so the "
                  "argument must be defended. This is the same logic as Bennedsen et al. using the gender of the "
                  "first-born child."),
        ], False),
        ("Explain two-stage least squares in plain words, and say why IV estimates are often less precise than "
         "OLS.", [
            ("p", "Think of X as having a “clean” part and a “dirty” part. The dirty part is correlated with the error "
                  "(for example, ability hidden in CEO pay). In the <b>first stage</b>, we regress X on the instrument "
                  "and controls and keep only the predicted X̂, the part of X explained by the instrument, which is "
                  "clean by assumption. In the <b>second stage</b>, we regress Y on X̂ and the controls; the coefficient "
                  "is the IV estimate. Statistical software does both stages together because doing them by hand gives "
                  "wrong standard errors. IV uses only the slice of variation in X that the instrument creates, which is "
                  "usually much smaller than all the variation OLS uses. Less information means larger standard "
                  "errors. A weak instrument makes this much worse and can also bias the estimate, so the first-stage "
                  "strength always has to be reported."),
        ], False),
    ]),
    ("Chapter 8 · Difference-in-differences", [
        ("In 2018 some cities banned plastic bags and others did not. Plastic waste fell by 30 tons in banned cities "
         "and by 10 tons in other cities. Estimate the effect and explain each step.", [
            ("p", "The DiD estimate is (change in treated) − (change in control) = (−30) − (−10) = <b>−20 tons</b>. "
                  "The first difference, −30, mixes the ban with everything else that happened after 2018, such as "
                  "national campaigns. The control cities show that waste would have fallen by about 10 tons anyway. "
                  "Subtracting it isolates the 20 tons that fell only in banned cities after the ban. The level of waste "
                  "does not need to be equal in the two groups; big cities can produce more waste. What is needed is "
                  "<b>parallel trends</b>: without the ban, both groups would have changed by the same amount. To support "
                  "this, plot waste for both groups for several years before 2018 and check that the lines move "
                  "together. In a regression, the −20 is the coefficient of Treated × After."),
        ], False),
        ("How do you check the parallel-trends assumption, and what do you conclude if the leads in an event-study "
         "plot are significant?", [
            ("p", "Parallel trends concern what would have happened after treatment without it, which we never "
                  "observe, so the assumption cannot be proven. We can only check its plausibility before treatment. "
                  "Three common checks: plot the average outcome of both groups by year and see whether the lines move "
                  "together before the event; regress the outcome on group-by-year interactions in the pre-period and "
                  "test whether they are zero; and estimate an event-study model with leads (years before treatment) "
                  "and lags (years after)."),
            ("p", "If the leads are significant, the treated group was already moving differently before treatment. "
                  "Then the post-treatment difference may simply continue an existing trend, and the DiD estimate is not "
                  "credible as a causal effect. Honest options are to report the problem, look for a better control "
                  "group, add group-specific trends with care, or choose another design."),
        ], False),
        ("Stata reports a DiD coefficient of 1,164 with p = .059 and a 95% CI from −43 to 2,372. Write two "
         "sentences for a Results section and explain why “marginally significant” is a risky phrase.", [
            ("p", "“The difference-in-differences estimate of the policy’s effect on GDP per capita is positive "
                  "(b = 1,164, SE = 610) but not statistically significant at the 5% level (p = .059; 95% CI [−43, "
                  "2,372]). We therefore cannot conclude that the policy increased GDP per capita.”"),
            ("p", "Calling p = .059 “marginally significant” invites the reader to treat it as an effect. The interval "
                  "includes zero, so the data are consistent with no effect, as well as with a large one. The honest "
                  "message is uncertainty. You may mention the direction and that more data might clarify it, but the "
                  "hypothesis is not supported."),
        ], False),
    ]),
    ("Chapter 9 · Regression discontinuity design", [
        ("Students with an entrance score of 80 or more receive a scholarship. Explain how RDD would estimate the "
         "scholarship’s effect on graduation, and what could go wrong.", [
            ("p", "The <b>running variable</b> is the entrance score and the <b>cutoff</b> is 80. A student with 80.5 "
                  "and one with 79.5 are almost identical in ability and motivation; only one gets the scholarship. "
                  "Comparing graduation rates just above and just below 80 therefore estimates the effect of the "
                  "scholarship, almost as if it had been assigned by lottery. If some eligible students refuse the "
                  "scholarship, the design is <b>fuzzy</b>, and the estimate applies to students who take it because "
                  "they crossed 80."),
            ("p", "Things that can go wrong: <b>manipulation</b>, if teachers round scores of 79 up to 80 (a density "
                  "test would show too many students just above 80); <b>other rules at the same cutoff</b>, such as "
                  "admission to an honors program, which would mix two treatments; and <b>external validity</b>, since "
                  "the effect is for students near 80 and may differ for a student with a score of 60 or 95."),
        ], False),
        ("Why is RDD often considered closer to a randomized experiment than IV or DiD?", [
            ("p", "Near the cutoff, treatment is decided by a tiny difference in the running variable that units cannot "
                  "precisely control, so treated and untreated units are similar in everything else, like a local "
                  "lottery. The key assumption can also be checked with data: a density test shows whether units bunch "
                  "just above the cutoff, and covariate balance tests show whether units on both sides look alike "
                  "before treatment. IV relies on an exclusion restriction that cannot be tested at all, and DiD relies "
                  "on parallel trends that can only be checked indirectly. The price of RDD is that its answer is local, "
                  "and it needs many observations close to the cutoff. Flammer’s close shareholder votes are a good "
                  "example: a proposal that passes with 50.1% versus fails with 49.9% is nearly a coin flip."),
        ], False),
        ("You run <i>rdrobust</i> and get an estimate of 0.119, robust p = .009, 95% CI [0.029, 0.209]. How do you "
         "report it, and which robustness checks should follow?", [
            ("p", "Report the bias-corrected estimate with the robust inference: “Passing a long-term compensation "
                  "proposal leads to a 0.119 increase in abnormal returns on the vote day (robust p = .009, 95% CI "
                  "[0.029, 0.209]).” The interval excludes zero, so the jump at the cutoff is significant. Add an RD "
                  "plot that shows binned averages on both sides with a visible jump."),
            ("p", "Robustness checks: repeat the estimate with half and double the bandwidth, use a local quadratic "
                  "instead of a linear fit, run placebo tests at fake cutoffs (such as 40% or 60%, where nothing should "
                  "happen), report the density test and covariate balance, and discuss how firms near the cutoff "
                  "compare with the rest of the sample."),
        ], False),
    ]),
    ("Chapter 10 · Event studies", [
        ("On the day a firm announces a data breach its stock falls 4%, while the market falls 1%. The firm’s "
         "estimated market model is R = 0.0002 + 1.5 × R<sub>m</sub>. Compute the abnormal return and explain the "
         "logic.", [
            ("p", "The <b>expected (normal) return</b> on that day is 0.0002 + 1.5 × (−0.01) ≈ −1.48%. The stock "
                  "normally moves 1.5 times as much as the market, so a 1% market fall predicts about a 1.5% fall for "
                  "this firm. The <b>abnormal return</b> is actual minus expected: −4% − (−1.48%) ≈ <b>−2.5%</b>. This "
                  "is the part of the drop that the market did not cause and that we attribute to the breach news. "
                  "The market model was estimated in an earlier estimation window, before any news, so the news does "
                  "not contaminate the estimate of normal behavior. For a whole sample of breach announcements, we "
                  "average the abnormal returns across firms, add them up over the event window (for example days "
                  "−1 to +1) to get the CAR, and test whether the average CAR differs from zero."),
        ], False),
        ("Why does the event study depend on the efficient market hypothesis, and what happens to the study if the "
         "news leaked a week before the announcement?", [
            ("p", "The method assumes the <b>semi-strong form</b> of market efficiency: prices quickly reflect all "
                  "public information. Only then does the price change in a short window around the announcement "
                  "measure the value investors place on the news. If markets reacted slowly, the effect would spread "
                  "over weeks and be mixed with other news."),
            ("p", "A <b>leak</b> breaks the timing. Investors trade on the information before the official date, so "
                  "part or all of the reaction happens before the event window. The measured abnormal return on day 0 "
                  "is then too small, and the study underestimates the effect. Remedies: search news archives for the "
                  "first public mention, widen the window to include earlier days, or drop events with known rumors."),
        ], False),
        ("A researcher uses a 60-day event window to study the effect of CSR awards on stock prices. What are the "
         "risks, and what would you recommend?", [
            ("p", "A long window invites <b>confounding events</b>: within 60 days most firms release earnings, "
                  "announce deals or face other news, and all of it ends up in the CAR. The longer the window, the "
                  "noisier the abnormal returns and the weaker the test. It is also hard to justify why investors "
                  "would need 60 days to react to an award if markets are efficient. McWilliams and Siegel (1997) list "
                  "long and unjustified windows among the most common problems in management event studies."),
            ("p", "Recommendations: use a short window such as (−1, +1) with daily data; justify it; screen out firms "
                  "with other major news in the window; check robustness with a few alternative windows; watch for "
                  "outliers; and explain theoretically why a CSR award should change expected future cash flows."),
        ], False),
    ]),
    ("Chapter 11 · Qualitative research and grounded theory", [
        ("A researcher plans to interview exactly 30 managers, code the interviews with a framework from the "
         "literature, and call the result grounded theory. What is wrong with this plan?", [
            ("p", "Almost everything that makes grounded theory distinctive is missing. First, the sample size should "
                  "not be fixed in advance: interviewing continues until <b>theoretical saturation</b>, when new "
                  "interviews stop adding new insights. Second, cases should be chosen by <b>theoretical sampling</b>, "
                  "each new interview selected to develop the categories that are emerging, which means data collection "
                  "and analysis must alternate rather than happen one after the other. Third, coding with a preset "
                  "framework forces the data into existing categories; grounded theory builds categories from the data "
                  "through open, axial and selective coding with <b>constant comparison</b>. A better label for the plan "
                  "would be “qualitative content analysis.” To make it grounded theory, start coding after the first "
                  "interviews, write memos, and let the emerging ideas decide whom to talk to next."),
        ], False),
        ("Walk through open, axial and selective coding using an example of employees who stay in a job they "
         "dislike.", [
            ("p", "<b>Open coding</b> breaks the interviews into small labeled pieces: “afraid to lose pension,” “my "
                  "friends are here,” “no jobs in my city,” “boss promised promotion.” Similar codes are grouped into "
                  "categories, such as <i>financial ties</i>, <i>social ties</i> and <i>lack of options</i>. "
                  "<b>Axial coding</b> links the categories around a central one: for example, staying is caused by lack "
                  "of options, happens in a context of family duties, and has consequences like low engagement. "
                  "<b>Selective coding</b> picks the core category, say “feeling trapped,” and writes the storyline that "
                  "integrates all others: how employees become trapped, how they cope and what it costs. Memos written "
                  "along the way record why codes were merged or linked, which makes the path from quotes to theory "
                  "traceable."),
        ], False),
        ("When should a researcher choose qualitative rather than quantitative methods? Give two examples.", [
            ("p", "Choose qualitative methods when the question is <i>how</i> or <i>why</i>, the phenomenon is new or "
                  "poorly understood, and you do not yet know which variables matter, so you cannot write a good "
                  "questionnaire. Choose quantitative methods when the concepts are clear and the question is how much, "
                  "how often, or whether X is related to Y in a population."),
            ("p", "Example 1: how remote workers build trust with colleagues they have never met. This is a process "
                  "question in a new setting, so interviews or observation fit. Example 2: whether remote work is "
                  "associated with lower turnover across 5,000 firms. This needs measured variables and statistics. "
                  "Often the two follow each other: the first study discovers the concepts, the second tests them."),
        ], False),
    ]),
    ("Chapter 12 · Case study research", [
        ("A researcher studies one famous firm and concludes that its strategy will work for all firms. Explain the "
         "difference between statistical and analytic generalization.", [
            ("p", "A case study cannot support <b>statistical generalization</b>, which means estimating how common "
                  "something is in a population from a random sample. One firm, chosen because it is famous, is not a "
                  "sample of anything. Case studies support <b>analytic generalization</b>: the case is used to test, "
                  "refine or build a theory, and it is the theory, not the numbers, that is generalized. So the "
                  "researcher should not say “this strategy works for all firms,” but rather “this case shows the "
                  "mechanism through which the strategy can work, and the conditions it needs.” Other cases can then "
                  "test whether the mechanism appears elsewhere. If the firm is an extreme success, that is a reason to "
                  "study it as a revelatory or extreme case, but also a warning: what explains extreme success may be "
                  "rare."),
        ], False),
        ("You will study why some hospitals adopt a new digital system faster than others. Design a case study.", [
            ("p", "<b>Question:</b> how and why do hospitals differ in the speed of adoption (a how/why question about "
                  "a current process, so a case study fits). <b>Unit of analysis:</b> the hospital’s adoption process. "
                  "<b>Case selection:</b> purposive, multiple cases with replication logic: two fast and two slow "
                  "adopters of similar size (theoretical replication, contrasting results for predicted reasons). "
                  "<b>Evidence:</b> interviews with doctors, IT staff and managers; meeting minutes and project "
                  "documents; usage data; observation of training sessions, so that sources can be triangulated. "
                  "<b>Quality:</b> a case study protocol and database (reliability), a chain of evidence and informant "
                  "review (construct validity), pattern matching against rival explanations such as budget size "
                  "(internal validity). <b>Analysis:</b> write up each case, then compare across cases."),
        ], False),
        ("Compare the case study approaches of Yin, Eisenhardt and Stake.", [
            ("p", "<b>Yin</b> treats the case study almost like an experiment in the field: a structured protocol, "
                  "propositions stated in advance, explicit tests of construct validity, internal validity, external "
                  "validity and reliability, and replication logic across cases. <b>Eisenhardt</b> uses cases to build "
                  "new theory inductively: she analyzes each case in depth, then compares cases to find patterns, and "
                  "ends with testable propositions; multiple cases (often four to ten) are typical. <b>Stake</b> is the "
                  "most interpretive: the aim is to understand the case itself. He distinguishes intrinsic cases "
                  "(interesting in themselves), instrumental cases (used to understand a broader issue) and collective "
                  "cases (several cases together). In short, Yin tests and explains, Eisenhardt builds theory, and Stake "
                  "understands."),
        ], False),
    ]),
    ("Chapter 13 · LLM-based research methods", [
        ("You want to use an LLM to classify 20,000 employee comments as “complaint about pay,” “complaint about "
         "managers,” or “other.” Describe a rigorous workflow.", [
            ("p", "First define the categories precisely, with examples and edge cases (is “my bonus was cut by my "
                  "manager” about pay or managers?), and add an “uncertain” option. Write a prompt with the role and "
                  "task, the definitions, a few labeled examples (few-shot), the comment, and a fixed output format: one "
                  "label plus a one-sentence reason quoting the text. Then <b>pilot</b>: two humans code 300 comments, "
                  "the LLM codes the same ones, and you compare agreement. Revise the definitions where they disagree, "
                  "then <b>freeze</b> the prompt, record the model version and date, and set a low temperature. Run the "
                  "full sample, re-run a subset to check stability, and spot-check results by hand. In the paper, "
                  "report the model and version, full prompt, agreement statistics and the share of human review."),
        ], False),
        ("Compare dictionary methods with direct LLM coding of text. When would you still choose a dictionary?", [
            ("p", "A <b>dictionary</b> counts words from a fixed list, such as “risk,” “uncertain” and “threat.” It is "
                  "transparent, cheap and perfectly reproducible, but it misses meaning: it cannot handle negation "
                  "(“no risk at all”), irony or context. An <b>LLM</b> reads the whole sentence and captures meaning, "
                  "needs no training data, and the coding scheme can be changed easily. But its outputs vary with "
                  "wording and model version, it costs more at large scale, and it can invent reasons."),
            ("p", "A dictionary is still a good choice when the concept is expressed in clear, standard words (for "
                  "example, counting mentions of specific regulations in annual reports), when full transparency and "
                  "exact replication matter most, or when the corpus is huge and budget is limited. A common compromise "
                  "is to let an LLM label a sample and then train a small model on those labels (distillation)."),
        ], False),
        ("Can an LLM replace survey respondents or prove causal effects? Explain the limits.", [
            ("p", "No to both. LLMs can generate “synthetic respondents” that answer like a type of person, which is "
                  "useful for testing questionnaire wording or generating ideas. But their answers reflect patterns in "
                  "training data, not the attitudes of a real population, and they may carry biases from that data. "
                  "They never replace sampling real people. On causality, an LLM is a measurement tool: it can turn "
                  "text into variables, such as the tone of CEO letters. Whether that tone causes anything still "
                  "requires a causal design like an experiment, DiD or IV. Finally, responsibility stays with the "
                  "researcher. An AI tool cannot be an author, every claim must be traced back to real sources, and "
                  "privacy rules apply when interview data are sent to a model."),
        ], False),
    ]),
]


from qa_more import MORE_QA  # noqa: E402

for _i, (_title, _items) in enumerate(QA):
    _items.extend(MORE_QA.get(_i, []))

# Shorter wording used only in the one-page list of questions; keys are "section.question" (section 0 = Chapter R).
QA_LIST_SHORT = {
    "0.2": "Why is a main effect in an interaction model not “the effect of X for everyone”? Show with numbers.",
    "0.3": "Write the Results section for the ESG and geopolitical tension paper (H1–H3, synthetic practice table).",
    "0.4": "Write the Results section for “ESG as a nonmarket strategy to cope with geopolitical tension” (H1–H3, "
           "Refinitiv Eikon data).",
    "0.6": "b = −0.18, SE = 0.11 (CSR → turnover): compute t and the 95% CI, judge the hypothesis, explain what p "
           "does and does not tell us.",
    "0.7": "Explain R², adjusted R², ΔR² and the F-test; interpret a block that adds ΔR² = 0.01 (n.s.).",
    "1.5": "Overtime → fatigue → turnover intention, stronger with young children, controls age and pay: name each "
           "variable’s role and measurement type.",
    "3.1": "Baron &amp; Kenny (1986) mediation test, and the functions of Sobel’s test and bootstrapping.",
    "3.2": "Baron and Kenny mediation test; functions of Sobel’s test and bootstrapping (reworded practice version).",
    "3.3": "Mediator or moderator? Job stress (workload → burnout), gender (criticism → depression), industry growth "
           "(R&amp;D → performance).",
    "3.4": "Alpha = .92 but the scale correlates .85 with an intelligence test: what about reliability and validity?",
    "3.5": "Is a 2,000-person online panel of internet users representative because it is large?",
    "3.6": "Test and interpret moderation: supervisor support × workload on nurses’ burnout (output table).",
    "3.9": "180 of 1,000 employees replied: is the survey necessarily biased? Response rate and nonresponse bias.",
    "4.1": "What are the differences between exploratory factor analysis (EFA) and confirmatory factor analysis "
           "(CFA)?",
    "4.6": "Loadings .72, .68, .81: compute CR and AVE and judge convergent and discriminant validity.",
    "4.7": "Full vs partial mediation SEM, χ²(52) = 148.6 vs χ²(51) = 139.1: which model? Nested comparison and "
           "alternatives.",
    "5.6": "Randomized flexible-working teams in one office: contamination and attrition threats, and their "
           "direction.",
    "6.3": "FE output: trade coefficient 0.36, within R² 0.63, rho 0.99. Interpret the three numbers.",
    "6.5": "Entity vs time fixed effects; trade coefficient 0.36 → 0.24 with year dummies, testparm p &lt; .001.",
    "6.6": "Panel diagnostics: modified Wald, Wooldridge and Pesaran CD results. What does each check and what to "
           "do?",
    "7.2": "What makes a good instrument? Judge two instruments for a CEO’s MBA and innovation.",
    "7.4": "Advertising → sales growth with manager quality omitted: direction of the omitted-variable bias.",
    "7.6": "IV diagnostics: first-stage F = 4.2, Durbin–Wu–Hausman p = .01, Hansen J p = .03. Trust the estimate?",
    "8.1": "Plastic-bag bans: waste −30 tons (banned) vs −10 tons (others). Estimate the DiD effect step by step.",
    "8.3": "DiD = 1,164, p = .059, CI −43 to 2,372: write the result and explain why “marginally significant” is "
           "risky.",
    "8.5": "Staggered open-banking rules: set up a dynamic DiD and interpret leads ≈ 0 and lags rising 0.5 → 2.1.",
    "9.5": "Grant RDD at score 70: density test p = .02 and firm age jumps at the cutoff. What do you conclude?",
    "10.1": "Data breach: stock −4%, market −1%, R = 0.0002 + 1.5 Rm. Compute the abnormal return.",
    "10.5": "Product recalls: AAR on days −1, 0, +1 and CAAR(−1, +1) = −2.1%. Explain AR, AAR, CAR, CAAR and "
            "interpret.",
    "10.6": "Design an event study of sudden CEO resignations with the seven steps.",
    "11.1": "30 managers, a coding framework from the literature, called grounded theory: what is wrong?",
    "12.6": "One firm, three CEO interviews: evaluate the evidence; use the six sources and three principles of "
            "data collection.",
}
