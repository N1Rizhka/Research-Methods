ch7 = {
    "title": "Chapter 7 · Endogeneity and instrumental variables (IV / 2SLS)",
    "topics": "Session 7 · what endogeneity is, omitted variables, simultaneity (reverse causality), measurement "
              "error, selection, ways to address endogeneity, relevance and exclusion, two-stage least squares, "
              "weak instruments, finding instruments, Bennedsen et al. (2007), lagged instruments, panel methods",
    "blocks": [
        ("p",
         "Suppose you find that larger firms pay their CEOs more. There are two possible stories. In the first, "
         "large firms are harder to manage, so they need and pay for more skilled managers. In the second, "
         "skilled managers both make their firms grow and earn more, so size itself does not cause pay. A "
         "regression of pay on firm size cannot tell these stories apart if managerial skill is not measured. "
         "This chapter explains why such problems arise and how instrumental variables try to solve them."),
        ("h2", "What endogeneity is"),
        ("p",
         "In a regression y = β<sub>0</sub> + β<sub>1</sub>x<sub>1</sub> + … + β<sub>k</sub>x<sub>k</sub> + u, "
         "the <b>error term</b> u contains everything that affects y but is not in the model. Ordinary least "
         "squares (OLS) gives correct estimates only if the explanatory variables are uncorrelated with this "
         "error term. <b>Endogeneity</b> means, loosely, that an explanatory variable is correlated with the "
         "error term. A variable with this problem is called <b>endogenous</b>; a variable without it is "
         "called <b>exogenous</b>."),
        ("p",
         "Endogeneity is serious because it makes the parameter estimates <b>biased</b> and "
         "<b>inconsistent</b>. Biased means that on average the estimate is not equal to the true value. "
         "Inconsistent means that the estimate does not move toward the true value even when the sample "
         "becomes very large; more data does not help. As a result, reliable inference (t-tests, p-values, "
         "causal claims) becomes virtually impossible. The first step in addressing endogeneity is therefore "
         "always to state <i>which</i> variables are endogenous and <i>why</i>. Without a clear story, no "
         "method can be chosen."),
        ("h2", "Source 1: omitted variables"),
        ("p",
         "An <b>omitted variable</b> is a variable that should be among the explanatory variables but, for "
         "various reasons, is not. Often it cannot be observed or quantified. For example, executive "
         "compensation may depend on the executive’s ability, which is very hard to measure. Suppose the true "
         "relation is y = β<sub>0</sub> + β<sub>1</sub>x<sub>1</sub> + … + β<sub>k</sub>x<sub>k</sub> + γω + u, "
         "where ω is the unobservable variable and γ its coefficient. Because ω is not available, we can only "
         "estimate y = β<sub>0</sub> + β<sub>1</sub>x<sub>1</sub> + … + β<sub>k</sub>x<sub>k</sub> + v, where "
         "v = γω + u is a <b>composite error term</b>. The omitted variable has moved into the error."),
        ("p",
         "If ω is correlated with any of the x’s, then the composite error v is correlated with that x, and "
         "OLS is inconsistent. For a single variable x<sub>j</sub> (assuming, as management research usually "
         "does, that the other regressors are partially uncorrelated with ω), the estimate converges to "
         "plim β̂<sub>j</sub> = β<sub>j</sub> + γ·cov(x<sub>j</sub>, ω) / var(x<sub>j</sub>). The second term "
         "is the bias. It is read like this. If cov(x<sub>j</sub>, ω) = 0, there is no bias and OLS is "
         "consistent. If the covariance is not zero, OLS is inconsistent. If γ and cov(x<sub>j</sub>, ω) / "
         "var(x<sub>j</sub>) have the <b>same sign</b>, the bias is <b>positive</b> (the estimate is too "
         "large); if they have <b>different signs</b>, the bias is <b>negative</b> (the estimate is too "
         "small)."),
        ("p",
         "Return to the CEO pay example. Firm size is a known determinant of CEO compensation (Core, Guay and "
         "Larcker, 2008), and one explanation is that large firms are more difficult to manage and therefore "
         "require more skilled managers (Gabaix and Landier, 2008). But managerial ability is unobservable, so "
         "it sits in the error term, and it is correlated with firm size. Firm size is therefore endogenous. "
         "If ability raises pay (γ &gt; 0) and is higher in large firms (positive covariance), the size "
         "coefficient is biased upward: part of what looks like a size effect is really an ability effect."),
        ("h2", "Source 2: simultaneity (reverse causality)"),
        ("p",
         "<b>Simultaneity</b> bias occurs when y and one or more of the x’s are determined at the same time, "
         "in equilibrium, so that x affects y and y also affects x. This is also called <b>reverse "
         "causality</b>. An example is the relation between antitakeover provisions (rules that make it harder "
         "for outsiders to buy the firm) and firm value. One story is that antitakeover provisions lead to a "
         "loss in firm value because they protect weak managers. The opposite story is that managers of "
         "low-value firms adopt antitakeover provisions in order to entrench themselves. A negative "
         "correlation fits both stories, and OLS cannot separate them."),
        ("p",
         "Formally, suppose y = βx + u and x = αy + v, where u and v are uncorrelated. The OLS estimate is "
         "β̂ = cov(x, y) / var(x) = β + cov(x, u) / var(x). Because x depends on y, and y depends on u, x is "
         "correlated with u. Solving the two equations gives cov(x, u) / var(x) = α(1 − αβ)var(u) / "
         "[α²var(u) + var(v)]. This term is zero only if α = 0, that is, only if y has no effect on x. "
         "Whenever reverse causality exists, the OLS estimate is biased."),
        ("h2", "Source 3: measurement error"),
        ("p",
         "Most empirical studies in management use <b>proxies</b>: observable measures that stand in for "
         "variables that are unobservable or hard to quantify. Any difference between the true variable and "
         "its proxy is <b>measurement error</b>. It arises because data are recorded incorrectly, or because "
         "the proxy is conceptually different from the true concept. Measurement error becomes part of the "
         "regression error, and its effect depends on whether it is in the dependent or the independent "
         "variable."),
        ("p",
         "<b>Error in the dependent variable.</b> In capital structure research, the key variable should be "
         "the <i>market</i> leverage ratio (Fischer, Heinkel and Zechner, 1989): the market value of debt "
         "divided by the market value of the firm (debt plus equity). But the market value of debt is hard to "
         "measure, because most debt is held privately by banks and other financial institutions, and most "
         "public debt is traded infrequently. Researchers therefore use the <i>book</i> value of debt as a "
         "proxy, which creates a wedge between the measure and the true economic quantity. Executive pay is a "
         "second example: stock options often vest over time and are valued only approximately, for example "
         "with the Black–Scholes formula (Core, Guay and Larcker, 2008). Formally, if y* is the true variable "
         "and y = y* + w is the proxy, the estimable model has the composite error v = w + u. If w is "
         "unrelated to the x’s, OLS stays consistent but less precise (larger standard errors). If w is "
         "related to the x’s, the problem is the same as an omitted variable and OLS is inconsistent."),
        ("p",
         "<b>Error in an independent variable.</b> Now the true regressor x<sub>k</sub>* is unobservable and "
         "we use x<sub>k</sub> = x<sub>k</sub>* + w. The estimable model has the composite error "
         "v = u − β<sub>k</sub>w, and the error variance changes from σ<sub>u</sub>² to σ<sub>u</sub>² + "
         "β<sub>k</sub>²σ<sub>w</sub>² − 2β<sub>k</sub>σ<sub>uw</sub>. More importantly, the observed "
         "x<sub>k</sub> contains w, and w is also in the error, so x<sub>k</sub> is correlated with the error. "
         "In the standard textbook case (random, “classical” measurement error), this pushes the coefficient "
         "toward zero; this is called <b>attenuation bias</b>. A study that measures a key variable badly may "
         "therefore find a weak or non-significant effect even when the true effect is strong."),
        ("h2", "A related source: selection"),
        ("p",
         "Many textbooks add <b>selection</b> as a fourth source. Selection bias arises when units choose "
         "their own treatment, or when the sample includes only certain units, for reasons related to the "
         "outcome. For example, firms that choose to adopt a new strategy may be the firms that expected to "
         "gain from it, and a study of only surviving firms ignores firms that failed. Selection is best "
         "understood as a special case of an omitted variable: the hidden reason for the choice sits in the "
         "error term and is correlated with the choice. The family-firm example later in this chapter is a "
         "selection problem of exactly this kind."),
        ("h2", "Ways to address endogeneity"),
        ("p",
         "There are two families of solutions. The first relies on a clear source of <b>exogenous "
         "variation</b>, that is, a change in x that happens for reasons unrelated to the error term. This "
         "family includes instrumental variables (this chapter), the difference-in-differences estimator "
         "(Chapter 8) and the regression discontinuity design (Chapter 9). The second family relies more "
         "heavily on <b>modeling assumptions</b>: panel data methods such as fixed and random effects, "
         "matching methods, and measurement error methods."),
        ("h2", "Instrumental variables: the idea"),
        ("p",
         "Take the model y = β<sub>0</sub> + β<sub>1</sub>x<sub>1</sub> + … + β<sub>k</sub>x<sub>k</sub> + u "
         "and suppose that only one regressor, x<sub>k</sub>, is correlated with u. Then only the estimate of "
         "β<sub>k</sub> is biased. The idea of an <b>instrumental variable</b> (an <b>instrument</b>, z) is to "
         "find a variable that moves x<sub>k</sub> but has nothing to do with u. If we use only the part of "
         "x<sub>k</sub> that is driven by z, that part is “clean”, and its relation with y reveals the causal "
         "effect β<sub>k</sub>. An instrument must satisfy two conditions."),
        ("p",
         "The <b>relevance condition</b> requires that the partial correlation between the instrument and the "
         "endogenous variable is not zero. In practice we estimate the <b>first-stage regression</b> "
         "x<sub>k</sub> = α<sub>0</sub> + α<sub>1</sub>x<sub>1</sub> + … + α<sub>k−1</sub>x<sub>k−1</sub> + γz "
         "+ v, and relevance requires γ ≠ 0. “Partial” means after controlling for the other explanatory "
         "variables. Relevance can be tested with the first-stage F-statistic."),
        ("p",
         "The <b>exclusion condition</b> requires cov(z, u) = 0. In words, the only way the instrument "
         "influences the outcome y is through its effect on the endogenous variable x<sub>k</sub>. It must "
         "not affect y directly, and it must not be correlated with the hidden factors in the error. "
         "Exclusion <i>cannot</i> be tested with the data, because u is not observed. It must be argued from "
         "economic theory and knowledge of the institutional setting. In a paper, this argument is usually "
         "the part readers and reviewers examine most closely."),
        ("p",
         "There is nothing that restricts the number of instruments to one, and nothing that restricts the "
         "number of endogenous variables to one. From an asymptotic (very large sample) efficiency "
         "perspective, more instruments are better. From a finite (real) sample perspective, more instruments "
         "are not necessarily better and can even make the bias inherent in 2SLS worse. A few strong, "
         "well-argued instruments are preferable to many weak ones."),
        ("figure", ("c7_iv", 150, "Figure 7.1 · The logic of an instrument, using the family-firm example discussed later in this chapter. Z must move X (relevance) and may affect Y only through X (exclusion), so the part of X driven by Z is free of the unobserved U.")),
        ("h2", "Two-stage least squares (2SLS)"),
        ("p",
         "The standard IV estimator is <b>two-stage least squares</b>. In the <b>first stage</b>, regress the "
         "endogenous variable x<sub>k</sub> on all exogenous variables, meaning the controls x<sub>1</sub>, …, "
         "x<sub>k−1</sub> and the instruments z<sub>1</sub>, …, z<sub>m</sub>, and save the predicted values "
         "x̂<sub>k</sub>. This step is there to split x<sub>k</sub> into a clean part (x̂<sub>k</sub>, which "
         "depends only on exogenous variables) and a contaminated part (the residual, which carries the "
         "correlation with u). In the <b>second stage</b>, replace x<sub>k</sub> with x̂<sub>k</sub> and "
         "regress the outcome y on all the controls and x̂<sub>k</sub>. The coefficient on x̂<sub>k</sub> is "
         "the IV estimate of β<sub>k</sub>."),
        ("p",
         "The two steps should be done at once with a built-in command (for example <i>ivregress 2sls</i> in "
         "Stata), not estimated separately by hand. The reason is that x̂<sub>k</sub> is a generated "
         "regressor: it was itself estimated, so it contains estimation error. This error must be taken into "
         "account when computing the standard errors of its coefficient and of the other coefficients. If you "
         "run two separate OLS regressions, the coefficients are the same but the standard errors, and "
         "therefore the p-values, are wrong."),
        ("h2", "Weak instruments and other tests"),
        ("p",
         "An instrument that is only weakly correlated with x<sub>k</sub> is called a <b>weak "
         "instrument</b>. With weak instruments, 2SLS is biased toward OLS, its standard errors are "
         "unreliable, and even a small violation of exclusion produces a large bias. A common rule of thumb "
         "from the textbook literature (Staiger and Stock) is that the first-stage F-statistic for the "
         "excluded instruments should be above 10. Below 10, the instrument is considered weak and the IV "
         "results should not be trusted. Always report the first-stage regression and its F-statistic."),
        ("p",
         "Two further standard tests are often reported. An <b>endogeneity test</b> (Durbin–Wu–Hausman) "
         "compares the OLS and IV estimates; if they differ significantly, x<sub>k</sub> is endogenous and IV "
         "is needed, while if they do not, OLS may be acceptable and is more precise. When there are more "
         "instruments than endogenous variables, an <b>overidentification test</b> (Sargan or Hansen J) "
         "checks whether the instruments agree with each other; a significant result (p &lt; .05) suggests at "
         "least one instrument violates exclusion. This test cannot prove exclusion, because it assumes that "
         "at least one instrument is valid."),
        ("h2", "Where valid instruments come from: Bennedsen et al. (2007)"),
        ("p",
         "The only way to find a good instrument is to understand the economics of the question. Good "
         "instruments often come from institutional or policy changes, or from natural events that affect x "
         "but not y directly. A classic example is Bennedsen, Nielsen, Pérez-González and Wolfenzon (2007), "
         "“Inside the Family Firm: The Role of Families in Succession Decisions and Performance”, published "
         "in the <i>Quarterly Journal of Economics</i>. Using data on Danish family firms, they study CEO "
         "succession: when the outgoing CEO is replaced, does choosing a family member instead of an outsider "
         "hurt firm performance? The dependent variable is firm performance and the explanatory variable is "
         "family CEO succession."),
        ("p",
         "The source of endogeneity is an omitted variable. The characteristics of the firm and the family "
         "that lead it to choose a family CEO may also cause the change in performance. For example, a family "
         "might keep control when the firm is doing well and hire an outsider when it is in trouble. A simple "
         "OLS comparison would mix the effect of the family CEO with these hidden reasons for the choice. To "
         "isolate exogenous variation in the succession decision, the authors use an IV approach. The "
         "instrument is the <b>gender of the first-born child of the departing CEO</b>."),
        ("p",
         "The argument for the two conditions is as follows. Relevance: in these families, a first-born son "
         "makes it more likely that a family member takes over. Exclusion: whether the first child happens to "
         "be a boy or a girl is essentially random and should not affect firm performance directly. The "
         "results confirm relevance: in the first-stage regression, CEOs from boy-first families are "
         "significantly more likely to appoint a family CEO. In the second stage, the IV estimates show a "
         "negative effect of in-family CEO succession on performance, and this effect is much larger than "
         "the OLS estimate. The conclusion is that family succession causes lower performance, and that OLS "
         "understates the damage."),
        ("p",
         "Endogeneity concerns are also central in the assigned paper for this session, Jeong, Kang and Byron "
         "(2026), which studies how female strategic leaders affect firm performance through employees; "
         "leaders are not assigned to firms at random."),
        ("h2", "Lagged instruments and panel data methods"),
        ("p",
         "The use of lagged values (values from earlier periods) of the dependent variable and of the "
         "endogenous variable as instruments has become widespread in management research. The idea is that "
         "past values are already fixed and cannot be caused by today’s error. The weakness is that if the "
         "hidden factor is persistent over time, it affects both the past value and today’s outcome, so the "
         "lagged instrument violates exclusion."),
        ("p",
         "Panel data methods use repeated observations of the same units. In the model y<sub>it</sub> = "
         "β<sub>0</sub> + β<sub>1</sub>x<sub>it</sub> + u<sub>it</sub>, the error can be split as "
         "u<sub>it</sub> = c<sub>i</sub> + e<sub>it</sub>. Here c<sub>i</sub> captures the combined effect of "
         "all unobservable, time-invariant factors of unit i, such as a firm’s culture. If c<sub>i</sub> is "
         "correlated with x<sub>it</sub>, it is called a <b>fixed effect</b>; endogeneity is then clearly a "
         "concern, and the fixed-effects estimator removes c<sub>i</sub> by comparing each unit with itself "
         "over time. If c<sub>i</sub> is not correlated with x<sub>it</sub>, it is called a <b>random "
         "effect</b>; endogeneity is not a concern, but the computation of standard errors is affected. "
         "Common choices are firm, industry and year fixed effects. Their limitation is that they remove only "
         "stable hidden differences, not hidden factors that change over time."),
        ("terms", [
            ("Endogeneity", "Correlation between an explanatory variable and the error term; makes OLS biased and inconsistent."),
            ("Omitted variable bias", "Bias = γ·cov(x, ω)/var(x); positive if the two parts have the same sign."),
            ("Simultaneity", "x affects y and y affects x at the same time (reverse causality)."),
            ("Attenuation bias", "Random measurement error in x pushes its coefficient toward zero."),
            ("Relevance / exclusion", "The instrument must move x (testable) and affect y only through x (not testable)."),
            ("2SLS", "Predict x from the instrument and controls, then regress y on the prediction; use one command."),
            ("Weak instrument", "First-stage F below about 10; IV estimates become unreliable."),
        ]),
        ("remember",
         "Name the endogeneity story first: omitted variable, simultaneity, measurement error or selection. A "
         "valid instrument needs a strong first stage (F &gt; 10) and a convincing exclusion argument, as in "
         "Bennedsen et al.’s use of the first-born child’s gender."),
    ],
}

ch8 = {
    "title": "Chapter 8 · Difference-in-differences (DiD)",
    "topics": "Session 8 · before–after problem, treatment and control groups, the 2×2 table, parallel trends, "
              "the DiD regression, two-way fixed effects, Stata steps, testing pre-trends, staggered adoption "
              "and event-study plots",
    "blocks": [
        ("p",
         "A group of countries introduces a new policy in 2009. Afterwards their GDP per capita grows. Was it "
         "the policy, or would they have grown anyway? This chapter explains <b>difference-in-differences</b> "
         "(DiD), a method for answering this kind of question. DiD is used to assess the causal effect of an "
         "event by comparing the units where the event happened (the <b>treatment group</b>) with units where "
         "it did not happen (the <b>control</b> or <b>comparison group</b>). It is perhaps the most popular "
         "identification strategy in applied work today. It tries to imitate random assignment with a "
         "treatment and a comparison sample, and technically it is an application of the two-way fixed "
         "effects model."),
        ("h2", "The problem: before–after comparisons are not enough"),
        ("p",
         "The typical setting has cross-sectional and time-series data together: many units observed over "
         "several periods. One group is “treated” with an intervention, such as a new law, and we have data "
         "for this group before and after the intervention. We can look at how its outcome changed over time. "
         "The difficulty is that we do not know how much of that change is caused by the intervention and how "
         "much is due to <b>secular changes</b>, meaning general changes over time that would have happened "
         "anyway, such as a world recession or a technology boom."),
        ("p",
         "Imagine the intervention happens at time t<sub>1</sub>, and we observe the treated group at "
         "t<sub>1</sub> and later at t<sub>2</sub>. A pure time-series estimate is the change Y<sub>t2</sub> − "
         "Y<sub>t1</sub>. But the true effect of the law is the gap between where the treated group actually "
         "is at t<sub>2</sub> and where it <i>would have been</i> at t<sub>2</sub> without the law. That "
         "second point is a <b>counterfactual</b>: it is never observed. If the outcome would have risen or "
         "fallen anyway, the simple before–after change mixes the policy with the trend."),
        ("p",
         "A second simple comparison, treated versus untreated units after the policy, has a different "
         "problem. It mixes the policy with permanent differences between the groups; for example, richer "
         "countries may adopt more policies. DiD solves both problems. It uses the time series of the "
         "untreated group to establish what would have happened to the treated group in the absence of the "
         "intervention. The first difference (over time) removes permanent gaps between groups, and the "
         "second difference (between groups) removes changes over time that affect everyone. A key advantage "
         "is that DiD can control for the fact that the intervention is more likely in some types of units "
         "(states, firms, countries) than in others."),
        ("h2", "The 2 × 2 logic: table, graph and regression"),
        ("p",
         "DiD can be presented in three equivalent ways: as a table, as a graph and as a regression equation. "
         "In the table, Y<sub>t1</sub> and Y<sub>t2</sub> are the treated group’s average outcome before and "
         "after, and Y<sub>c1</sub> and Y<sub>c2</sub> are the control group’s. The change for the treated "
         "group is ΔY<sub>t</sub> = Y<sub>t2</sub> − Y<sub>t1</sub>, the change for the control group is "
         "ΔY<sub>c</sub> = Y<sub>c2</sub> − Y<sub>c1</sub>, and the treatment effect is the difference "
         "between these two changes: ΔΔY = (Y<sub>t2</sub> − Y<sub>t1</sub>) − (Y<sub>c2</sub> − "
         "Y<sub>c1</sub>). This is where the name “difference-in-differences” comes from."),
        ("p",
         "In the regression form with two periods, the outcome Y<sub>it</sub> varies by unit i (for example "
         "a state or firm) and time t. Three key variables are created. T<sub>it</sub> = 1 if observation i "
         "belongs to a unit that will eventually be treated (0 otherwise). A<sub>it</sub> = 1 in the periods "
         "after the treatment occurs (0 before). The interaction T<sub>it</sub>A<sub>it</sub> equals 1 only "
         "for treated units after the intervention. The model is Y<sub>it</sub> = β<sub>0</sub> + "
         "β<sub>1</sub>T<sub>it</sub> + β<sub>2</sub>A<sub>it</sub> + β<sub>3</sub>T<sub>it</sub>A<sub>it</sub> "
         "+ ε<sub>it</sub>. Filling in the four combinations of T and A gives the table below."),
        ("caption", "Table 8.1 · Expected outcomes in the 2 × 2 DiD regression"),
        ("table", ([
            ["", "Before", "After", "Change"],
            ["Treated group", "β0 + β1", "β0 + β1 + β2 + β3", "ΔYt = β2 + β3"],
            ["Control group", "β0", "β0 + β2", "ΔYc = β2"],
            ["Difference", "β1", "β1 + β3", "<b>ΔΔY = β3</b>"],
        ], [40, 36, 52, 46], 1)),
        ("p",
         "Each coefficient has a clear meaning. β<sub>0</sub> is the control group’s level before the "
         "intervention. β<sub>1</sub> is the permanent difference in level between the treated and control "
         "groups. β<sub>2</sub> is the change over time that both groups share. <b>β<sub>3</sub></b>, the "
         "coefficient on the interaction, is the DiD estimate of the treatment effect. In an exam answer, "
         "say that the effect is identified by the interaction term, not by T or A alone."),
        ("p",
         "In the graph, time is on the horizontal axis and Y on the vertical axis. Draw the control group’s "
         "line from Y<sub>c1</sub> to Y<sub>c2</sub>. Then draw a line from the treated group’s starting "
         "point Y<sub>t1</sub> that is parallel to the control line; this dashed line is the counterfactual "
         "path of the treated group. The vertical distance at t<sub>2</sub> between the treated group’s "
         "actual outcome Y<sub>t2</sub> and the dashed line is the treatment effect. For example, if Y falls "
         "for the control group even without any intervention, DiD assumes the treated group would have "
         "fallen by the same amount."),
        ("figure", ("c8_did", 125, "Figure 8.1 · The 2 × 2 DiD graph. The dashed line is the counterfactual: what would have happened to the treated group without the intervention, assumed parallel to the control group. The gap at t₂ between the actual and counterfactual outcome is the treatment effect β₃.")),
        ("h2", "The key assumption: parallel trends"),
        ("p",
         "The key assumption is that the control group identifies the time path of outcomes that would have "
         "happened to the treated group in the absence of treatment. Note that the underlying <i>levels</i> "
         "of the outcome are not important; level differences are absorbed by β<sub>1</sub>. What matters is "
         "that the <b>time trends</b> in the absence of the intervention are the same in both groups. This is "
         "called the <b>parallel trends assumption</b>. The logic is that if the event never happened, the "
         "difference between the treatment and control groups would stay the same over time."),
        ("p",
         "If the intervention occurs in an area with a different trend, DiD will under- or over-state the "
         "treatment effect. Suppose the intervention is adopted in an area where Y was already falling faster "
         "than elsewhere. Part of the extra fall in the treated area would then be wrongly attributed to the "
         "policy, and the estimated treatment effect differs from the true one. Parallel trends can never be "
         "proven for the post-treatment period, because the counterfactual is not observed. What researchers "
         "can do is check the pre-treatment period: if the two groups moved in parallel for several years "
         "before the event, it is more believable that they would have continued to do so."),
        ("h2", "Many units and periods: two-way fixed effects"),
        ("p",
         "In the more general model, there are many periods, and the intervention may occur in a group of "
         "units at a variety of times. The model becomes Y<sub>it</sub> = β<sub>0</sub> + "
         "β<sub>3</sub>T<sub>it</sub>A<sub>it</sub> + u<sub>i</sub> + λ<sub>t</sub> + ε<sub>it</sub>. Here "
         "u<sub>i</sub> is a unit (for example state) fixed effect and λ<sub>t</sub> is a complete set of year "
         "(time) effects. This is also called an analysis of covariance model. The <b>group effects</b> "
         "capture differences across groups that are constant over time. The <b>year effects</b> capture "
         "differences over time that are common to all groups. T and A on their own drop out, because the "
         "fixed effects already contain them."),
        ("p",
         "The advantage of this model is that interventions do not have to be random. Suppose they are "
         "systematic: they occur in states with higher or lower average Y, or in time periods with unusual Y. "
         "This is captured by the state and time effects, which are allowed to be correlated with the "
         "treatment indicator (covariance between u<sub>i</sub> and T<sub>it</sub>A<sub>it</sub>, and between "
         "λ<sub>t</sub> and T<sub>it</sub>A<sub>it</sub>). Only factors that change over time differently in "
         "treated and control units remain a threat."),
        ("h2", "Doing it in Stata: the event happens at the same time"),
        ("p",
         "A standard Stata example (prepared by Oscar Torres-Reyna) uses World Development Indicators data "
         "from the World Bank on GDP per capita (gdppc) for 126 countries, 2000–2021 (2,772 observations), "
         "and an invented event that affects a group of treated countries in 2009. Preparation has four "
         "steps. First, create the before/after dummy, 0 before the event and 1 in and after the event year: "
         "<i>gen after = (year &gt;= 2009) if !missing(year)</i>. Second, create the treatment dummy, 1 for "
         "units that were treated and 0 for units that were never treated (here, treated countries are merged "
         "from a separate file and missing values are replaced by 0). Third, create the DiD indicator as the "
         "interaction: <i>gen did = after * treated</i>. Fourth, create a numeric panel identifier with "
         "<i>encode country, gen(country1)</i> and declare the panel with <i>xtset country1 year</i>, which "
         "the xt commands need."),
        ("p",
         "There are two ways to estimate. In Stata 17 or later, <i>xtdidregress (gdppc) (did), "
         "group(country1) time(year)</i> estimates the <b>average treatment effect on the treated</b> (ATET), "
         "adjusted for panel and time effects, with standard errors clustered by country. Use "
         "<i>xtdidregress</i> for panel data and <i>didregress</i> for repeated cross-sections, such as "
         "surveys of different people each year. Manually, <i>xtreg gdppc did i.year, fe vce(cluster "
         "country1)</i> runs a fixed-effects regression with year dummies; <i>after</i> and <i>treated</i> "
         "are not needed because the country and year effects absorb them. The coefficient on <i>did</i> is "
         "the DiD estimator."),
        ("p",
         "Both commands give the same result: a DiD coefficient of 1,164.49, robust standard error 610.08, "
         "t = 1.91, p = .059, 95% confidence interval from −42.94 to 2,371.92. The correct reading is that "
         "the point estimate is positive, but p is above .05 and the interval includes zero, so the event "
         "did <i>not</i> have a significant effect on GDP per capita at the 5% level. Do not call this "
         "“almost significant” and then interpret it as an effect."),
        ("h2", "Checking parallel trends"),
        ("p",
         "There are three common checks. The first is a formal test: after <i>xtdidregress</i>, the command "
         "<i>estat ptrends</i> tests H<sub>0</sub>: the linear trends of the two groups in the pre-treatment "
         "period are parallel. In the example, F(1, 125) = 3.94, p = .0495, so H<sub>0</sub> is rejected and "
         "the linear trends are <i>not</i> parallel at the 95% level. The second is a picture: <i>estat "
         "trendplots</i>, or a self-made graph of mean GDP per capita by year for each group with a vertical "
         "line at 2009, shows whether the lines move together before the event. Readers often find the graph "
         "more convincing than any test."),
        ("p",
         "The third check is a regression on pre-event years only: <i>reg gdppc treated##ibn.year if after "
         "== 0, vce(cluster country1) hascons</i>. It estimates the treated–control difference in each year "
         "before 2009. In the example, the yearly differences ranged from −1,215 (2000) to 35 (2007), with "
         "p-values between .051 and .710, so no year showed a significant difference at the 5% level, which "
         "“may suggest” parallel trends. Notice that the two checks disagree: the yearly differences are each "
         "non-significant, but together they show a steady upward pattern, which the linear trend test "
         "detects. When checks disagree, report both honestly and discuss the risk."),
        ("h2", "Staggered adoption and event-study plots"),
        ("p",
         "Often units are treated at different times, for example country A in year 3, country B in year 6 "
         "and country C in year 9. This is <b>staggered adoption</b>, estimated with <b>dynamic DiD</b> or an "
         "<b>event study</b>. First, create a variable with the year of the event for each unit (called "
         "eventX in the example). Then build a <b>time-to-event</b> variable: <i>gen time_to_event = year − "
         "eventX</i>. Negative values are years before the event, called <b>leads</b>; zero is the event "
         "year; positive values are years after, called <b>lags</b>. In the example, 68 countries were "
         "treated (1,496 observations) and time to event ran from −15 to 16."),
        ("p",
         "Periods far from the event have few observations, because only some units are observed that far "
         "away. They are therefore grouped into end bins. In the example, all periods before −5 are set to "
         "−5 and all periods after 6 are set to 6, which is what the <i>accum</i> option does. A dummy is "
         "then created for each period, and the year just before the event (−1) is left out as the "
         "<b>reference period</b>, so all other coefficients are measured relative to it. The model is "
         "estimated with <i>reghdfe gdppc x1-x4 x6-x12, absorb(country1) vce(cluster country1)</i>, where x5 "
         "is the omitted year −1, or with the ready-made command <i>eventdd gdppc, hdfe absorb(country1) "
         "vce(cluster country1) timevar(time_to_event) leads(5) lags(6) accum</i>. Countries where the event "
         "never happened serve as controls, together with the pre-event years of treated countries, and the "
         "country fixed effects account for unobserved differences across countries."),
        ("p",
         "The results are shown in an <b>event-study plot</b> (for example with <i>coefplot</i>). Each dot is "
         "the coefficient for one lead or lag, and the shaded area is its 95% confidence interval. A "
         "coefficient is significant when the shaded area does not cross the horizontal zero line. Read the "
         "two halves separately. The leads compare treated and untreated units <i>x</i> years before the "
         "event; under parallel trends they should be close to zero. The lags compare them <i>x</i> years "
         "after the event; they show whether an effect appears and how it develops."),
        ("caption", "Table 8.2 · Selected event-study coefficients, GDP per capita example (reference = year −1)"),
        ("table", ([
            ["Period", "Coefficient", "p-value", "Reading"],
            ["Lead −5 (and earlier)", "−1,788", ".000", "Treated already lower: warning"],
            ["Lead −4", "−567", ".008", "Significant pre-trend"],
            ["Lead −3", "−263", ".114", "Not significant"],
            ["Lead −2", "−184", ".044", "Significant pre-trend"],
            ["Lag 0 (event year)", "407", ".048", "Effect starts"],
            ["Lag 3", "1,640", ".017", "Effect grows"],
            ["Lag 6 (and later)", "2,456", ".000", "Largest effect"],
        ], [44, 30, 24, 72], 1)),
        ("note", "Coefficients from eventdd; reghdfe gives the same coefficients with slightly different standard errors."),
        ("p",
         "Table 8.2 shows how to read such results. The lags rise steadily from about 407 in the event year "
         "to about 2,456 six or more years later, and all are significant, which looks like a growing "
         "positive effect. But the leads at −5, −4 and −2 are negative and significant: the treated countries "
         "were already on a different path before the event. This violates parallel trends, so the lags "
         "cannot be interpreted as a clean causal effect. Spotting this warning sign is exactly what a "
         "careful reader should do. Standard errors should be clustered at the level where treatment is "
         "assigned, here the country."),
        ("figure", ("c8_eventplot", 140, "Figure 8.2 · What a convincing event-study plot looks like (illustrative). Leads close to zero support parallel trends; lags show when the effect starts and how it develops. In the GDP example of Table 8.2, the significant negative leads are exactly the warning sign this plot would reveal.")),
        ("h2", "Limitations and how to read a DiD paper"),
        ("p",
         "The main limitation of DiD is that everything rests on parallel trends, which cannot be proven. "
         "Other problems arise when another event happens at the same time as the treatment, when units "
         "choose the timing of treatment because they expect a change in Y, or when standard errors are not "
         "clustered and therefore look too small. The assigned paper, Bai and Ru (2024), uses DiD logic "
         "across countries to study whether carbon emissions trading systems improve environmental outcomes. "
         "When reading such a paper, look for four things: who is treated and who is the control group, when "
         "treatment starts, the pre-trend evidence, and which fixed effects and clustering were used."),
        ("terms", [
            ("Counterfactual", "What would have happened to the treated group without treatment; never observed."),
            ("Parallel trends", "Without treatment, treated and control groups would have changed in the same way."),
            ("β3 (T × A)", "The difference-in-differences estimate of the treatment effect."),
            ("ATET", "Average treatment effect on the treated, the quantity DiD estimates."),
            ("Leads and lags", "Event-study coefficients for periods before and after treatment."),
            ("Two-way fixed effects", "Unit and time effects together: permanent differences and common shocks removed."),
            ("Clustered standard errors", "Errors allowed to be correlated within a group (e.g., a country) over time."),
        ]),
        ("remember",
         "DiD compares the change in the treated group with the change in a control group, and the "
         "interaction coefficient β<sub>3</sub> is the effect. It rests on parallel trends, so always show "
         "pre-trend evidence (test, graph or leads), cluster the standard errors, and say plainly whether the "
         "effect is significant."),
    ],
}

ch9 = {
    "title": "Chapter 9 · Regression discontinuity design (RDD)",
    "topics": "Session 9 · the identification challenge, close-call votes, running variable and cutoff, sharp "
              "and fuzzy RDD, LATE, density (McCrary) and covariate balance tests, estimation and bandwidth, "
              "rdrobust output, RD plot, robustness, external validity",
    "blocks": [
        ("p",
         "Does X cause Y? It is tempting to regress Y on X with controls, Y = a + b·X + controls + e. But X is "
         "often endogenous: unobserved factors in e affect both X and Y (Chapter 7). This problem is "
         "especially hard in strategy research, because firm strategies are, by definition, decisions chosen "
         "by the firms themselves. Ideally we would assign X at random, but randomization is hard to get "
         "outside controlled lab or field experiments. The second-best solution is a <b>quasi-natural "
         "experiment</b>: an empirical setting in which X varies for reasons unrelated to Y. To establish "
         "causality, you need such a source of exogenous variation in X."),
        ("p",
         "Leaving aside controlled experiments, there are three main methods of causal inference: "
         "instrumental variables (IV, Chapter 7), difference-in-differences (DiD, Chapter 8) and "
         "<b>regression discontinuity design</b> (RDD). IV and DiD are increasingly popular in strategy "
         "research, while RDD is still rarely used. This is a missed opportunity, because RDD is considered "
         "the sharpest tool of causal inference: it comes closest to the ideal setting of a randomized "
         "experiment (Lee and Lemieux, 2010)."),
        ("h2", "A worked example: does long-term orientation create value?"),
        ("p",
         "The chapter follows one study throughout: Flammer and Bansal, “Does Long-Term Orientation Create "
         "Value? Evidence from a Regression Discontinuity”. The question is whether companies benefit from "
         "being long-term oriented. A naive OLS regression, Performance = α + β·Long-term orientation + γ′X + "
         "ε, faces omitted variables with at least two alternative stories. In the “deep pocket” story, "
         "companies that already perform well worry less about the short run and can more easily afford to be "
         "long-term oriented, so performance causes orientation. In the second story, more talented CEOs may "
         "both take a longer time perspective and produce better results because of their ability. In both "
         "cases β would be positive even if orientation had no effect."),
        ("p",
         "The ideal experiment would randomly give long-term orientation to firm A and short-term orientation "
         "to firm B and then compare shareholder value and operating performance. The authors approximate "
         "this with <b>shareholder proposals on long-term executive compensation</b>. Long-term compensation "
         "aims to give executives incentives to create long-term value, and so to foster long-term "
         "orientation (Kole, 1997). The key insight is that proposals that pass or fail by a small margin of "
         "votes assign long-term incentives almost at random. There should be no systematic difference "
         "between a company where a proposal passes with 50.1% of votes and one where it fails with 49.9%. "
         "Yet this tiny difference in vote share leads to a discrete change, a <b>discontinuity</b>, in the "
         "adoption of long-term compensation. Passing such a “close-call” proposal is therefore similar to "
         "random assignment and gives a clean causal estimate."),
        ("p",
         "The data come from the RiskMetrics and SharkRepellent databases and cover U.S. publicly traded "
         "companies from 1997 to 2012, with firm identifiers, proposal description, meeting date, sponsor, "
         "voting requirement and vote outcome. The sample includes shareholder-sponsored proposals on "
         "long-term executive compensation: restricted stock (shares that cannot be sold in the short run), "
         "stock options with a long vesting period, and long-term incentive plans (LTIP). The final sample "
         "has 808 proposals; 65 are within 5% of the majority threshold and 152 within 10%. For example, at "
         "Lucent Technologies on 16 February 2005, a restricted stock proposal passed with 50.1% Yes versus "
         "49.9% No."),
        ("h2", "Core ideas: running variable, cutoff, sharp and fuzzy RDD"),
        ("p",
         "Every RDD has three ingredients. The <b>running variable</b> (also called the forcing or assignment "
         "variable) is the score that decides treatment; here it is the vote share. The <b>cutoff</b> c is "
         "the known value at which treatment changes; here it is the 50% majority threshold. Other examples "
         "are a merit threshold for an award or a minimum test score for a scholarship. The core idea is "
         "that units just above and just below the cutoff are comparable, as if randomly assigned. The key "
         "assumption is that all confounders (other factors that affect the outcome) are continuous at the "
         "cutoff, so that only treatment jumps. Any jump in the outcome at the cutoff can then be attributed "
         "to the treatment."),
        ("p",
         "In a <b>sharp RDD</b>, treatment is fully determined by the cutoff: treatment = 1 if X ≥ c and 0 "
         "otherwise. There is perfect compliance at the cutoff; a proposal that passes is adopted. In a "
         "<b>fuzzy RDD</b>, crossing the cutoff only changes the <i>probability</i> of treatment. An example "
         "is scholarship eligibility based on a test score where some eligible students do not claim the "
         "scholarship. A fuzzy RDD is estimated in an IV framework: being above the cutoff is the instrument "
         "for actual treatment. The result is a <b>local average treatment effect</b> (LATE), the effect for "
         "<b>compliers</b> near the cutoff, that is, units that take the treatment <i>because</i> they crossed "
         "the cutoff. As in any IV, the first stage must be strong, and the first-stage F-statistic is "
         "reported automatically by the software."),
        ("figure", ("c9_sharp_fuzzy", 145, "Figure 9.1 · Sharp versus fuzzy RDD. In a sharp design everyone above the cutoff is treated. In a fuzzy design the cutoff only raises the probability of treatment, so the jump in the outcome is divided by this jump in probability (a local IV estimate, LATE).")),
        ("h2", "Randomization tests: is the cutoff “as good as random”?"),
        ("p",
         "The identifying assumption is that, around the threshold, the outcome of the vote is as good as "
         "random. Two standard tests check this, similar to the randomization checks in a real experiment. "
         "The first is that the <b>distribution of the running variable is continuous</b> around the cutoff. "
         "If people can manipulate the running variable, for example if management can push a vote just "
         "below 50%, there will be bunching: unusually many observations on one side. The <b>McCrary "
         "test</b>, or the newer <i>rddensity</i> command, tests H<sub>0</sub>: the density is continuous at "
         "the cutoff. A p-value above .05 means no manipulation was detected; below .05 means the density "
         "jumps and manipulation is a concern. In Flammer and Bansal’s data, the McCrary p-value is 0.997, so "
         "the null of a continuous distribution cannot be rejected."),
        ("p",
         "The second test is <b>covariate balance</b> (covariate smoothness): there should be no pre-existing "
         "differences between firms that marginally pass and firms that marginally reject the proposals. In "
         "practice, each pre-determined variable (measured before the vote) is used as an outcome in an RDD "
         "regression, and none should jump at the cutoff. If they do, the design is suspect. In the example, "
         "firms that marginally rejected the proposals were very similar to firms that marginally accepted "
         "them, which supports the randomization assumption."),
        ("h2", "Estimation and bandwidth"),
        ("p",
         "The objective is to measure the difference in the outcome y right at the threshold: Δ = "
         "ȳ<sub>above</sub> − ȳ<sub>below</sub>. There are two approaches. The <b>non-parametric</b> approach "
         "compares mean outcomes right above and right below the cutoff, within a narrow window. The "
         "<b>parametric</b> approach uses all data and fits a polynomial in the running variable separately on "
         "the left and right of the cutoff; the jump between the two fitted curves at the cutoff is the "
         "effect. In Flammer and Bansal’s regression, the dependent variable is the firm’s abnormal stock "
         "return around the vote, computed with the four-factor model (return adjusted for market, size, "
         "book-to-market and momentum). The treatment is a dummy equal to 1 if the proposal passes and 0 if "
         "it fails, with polynomials in vote share on each side and standard errors clustered at the firm "
         "level. The result is a positive effect of long-term incentives on abnormal returns on the day of "
         "the vote."),
        ("p",
         "The <b>bandwidth</b> h is how far from the cutoff observations are used. It involves a trade-off. "
         "A narrow bandwidth uses units that are very similar, so bias is small, but there are few "
         "observations, so the estimate is imprecise. A wide bandwidth gives more observations but includes "
         "units that are less comparable, so bias grows. Modern software chooses the bandwidth automatically "
         "to balance the two (the MSE-optimal bandwidth), and the result should not depend strongly on this "
         "choice."),
        ("h2", "Doing it in Stata with rdrobust"),
        ("p",
         "The standard tools follow the Calonico–Cattaneo–Titiunik (CCT) framework. The packages rdrobust, "
         "rddensity and lpdensity are not on SSC; they are installed from the authors’ GitHub pages with "
         "<i>net install</i>, and the replace option overwrites older versions. For a sharp RDD, one command "
         "does it all: <i>rdrobust y x, c(0)</i>, where c(0) sets the cutoff (the running variable is often "
         "centred so the cutoff is 0). It automatically selects the MSE-optimal bandwidth, fits a local "
         "linear polynomial (p = 1) on each side, computes bias-corrected estimates using a quadratic (q = 2), "
         "and gives robust confidence intervals. For a fuzzy RDD, add the treatment variable: <i>rdrobust y x, "
         "c(0) fuzzy(d)</i>. Other options are p(#) for the polynomial order, h(#) to set the bandwidth by "
         "hand, bwselect() for the bandwidth method (mserd by default, or cerrd), and covs() to add "
         "covariates for precision."),
        ("p",
         "The output has three rows. The <b>conventional</b> estimate ignores the small bias of the local "
         "linear fit and is shown only for reference. The <b>bias-corrected</b> estimate removes that bias, "
         "and the <b>robust</b> row gives inference that also accounts for the uncertainty of the bias "
         "correction. Report the bias-corrected point estimate with the robust p-value and confidence "
         "interval, plus the bandwidth on each side and the effective number of observations within it, which "
         "is usually much smaller than the total N."),
        ("caption", "Table 9.1 · Example rdrobust output for a sharp RDD (illustrative guide output)"),
        ("table", ([
            ["Method", "Coef.", "Std. err.", "z", "Report?"],
            ["Conventional", "0.1234", "0.0456", "2.71", "Reference only"],
            ["Bias-corrected", "0.1189", "0.0456", "2.61", "Point estimate"],
            ["Robust", "", "0.0456", "2.61", "p = .009, 95% CI [0.029, 0.209]"],
        ], [34, 22, 24, 18, 72], 1)),
        ("p",
         "Table 9.1 shows example output from a Stata guide, with 2,451 observations left of the cutoff and "
         "2,549 to the right. The write-up would be: “The bias-corrected RD estimate is 0.119 (robust p = "
         ".009, 95% CI [0.029, 0.209]), indicating a positive and significant jump in y at the cutoff.” The "
         "matching density test, <i>rddensity x, c(0)</i>, used 1,120 effective observations on the left and "
         "1,180 on the right (bandwidths 0.85 and 0.92) and gave a robust T = 0.004, p = 0.997 &gt; .05, so "
         "H<sub>0</sub> of a continuous density is not rejected and there is no evidence of manipulation. "
         "Covariate smoothness is checked by running <i>rdrobust</i> with each control variable as the "
         "outcome."),
        ("h2", "The RD plot"),
        ("p",
         "The <b>RD plot</b>, made with <i>rdplot y x, c(0)</i>, is the most persuasive figure in an RDD "
         "paper. It shows binned scatter points (averages of the outcome within small ranges of the running "
         "variable) and local polynomial fits on each side of the cutoff. A clear jump at the cutoff is visual "
         "evidence of an effect. To read it, ask whether the two lines would connect smoothly without the "
         "jump; if they would, apart from the gap at the cutoff, the design is credible. If the points are "
         "erratic away from the cutoff, worry about the specification."),
        ("figure", ("c9_rdplot", 120, "Figure 9.2 · A typical RD plot (illustrative). Dots are averages of the outcome in small bins of the running variable; lines are fitted separately on each side. The vertical gap at the cutoff is the RD estimate.")),
        ("h2", "Robustness checks"),
        ("p",
         "Results should survive three checks. <b>Bandwidth sensitivity</b>: re-estimate with 0.5h, h, 1.5h "
         "and 2h (for example <i>rdrobust y x, c(0) h(0.5)</i>); significance should hold across bandwidths. "
         "<b>Placebo cutoffs</b>: test fake cutoffs away from the true one, such as c(1) and c(−1); no effect "
         "is expected there, and finding one suggests the jump at the real cutoff may not be causal. "
         "<b>Higher-order polynomial</b>: use a local quadratic instead of linear, <i>rdrobust y x, c(0) p(2) "
         "q(3)</i>; the effect should remain similar. A complete RDD paper reports five things: the RD plot, "
         "the bias-corrected estimate with robust p-value, the density test p-value, a covariate smoothness "
         "table, and the bandwidth and placebo robustness checks."),
        ("h2", "External validity: the main limitation"),
        ("p",
         "The strength of RDD is <b>internal validity</b>: the variation in treatment is quasi-random, so the "
         "estimate is a credible causal effect. Its weakness is <b>external validity</b>: identification comes "
         "only from units close to the discontinuity, so the estimate is local. Are firms with close votes "
         "representative of firms far from the threshold? Flammer and Bansal assess this by comparing firms "
         "within ±5% and ±10% of the threshold with all other proposals on many characteristics."),
        ("caption", "Table 9.2 · Close-call firms versus other firms (selected variables)"),
        ("table", ([
            ["Variable", "±5% mean", "Others", "p", "±10% mean", "Others", "p"],
            ["Market value ($ bn)", "41.088", "37.595", ".715", "37.157", "38.043", ".872"],
            ["Total CEO pay ($ m)", "13.139", "13.223", ".962", "13.995", "13.034", ".513"],
            ["ROA", "0.095", "0.114", ".064", "0.108", "0.114", ".363"],
            ["Tobin’s Q", "1.503", "1.680", ".146", "1.611", "1.679", ".409"],
            ["Leverage", "0.279", "0.289", ".611", "0.267", "0.293", ".076"],
            ["Institutional own. (%)", "71.323", "68.250", ".286", "71.794", "67.682", ".028"],
        ], [40, 22, 22, 14, 23, 22, 14], 1)),
        ("p",
         "Most differences in Table 9.2 are not significant. A few are marginal: ROA in the ±5% group (p = "
         ".064), and leverage (p = .076), sales growth (p = .070) and the LT-index (p = .088) in the ±10% "
         "group, while institutional ownership in the ±10% group is significant at 5% (71.8% versus 67.7%, p "
         "= .028). The authors conclude that companies at the threshold are likely representative of the "
         "other companies in the sample. The assigned paper, Flammer (2015), uses the same close-vote design "
         "with shareholder proposals on corporate social responsibility (CSR) and finds that CSR leads to "
         "superior financial performance. Other applications include Cuñat, Giné and Guadalupe (2012) on "
         "governance votes and Lalive (2007) on unemployment benefits."),
        ("p",
         "In summary, implementing an RDD follows four steps. Start with a discontinuity, such as a majority "
         "threshold or merit threshold, where being just above or below is as good as random. Run the "
         "randomization tests (McCrary density test and covariate balance). Estimate the jump "
         "non-parametrically or with polynomials, and check robustness. Finally, assess external validity by "
         "comparing units close to and far from the cutoff. Common mistakes are reporting the conventional "
         "instead of the bias-corrected estimate, skipping the density test, and generalizing a local "
         "estimate to all units."),
        ("terms", [
            ("Running variable", "The score that decides treatment at the cutoff (e.g., vote share)."),
            ("Sharp vs. fuzzy RDD", "Sharp: crossing the cutoff always gives treatment. Fuzzy: it only raises the probability."),
            ("LATE", "Local average treatment effect for compliers near the cutoff (fuzzy RDD)."),
            ("Bandwidth", "How far from the cutoff observations are used; results should not depend on it."),
            ("McCrary / density test", "Checks for bunching at the cutoff; p &gt; .05 means no sign of manipulation."),
            ("Bias-corrected estimate", "The rdrobust point estimate to report, with the robust p-value and CI."),
        ]),
        ("remember",
         "RDD compares units just above and just below a known cutoff, where treatment is as good as random. "
         "It needs no manipulation (density test) and covariate balance. Report the bias-corrected estimate "
         "with robust CI, the RD plot and robustness checks, and keep the conclusion local."),
    ],
}

CHAPTERS_OUT = [ch7, ch8, ch9]
