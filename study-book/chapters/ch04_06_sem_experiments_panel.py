ch4 = {
    "title": "Chapter 4 · Structural equation modeling (SEM), EFA and CFA",
    "topics": "Session 4 · latent variables, measurement and structural models, covariance logic, tracing "
              "rules, specification, identification, estimation, fit indices, EFA (KMO, Bartlett, extraction, "
              "rotation) versus CFA (fit, CR, AVE, convergent and discriminant validity), nested model "
              "comparison, limitations",
    "blocks": [
        ("p",
         "Many ideas in management, such as self-esteem, commitment or trust, cannot be measured with one "
         "question. We therefore ask several questions (<b>items</b> or <b>indicators</b>) and assume that all "
         "of them reflect one hidden concept, called a <b>latent variable</b> or <b>factor</b>. It is not "
         "observed directly, but it causes the answers we observe: a person with high academic self-esteem "
         "should agree with “I am a good student” and “I do well in exams”, because the same inner feeling "
         "drives both answers. <b>Structural equation modeling (SEM)</b> lets you model latent variables and the "
         "relations between them in one step. It is also known as covariance structure analysis (CSA), causal "
         "modeling, simultaneous equations, path analysis, confirmatory factor analysis and latent variable "
         "modeling. SEM combines factor analysis (building latent variables from items) and regression (testing "
         "how variables predict each other). It works with continuous and discrete variables, explains the data "
         "with few parameters, and gives both significance tests and measures of overall model fit."),
        ("h2", "The core idea: compare two covariance matrices"),
        ("p",
         "A <b>covariance</b> tells you how two variables move together; a <b>variance</b> is the covariance of "
         "a variable with itself. If you collect p items, you can put all their variances (on the diagonal) and "
         "covariances (off the diagonal) into a table called the <b>sample covariance matrix S</b>. This matrix "
         "is your data. It has p(p + 1)/2 unique elements; with four items, for example, there are 4 × 5 / 2 = "
         "10 (four variances and six covariances)."),
        ("p",
         "Your model predicts how strongly items should covary if they share a factor. This predicted table is "
         "the <b>model-implied covariance matrix Σ(θ)</b>, where θ stands for the parameters (loadings, "
         "variances, paths). <b>Estimation</b> chooses θ so that Σ(θ) is as close as possible to S, by "
         "minimizing a fit function Q = (s − σ(θ))′ W (s − σ(θ)): the squared differences between observed and "
         "implied elements, weighted by W according to the method, usually <b>maximum likelihood (ML)</b> or "
         "ordinary least squares (OLS). What remains is the <b>residual covariance matrix</b> S − Σ(θ); small "
         "residuals mean good reproduction of the data."),
        ("p",
         "This gives SEM three goals: a model with fewer parameters than the p(p + 1)/2 unique variances and "
         "covariances (a real simplification), an implied matrix not significantly different from the sample "
         "matrix, and estimates of the population values that make the sample data most likely."),
        ("h2", "Tracing rules: how a model implies covariances"),
        ("p",
         "Once the parameters are estimated, the implied matrix is calculated with <b>tracing rules</b>. For a "
         "covariance between two items, trace the path from one item to the other through the diagram and "
         "multiply all parameters on the way. For the variance of an item, trace a path from the item back to "
         "itself (this gives its <i>common variance</i>, the part shared with the factor) and then add its "
         "<i>unique variance</i> (its error variance)."),
        ("p",
         "Example: three measures, X1, X2 and X3, from 492 people reflect one latent variable with variance "
         "fixed at 1. The sample variances are "
         "1.8782, 2.3414 and 2.6023; the sample covariances are 1.0824 (X1–X2), 1.1080 (X1–X3) and 1.3409 "
         "(X2–X3). The estimated loadings are .9457, 1.1445 and 1.1716, and the error variances are .9838, "
         "1.0314 and 1.2296. The implied variance of X1 is .9457 × 1 × .9457 = .8944, plus the error variance "
         ".9838, which gives 1.8782. The implied covariance of X1 and X2 is .9457 × 1 × 1.1445 = 1.0824; for X1 "
         "and X3 it is .9457 × 1 × 1.1716 = 1.1080; for X2 and X3 it is 1.1445 × 1 × 1.1716 = 1.3409. The "
         "implied variances of X2 and X3 are 1.3099 + 1.0314 = 2.3413 and 1.3726 + 1.2296 = 2.6022."),
        ("p",
         "Every element matches the sample matrix, except that the variances of X2 and X3 differ by .0001. The "
         "residual matrix is almost all zeros, so the fit function Q and χ² = Q × (N − 1) = Q × 491 are "
         "practically zero. The fit is perfect for a reason: three items give 6 unique elements and the model "
         "estimates 6 parameters (3 loadings, 3 error variances), so df = 0. Such a <i>just-identified</i> model "
         "always reproduces the data, and its fit cannot be tested."),
        ("h2", "Diagrams, measurement model and structural model"),
        ("p",
         "SEM diagrams follow a fixed grammar. A box is a measured variable and an oval a latent variable. A "
         "single-headed arrow is a regression weight or factor loading, pointing from cause to effect (from a "
         "factor to its items). A double-headed arrow is a covariance. Each item has an error term (e), and each "
         "predicted latent variable has a <b>disturbance</b> (d), the part the model does not explain, like the "
         "error term in regression. Every SEM has two parts. The <b>measurement model</b> relates measured "
         "variables to latent factors; it is the factor-analysis part. The <b>structural model</b> relates "
         "variables or factors to one another (prediction). Without latent factors, only a path model between "
         "measured variables remains. For example, a latent Depression factor may be measured by three "
         "questionnaires (BDI, CES-D, ZDRS) and a latent Negative Parental Influence factor by a depressed "
         "parent, insecure attachment and neglect; the structural part then says that negative parental "
         "influence (and gender) predicts depression."),
        ("figure", ("c4_sem", 150, "Figure 4.1 · An SEM diagram (illustrative loadings). The measurement model links each latent construct to its items through loadings λ; the structural model is the path γ between the constructs.")),
        ("h2", "The four steps: specify, identify, estimate, evaluate"),
        ("p",
         "<b>Step 1: Specification.</b> You create a hypothesized model of the relationships and convert it into "
         "equations. In the Bentler–Weeks approach every variable is a dependent variable (DV, any variable with "
         "a single-headed arrow pointing at it, whose variance we want to explain, such as each item) or an "
         "independent variable (IV, no single-headed arrow pointing at it, though it may covary with another "
         "IV). You write one equation per DV. For a two-factor self-esteem model: S1 = λ1 × Academic "
         "self-esteem + e1, …, S5 = λ5 × Relationship self-esteem + e5, and so on, where λ (lambda) is a factor "
         "loading. The error path is fixed, not estimated. The IV variances and covariances (such as the "
         "covariance between the two factors and the error variances) do not appear in the equations, but they "
         "must be specified so the software can solve the system. A <b>pattern matrix</b> summarizes the "
         "specification: an asterisk (*) marks a free parameter to be estimated, a 0 a fixed one. S1–S4 have * "
         "under Academic and 0 under Relationship; S5–S8 the opposite."),
        ("p",
         "<b>Step 2: Identification.</b> Identification rules tell you whether the model can be estimated at "
         "all. They are based on the degrees of freedom: df = number of unique elements in S − number of "
         "estimated parameters. Count as parameters all factor loadings, factor covariances and IV variances "
         "(including error variances) that are estimated. For one factor with four items there are 10 unique "
         "elements; four loadings and four error variances use 8, so df = 2. An <i>over-identified</i> model "
         "(df &gt; 0) has more information than parameters; this is the ideal, because overall fit can be "
         "tested. A <i>just-identified</i> model (df = 0) has exactly as much information as parameters; its "
         "estimates can be interpreted, but there is no test of overall fit. An <i>under-identified</i> model "
         "(df &lt; 0) has too many parameters and cannot be estimated."),
        ("p",
         "For a single factor, three rules apply: at least three indicators with non-zero loadings, no "
         "correlated errors, and a fixed scale, which means you fix either the factor variance or one of the "
         "factor loadings to 1. The scale must be fixed because a latent variable has no natural unit. Without "
         "this choice, a larger factor variance with smaller loadings would fit the data exactly as well as a "
         "smaller variance with larger loadings, and the software could not choose between them."),
        ("p",
         "<b>Step 3: Estimation</b>, mostly by maximum likelihood, produces the fit function and an estimate and "
         "standard error (SE) for every parameter. <b>Step 4: Evaluation</b> happens at two levels, in this "
         "order. First, <b>overall model fit</b> tells you whether to accept or reject the model. If it is "
         "rejected, do not interpret its parameters, because estimates from a wrong model are meaningless. "
         "Second, if it is accepted, test <b>individual parameters</b> (in CFA mainly loadings, plus factor "
         "covariances if specified). Each estimate divided by its SE is a <b>critical ratio (CR)</b>, read like "
         "a z-value: an absolute value above 1.96 means p &lt; .05."),
        ("h2", "Overall fit: χ² and descriptive fit indices"),
        ("p",
         "The basic test statistic is <b>χ² = fit function × (N − 1)</b>. Its null hypothesis is that the "
         "implied matrix equals the population covariance matrix, so, unlike most tests, we <i>want</i> it to "
         "be non-significant (p &gt; .05). But χ² grows with sample size, so with several hundred cases even "
         "tiny differences become significant. Researchers therefore add descriptive indices of three types. "
         "<b>Absolute indices</b> show how much variance and covariance the model accounts for: GFI and adjusted "
         "GFI (above .90), and the standardized root mean square residual (SRMR), the average residual (below "
         ".05). <b>Comparative indices</b> compare the model with a baseline (null) model that specifies no "
         "factors: CFI is good above .90, better above .93, great above .95. <b>Parsimony-adjusted indices</b> "
         "weight fit by the number of parameters, so complexity is not rewarded; the best is RMSEA (root mean "
         "square error of approximation), good below .08 and better below .05."),
        ("caption", "Common fit indices and how to read them"),
        ("table", ([
            ["Index", "Type", "What it measures", "Good value"],
            ["χ² test", "Statistical test", "Difference between S and Σ(θ); grows with N", "Non-significant (p &gt; .05)"],
            ["GFI / AGFI", "Absolute", "Share of variances and covariances explained", "&gt; .90"],
            ["Standardized RMR (SRMR)", "Absolute", "Average size of the residuals", "&lt; .05"],
            ["CFI", "Comparative", "Improvement over a null model with no factors", "&gt; .90 good, .93 better, .95 great"],
            ["RMSEA", "Parsimony-adjusted", "Misfit per degree of freedom", "&lt; .08 good, &lt; .05 better"],
            ["AIC / BIC / ECVI", "Comparison", "Fit penalized for complexity (non-nested models)", "Smaller is better"],
        ], [34, 32, 64, 46], None)),
        ("p",
         "Report several indices together, for example χ²(df), CFI, RMSEA and SRMR. An illustrative reading: “χ²(19) = 42.1, p = .002; CFI = .96; RMSEA = .05; SRMR = "
         ".04.” The χ² test rejects the model, but with several hundred cases this is expected; the other three "
         "indices are all in the good range, so the model is accepted and its loadings and paths can now be "
         "interpreted. If CFI were .85 and RMSEA .11, you would conclude that the model does not fit and you "
         "would not interpret any path."),
        ("p",
         "If the model or some parameters do not fit, report that and stop, or enter <b>model modification</b>. "
         "The <b>Lagrange multiplier test</b> shows which fixed parameters would improve fit if freed; the "
         "<b>Wald test</b> shows which free parameters could be dropped. Every change must make theoretical "
         "sense and should ideally be confirmed in a new sample."),
        ("h2", "Exploratory factor analysis (EFA)"),
        ("p",
         "<b>Exploratory factor analysis</b> is used to search for structure among a set of variables, or as a "
         "data-reduction method that summarizes many items with a few factors. It “takes what the data give "
         "you”: it sets no a priori constraints on which items belong to which factor or on how many factors "
         "are extracted. Every item is allowed to load on every factor, and the researcher decides afterwards "
         "what the factors mean. EFA is therefore <b>data-driven</b>. It is typical when a scale is new, when it "
         "is used in a new culture or language, or when theory is weak."),
        ("p",
         "The following procedure and thresholds are the standard textbook steps of EFA. <b>First, check that "
         "the data are suitable.</b> Factor analysis only makes sense if the items are correlated enough to "
         "share factors. The <b>Kaiser–Meyer–Olkin (KMO) measure</b> of sampling adequacy compares the "
         "correlations between items with their partial correlations; it ranges from 0 to 1, and values of .60 "
         "or higher (better .70 or .80) mean the data are suitable, while values below .50 mean they are not. "
         "<b>Bartlett’s test of sphericity</b> tests the null hypothesis that the correlation matrix is an "
         "identity matrix, that is, that the items are unrelated; it should be significant (p &lt; .05). A "
         "sample of at least 100–200 cases, or about 5–10 cases per item, is usually recommended."),
        ("p",
         "<b>Second, extract the factors.</b> <i>Principal component analysis</i> summarizes the total variance "
         "and is mainly a data-reduction tool; <i>common factor methods</i> (principal axis factoring, maximum "
         "likelihood) model only shared variance and fit the idea of latent variables better. To decide how many "
         "factors to keep, use the <b>Kaiser criterion</b> (eigenvalue above 1; an eigenvalue is the item "
         "variance a factor explains), the <b>scree plot</b> (keep the factors before the curve flattens into an "
         "“elbow”), the variance explained (often 50–60% or more), and whether the factors can be interpreted. "
         "<b>Third, rotate the solution</b> so that each item loads highly on one factor and low on the others; "
         "total variance explained does not change. <i>Orthogonal rotation</i> (varimax) keeps factors "
         "uncorrelated; <i>oblique rotation</i> (promax, direct oblimin) lets them correlate, which is more "
         "realistic for most management concepts."),
        ("p",
         "<b>Fourth, interpret the loadings.</b> A <b>factor loading</b> is the correlation between an item and "
         "a factor. Items loading about .50 or higher (at least .40) on their main factor are kept; an item with "
         "a <i>cross-loading</i> (above .30–.40 on a second factor) does not clearly measure one concept and is a "
         "candidate for deletion. Each factor is then named from its items. An illustrative write-up: “KMO = .84 and "
         "Bartlett’s test was significant (χ² = 1,250, p &lt; .001). Principal axis factoring with promax "
         "rotation produced three factors with eigenvalues above 1, explaining 64% of the variance; all items "
         "loaded above .55 on their intended factor and below .30 on the others.” EFA gives no test of overall "
         "fit, its results depend on many subjective choices (extraction, rotation, number of factors), and it "
         "cannot test a theory, only suggest one."),
        ("h2", "Confirmatory factor analysis (CFA)"),
        ("p",
         "<b>Confirmatory factor analysis</b> assesses the degree to which the data meet an expected structure. "
         "It is <b>theory-driven</b>: the researcher has a preconceived structure based on theory or prior "
         "research and tests hypotheses such as which variables group together on a factor and how many factors "
         "there are. It is used when strong theory and/or a strong empirical base is available. In advance you "
         "specify the number of factors, whether they correlate, and which loadings are free or fixed to zero. "
         "In the two-factor model, S1–S4 load only on academic and S5–S8 only on relationship self-esteem, the "
         "errors e1–e8 are the “leftovers” whose variances are estimated, and the factors may correlate. CFA "
         "follows the four SEM steps; the main results are the standardized loadings, the factor correlations "
         "and the fit indices."),
        ("p",
         "After the model fits, researchers use CFA to show the quality of their measures. The following "
         "criteria are standard in management papers. <b>Convergent validity</b> means that the items of one "
         "construct agree with each other, because they measure the same thing. It is supported when the "
         "standardized loadings are significant and at least .50 (ideally .70 or higher), when the "
         "<b>composite reliability</b> CR = (Σλ)² / [(Σλ)² + Σ(1 − λ²)] is at least .70, and when the "
         "<b>average variance extracted</b> AVE = Σλ² / n (the average squared standardized loading over n "
         "items) is at least .50. An AVE of .50 means the construct explains at least half of the variance of "
         "its items."),
        ("p",
         "<b>Discriminant validity</b> means that a construct is different from the other constructs in the "
         "model. The <b>Fornell–Larcker criterion</b> says that the square root of each construct’s AVE should "
         "be larger than its correlations with every other construct, so that each construct shares more "
         "variance with its own items than with other constructs. A second check: if a model that merges two "
         "factors into one fits significantly worse (χ² difference test, below), the constructs are distinct."),
        ("p",
         "An illustrative calculation: four items have standardized loadings of .80, .75, .70 and .85. Then "
         "Σλ = 3.10 and (Σλ)² = 9.61; the squared loadings are .64, .5625, .49 and .7225, which sum to 2.415, "
         "so Σ(1 − λ²) = 4 − 2.415 = 1.585. CR = 9.61 / (9.61 + 1.585) = .86 and AVE = 2.415 / 4 = .60, so "
         "convergent validity is supported. √AVE = .78. If this construct correlates .62 with another "
         "construct, .78 &gt; .62, and the Fornell–Larcker criterion for discriminant validity is met. If the "
         "correlation were .85, discriminant validity would fail."),
        ("h2", "EFA versus CFA: a direct comparison"),
        ("p",
         "The deepest difference is the role of theory. In EFA the data decide how many factors there are and "
         "which items belong where; in CFA the researcher decides this in advance and the data confirm or reject "
         "it. EFA describes and reduces; CFA tests. A typical paper runs EFA in a pilot sample and CFA in the "
         "main sample, reporting fit, CR, AVE and validity before testing any hypothesis. Running both on the "
         "same data proves little, because the CFA then confirms what the data already suggested."),
        ("caption", "Exploratory versus confirmatory factor analysis"),
        ("table", ([
            ["Aspect", "EFA", "CFA"],
            ["Purpose", "Search for structure; reduce many items to few factors", "Test whether data fit an expected structure"],
            ["Role of theory", "Data-driven; no a priori constraints", "Theory-driven; model specified in advance"],
            ["Number of factors", "Decided from the data (eigenvalue &gt; 1, scree plot)", "Fixed by the researcher"],
            ["Loadings", "Every item may load on every factor", "Each item loads only on its specified factor; others fixed to 0"],
            ["Preliminary checks", "KMO ≥ .60, Bartlett’s test significant", "Identification (df ≥ 0, scale fixed)"],
            ["Key choices", "Extraction method and rotation (varimax, promax)", "Free vs fixed parameters, correlated factors"],
            ["Model fit", "No overall fit test", "χ², CFI, RMSEA, SRMR, GFI"],
            ["Validity evidence", "Clean loading pattern, variance explained", "CR, AVE, Fornell–Larcker, model comparison"],
            ["Typical use", "New scale, pilot study, weak theory", "Established scale, main study, before SEM"],
        ], [32, 70, 74], None)),
        ("figure", ("c4_efa_cfa", 150, "Figure 4.2 · The key difference in one picture. In EFA every item may load on every factor (grey lines are cross-loadings the data may reveal). In CFA the researcher fixes in advance which items load on which factor and tests whether this structure fits.")),
        ("h2", "The structural model and nested comparisons"),
        ("p",
         "Once the measurement model fits, the <b>structural model</b> tests directional relations among the "
         "latent variables: it is path analysis with latent variables built by CFA, following the same process. "
         "A model of how patients cope with illness has two equations: Coping = γ21 × Illness perceptions + d2, "
         "and Depression = γ31 × Illness perceptions + γ32 × Coping + d3, where γ (gamma) are path coefficients "
         "and d are disturbances. Model 1 has only the indirect effect through coping (γ31 left out); Model 2 "
         "adds the direct path. Model 1 is <b>nested</b> in Model 2, because it contains a subset of the target "
         "model’s parameters. Estimating fewer things, the nested model always has a higher χ² and more df. The "
         "<b>χ² difference test</b> uses Δχ² = χ²<sub>nested</sub> − χ²<sub>target</sub> and Δdf = "
         "df<sub>nested</sub> − df<sub>target</sub>. If Δχ² is not significant, the models do not differ and "
         "the simpler model is preferred; if it is significant, the target model fits better. With Δdf = 1, "
         "Δχ² ≥ 3.84 is significant at p &lt; .05. Non-nested models (whose variables partly differ) are "
         "compared with AIC (Akaike), BIC (Bayesian) and ECVI (Expected Cross-Validation Index); the smaller "
         "value fits better."),
        ("h2", "Limitations of SEM and common mistakes"),
        ("p",
         "SEM is confirmatory: you need established theory before drawing arrows, and exploratory steps such as "
         "modification only build on it. SEM is correlational, not causal; only experimental design creates "
         "causal evidence, although SEM can be used with experimental data to test mediation and manipulation. "
         "A sophisticated technique does not make up for a bad method. The biggest limitation is sample size, "
         "needed for stable covariance estimates: about 200 cases for a small to medium model and at least 10 "
         "cases per estimated parameter, also depending on effect size and power. Common mistakes are reading "
         "paths from a model that does not fit, relying on χ² alone, adding paths without theory, and skipping "
         "the measurement model. The assigned paper, Li, Yi and Cui (2017), uses this kind of modeling."),
        ("terms", [
            ("Latent variable", "A concept not observed directly, measured through several indicators."),
            ("Factor loading", "How strongly an item reflects its latent factor (its correlation with the factor)."),
            ("Residual matrix", "S minus Σ(θ): what the model fails to reproduce."),
            ("Degrees of freedom", "Unique variances/covariances minus estimated parameters; must be ≥ 0."),
            ("AVE / CR", "Average variance extracted (≥ .50) and composite reliability (≥ .70) of a construct."),
            ("Fornell–Larcker criterion", "√AVE of each construct must exceed its correlations with other constructs."),
            ("Nested models", "One model is the other with some paths fixed to zero; compare with the χ² difference test."),
        ]),
        ("remember",
         "EFA lets the data suggest a structure; CFA tests a structure that theory specified in advance. Check "
         "the measurement model first (fit, loadings, CR, AVE, validity), then the structure, and never read "
         "paths from a model that does not fit."),
    ],
}

ch5 = {
    "title": "Chapter 5 · Experiments and threats to validity",
    "topics": "Session 5 · topics suited to experiments, classical experiment, random assignment, matching, "
              "double-blind designs, true, quasi, natural and naturalistic experiments, pre-experimental "
              "designs, internal and external validity, strengths and weaknesses",
    "blocks": [
        ("p",
         "A bank wants to know if a new training program really improves service quality. If it gives the "
         "training only to volunteers and their service later improves, the result may simply reflect who "
         "volunteered: motivated employees choose training and also serve customers well. The cleanest way to "
         "answer the question is an <b>experiment</b>: the researcher takes an action, decides by chance who "
         "receives it, and observes the consequences. Experiments are the primary tool for studying causal "
         "relationships."),
        ("h2", "When an experiment is the right method"),
        ("p",
         "Experiments involve taking action and observing the consequences of that action. They suit projects "
         "with limited and well-defined concepts and propositions, such as “training improves service quality”, "
         "and they are built for hypothesis testing. They are better suited to explanatory research (why "
         "something happens) than to descriptive research (what the situation is), and they work well for "
         "topics such as small-group interaction. They are less suitable for broad questions, such as how a "
         "national culture changes, where the researcher cannot manipulate anything."),
        ("h2", "The classical experiment"),
        ("p",
         "The classical experiment has three pairs of components. The first pair is the <b>independent and "
         "dependent variables</b>. The independent variable takes the form of a stimulus that is present or "
         "absent (the cause, for example the training). The dependent variable is the effect (service quality). "
         "The second pair is <b>pretesting and posttesting</b>. A pretest measures the dependent variable "
         "before the stimulus; a posttest measures it again after the subjects have been exposed to the "
         "stimulus. The change between the two shows what happened. The third pair is the <b>experimental and "
         "control groups</b>. The experimental group receives the stimulus. The control group does not, but it "
         "should resemble the experimental group in all other respects. The control group is needed because it "
         "shows what would have happened without the stimulus; any change it shows (for example, from a new "
         "season or simply from being measured twice) is not caused by the treatment."),
        ("p",
         "A <b>true experiment</b> follows five steps. (1) Form at least two groups, an experimental group that "
         "gets the intervention and a control group that does not. (2) Assign individuals to the groups at "
         "random. How well random assignment makes the groups equivalent depends on group size: with 10 people "
         "per group chance differences can be large, with 200 per group they are small. (3) Measure the groups "
         "on one or more dependent variables (the pretest). (4) Introduce the intervention, the independent "
         "variable. (5) Measure the dependent variables again (the posttest). The effect of the treatment is the "
         "change in the experimental group minus the change in the control group. True experiments can be run "
         "in the laboratory or in the field."),
        ("figure", ("c5_classic", 150, "Figure 5.1 · The classical experiment. Random assignment makes the groups equivalent at the start, so the difference between the two groups’ changes is the effect of the treatment.")),
        ("h2", "Randomization and matching"),
        ("p",
         "<b>Randomization</b> is the use of chance to divide experimental units into groups. It matters because "
         "a comparison of treatments is valid only when all treatments are applied to similar groups. Chance "
         "spreads every characteristic, measured or not (motivation, skill, age), evenly over the groups on "
         "average, so a later difference can be attributed to the treatment. You can randomize by flipping a "
         "coin, drawing numbers out of a hat, using a random number table, or using statistical software such "
         "as Minitab. <b>Matching</b> is a different procedure: pairs of subjects are matched on one or more "
         "variables (for example, two tellers with the same experience and the same sales figures), and one "
         "member of each pair goes to the experimental group and the other to the control group. Matching "
         "balances only the variables you matched on; it works best when combined with random assignment "
         "within each pair."),
        ("p",
         "Many experiments use college students as subjects because they are easy to recruit. This raises a "
         "question of generalizability: students may react differently from managers or bank employees. "
         "Probability sampling of subjects improves generalization, but randomization into groups is what "
         "protects the causal conclusion."),
        ("h2", "The Hawthorne effect, placebos and the double-blind experiment"),
        ("p",
         "The <b>Hawthorne effect</b> is the phenomenon that research subjects change their behavior or "
         "performance simply because they know they are being observed, not because of the treatment itself. "
         "The name comes from the Hawthorne studies, where workers’ performance improved because of the "
         "researchers’ presence: people knew they were in an experiment or felt they received special "
         "treatment. The effect is strongest for people who lack social contacts, such as nursing-home "
         "residents or chronic mental patients. A related problem is the <b>placebo effect</b>: when a person "
         "expects a treatment to change him or her, the person changes, even when the “treatment” is known to be "
         "inert. Medical research knows this as “the bedside manner” or the power of suggestion."),
        ("p",
         "Researchers can also bias results. <b>Experimenter expectancy</b> means that experimenters prejudge "
         "their results and, without intending it, treat groups differently or read the data in the expected "
         "direction. A well-known form is the <b>Pygmalion effect</b>, a self-fulfilling prophecy: teachers who "
         "expect certain students to achieve more get more from them. The solution is the <b>double-blind "
         "experiment</b>, in which neither the subjects nor the experimenters know which group is the "
         "experimental group and which the control group, so neither can react to that knowledge."),
        ("h2", "Four kinds of experiments"),
        ("p",
         "A <b>true experiment</b> follows all five steps above, with random assignment. A "
         "<b>quasi-experiment</b> is an experiment in which the ability to randomly assign individuals to the "
         "experimental and control groups is limited or nonexistent. Quasi-experiments are common in evaluating "
         "management policy, because managers rarely allow random assignment. Example: to test a new management "
         "technique, one branch office implements TQM (total quality management) while another branch keeps the "
         "traditional policy. At the end of the year the TQM branch has higher production quality. Is this a "
         "quasi-experiment? Most likely yes: the branches were probably not assigned at random, so they may not "
         "be equivalent (different managers, customers, staff), and the result may be confounded with these "
         "other factors."),
        ("p",
         "A <b>natural experiment</b> happens by itself, for example a disaster or a new law, and researchers "
         "only evaluate it. The researcher has no control over who receives the treatment or over the "
         "composition of the groups. Natural experiments are usually of the static-group comparison type with "
         "non-equivalent experimental and control groups; disaster research is a typical case. A "
         "<b>naturalistic experiment</b> is contrived by the researcher: you make the data happen in the natural "
         "world, not in the lab, and evaluate the results. The difference is that a natural experiment just "
         "happens, while a naturalistic experiment must be made to happen. Naturalistic experiments still differ "
         "from true experiments, because group membership is not randomly assigned and confounding variables "
         "are not controlled. Examples are measuring the patience of drivers behind a car that does not move "
         "soon after a red light turns green (the independent variables are the newness of the car and the "
         "dress of the driver), matched-pair testing in which two equally qualified applicants who differ only "
         "in, say, ethnicity apply for the same jobs to uncover hiring discrimination, and checking whether a "
         "manager follows a new learning-organization policy by placing an employee in the team with training "
         "and monitoring responsibility."),
        ("p",
         "Weaker <b>pre-experimental designs</b> lack a key element. In the <b>one-shot case study</b>, a single "
         "group is measured on the dependent variable after the stimulus; with no pretest and no control group, "
         "you cannot know whether anything changed. The <b>one-group pretest–posttest design</b> adds a pretest "
         "but still lacks a control group, so any change might come from history or maturation. The "
         "<b>static-group comparison</b> includes experimental and control groups but no pretest, and the groups "
         "are not randomized, so they may have differed from the start."),
        ("h2", "Internal validity: did the treatment cause the change?"),
        ("p",
         "<b>Internal validity</b> concerns whether the conclusions drawn from experimental results accurately "
         "reflect what went on in the experiment itself. In other words: did the treatment really cause the "
         "change, or did something else? These threats are usually discussed for experiments, but they apply "
         "to all designs. The table lists each threat with a bank-training example; each one is another "
         "possible reason why trained bank staff improved. A randomized control group removes most of them, "
         "because they affect both groups equally and cancel out in the comparison."),
        ("caption", "Threats to internal validity, illustrated with the bank training study"),
        ("table", ([
            ["Threat", "What happens", "Bank training example"],
            ["History", "An outside event happens during the study", "A new bonus scheme starts at the same time"],
            ["Maturation", "People change by themselves over time", "Staff simply gain experience"],
            ["Testing", "The pretest itself changes behavior (Hawthorne effect)", "Being observed makes staff try harder"],
            ["Instrumentation", "The measure changes between pretest and posttest", "Different mystery shoppers rate service"],
            ["Regression to the mean", "Extreme scores move toward average on their own", "The worst branches were picked, and they improve anyway"],
            ["Selection", "The groups differed from the start", "Volunteers were already more motivated"],
            ["Attrition", "People drop out unevenly", "Weak employees quit the training group"],
            ["Causal time order", "It is unclear whether the cause came before the effect", "Service had started to improve before the training began"],
            ["Contact between groups", "Diffusion, compensation, rivalry or demoralization", "Untrained staff copy the trained ones"],
        ], [34, 70, 72], None)),
        ("p",
         "<b>History</b> means that historical events occur during the study and are confounded with the "
         "independent variable. It is a bigger problem in field research than in the laboratory, where "
         "researchers can control the setting (memory studies, for example, use nonsense syllables so that "
         "outside knowledge cannot help). <b>Maturation</b> means that changes over time come from a natural "
         "process: people learn, grow older, and become tired or bored. <b>Testing</b> (reactivity) means that "
         "people realize they are being studied and respond the way they think is appropriate; the very act of "
         "studying something may change it. In qualitative research this is called the “on stage” effect, and "
         "the Hawthorne, placebo and experimenter-expectancy effects described above belong here."),
        ("p",
         "<b>Instrumentation</b> means that the measuring instrument is unreliable or changes. Instruments with "
         "low reliability lead to inaccurate findings or missed effects. For example, human observers become "
         "more skilled between pretest and posttest and so report more accurate scores later, which looks like "
         "a change in the subjects. <b>Statistical regression to the mean</b> means that people selected for "
         "extreme scores tend to score closer to the average next time, partly because their first score "
         "contained an unusual amount of luck. Studying extreme scorers can therefore produce inflated "
         "differences that would not occur with moderate scorers."),
        ("p",
         "<b>Selection bias</b> arises in how subjects are selected for the study and assigned to the "
         "experimental and control groups; studies using volunteers need special care. <b>Attrition</b>, also "
         "called experimental or subject mortality, means that subjects drop out, and those who stay are no "
         "longer comparable. Suppose a study compares family therapy with discussion groups for treating drug "
         "addiction. Addicts with the worst prognosis are more likely to drop out of the discussion group. The "
         "discussion group then contains only the easier cases, while the “worst cases” remain in the family "
         "therapy group, so family therapy looks less effective than it is. <b>Causal time order</b> is a "
         "threat when it is unclear whether the supposed cause really came before the effect."),
        ("p",
         "Four threats come from contact between the groups. <b>Diffusion or imitation of treatments</b> occurs "
         "when subjects communicate and pass on information about the treatment, so the control group partly "
         "receives it. <b>Compensation</b> occurs because people in real life feel sorry for the control group "
         "and try to give it something extra. For example, when usual day care for street children is compared "
         "with an enhanced day-treatment program, service providers may complain about inequity and provide "
         "enhanced service to the children receiving usual care. <b>Compensatory rivalry</b> means that the "
         "control group works harder to compete with the experimental group. <b>Demoralization</b> is the "
         "opposite: the control group feels deprived and gives up. For example, if unemployed high-school "
         "dropouts are offered a second chance to complete school through a special program, those assigned to "
         "a “no treatment” control group may become deeply demoralized. Diffusion, compensation and rivalry make "
         "the treatment look weaker than it is; demoralization makes it look stronger."),
        ("h2", "External validity: can the result be generalized?"),
        ("p",
         "<b>External validity</b> concerns whether conclusions drawn from experimental results can be "
         "generalized to the “real” world. Do the findings speak only of our sample, or of a wider group? To "
         "what populations, settings, treatments and measures can they be generalized? There are three main "
         "sources of external invalidity. <b>Subject selection</b>: a sample that does not represent the "
         "population well prevents generalization. <b>Interaction between testing and the stimulus</b>: the "
         "pretest may sensitize people to the issue, so they react to the treatment differently than untested "
         "people would, and they may answer the questionnaire differently the second time. "
         "<b>Operationalization</b>: the specific way the treatment and outcome were measured may not represent "
         "the broader concept. Field experiments and web-based experiments help here. In a web-based experiment "
         "volunteers may be used, because the goal is to compare randomized groups, so a representative sample "
         "is not essential."),
        ("h2", "Strengths, weaknesses and reporting"),
        ("p",
         "The main strength of the experimental method is the isolation of the experimental variable’s impact "
         "over time: because the researcher controls the treatment and its timing, other explanations can be "
         "ruled out. Experiments are also easy to replicate. The main weakness is the artificiality of "
         "laboratory settings, which creates a generalization problem. When you report an experiment, name the "
         "design honestly (true, quasi, natural or naturalistic), describe how groups were formed, and discuss "
         "the threats that remain. Jia et al. (2024), the assigned paper, uses an experimental design to study "
         "when AI assistance increases employee creativity."),
        ("terms", [
            ("Random assignment", "Using chance to decide who is treated, so groups are similar on average."),
            ("Control group", "Similar group that does not receive the treatment; shows what would happen anyway."),
            ("Quasi-experiment", "An experiment-like comparison without full random assignment to groups."),
            ("Hawthorne effect", "People change their behavior because they know they are being observed."),
            ("Double-blind", "Neither subjects nor experimenters know who is in which group."),
            ("Internal / external validity", "Whether the treatment caused the effect / whether the result generalizes."),
        ]),
        ("remember",
         "Random assignment with a control group is the strongest basis for a causal claim, because it "
         "neutralizes most threats to internal validity. If you did not randomize, name the design honestly and "
         "discuss the threats that remain, and remember that internal validity does not guarantee external "
         "validity."),
    ],
}

ch6 = {
    "title": "Chapter 6 · Longitudinal research and panel data",
    "topics": "Session 6 · cross-sectional versus longitudinal data, time series, pooled cross sections, "
              "panels, long form, reshape and xtset, fixed effects, random effects, reading Stata output, "
              "Hausman and other tests, LSDV",
    "blocks": [
        ("p",
         "A <b>cross-sectional study</b> collects data at one point in time, usually from different people. It is "
         "a snapshot: it shows change at the level of society when repeated with new samples, as in the British "
         "Social Attitudes Survey or the Labour Force Survey. A <b>longitudinal study</b> collects data at "
         "several points in time, often from the same sample. It shows change at the individual level, as in "
         "the British Birth Cohort Studies or Understanding Society. With a snapshot you can see that big firms "
         "trade more than small firms, but you cannot see what happens to a firm when its own trade grows. That "
         "second question needs longitudinal data."),
        ("h2", "Three types of longitudinal data"),
        ("p",
         "<b>Time series data</b> have many observations over time (large T) on as few as one unit (small N), "
         "for example a stock price trend or national statistics. <b>Pooled cross sections</b> are two or more "
         "independent samples of many units drawn from the same population at different times, such as the "
         "General Social Survey, US decennial census extracts or the Current Population Survey; the people "
         "differ in each wave. <b>Panel data</b> have two or more observations (small T) on many units (large "
         "N), and the units are the same in every wave: panel surveys of households and individuals (PSID, NLSY, "
         "ANES), data on firms at different time points, or regional data over time. Panel data are also called "
         "longitudinal or cross-sectional time-series data. We write them as (X<sub>it</sub>, Y<sub>it</sub>), "
         "for entity i = 1…n at time t = 1…T; the entities can be states, companies, families, individuals or "
         "countries."),
        ("p",
         "There are three reasons to analyze panel data. First, to describe change over time: social change "
         "(attitudes, behaviors, relationships), individual development (life courses, child development, career "
         "trajectories, school achievement) and the occurrence of events. Second, to obtain better estimates of "
         "trends, because several observations on each unit give more information than one cross-section, which "
         "is useful for policy in areas such as health and obesity. Third, to estimate causal models, for "
         "example in policy evaluation and the estimation of treatment effects. Panels also have drawbacks: data "
         "collection problems (sampling design, coverage), non-response and dropout in micro panels of "
         "individuals, and dependence between countries in macro panels."),
        ("h2", "Preparing the data in Stata"),
        ("p",
         "Panel commands need <b>long form</b>: variables in columns, and one row for each entity and time "
         "period. Data often arrive in <b>wide form</b>, with years or entities as columns, and must be "
         "reshaped. If years are columns (1990, 1991, …), note that Stata does not accept numbers as variable "
         "names, so add a letter first (x1990, x1991) before importing. Then type <i>gen id = _n</i>, <i>order "
         "id</i>, <i>reshape long x, i(id) j(year)</i> and <i>rename x gdp</i>. If entities are columns "
         "(countries A to G), add a prefix with the user-written command <i>renvars A-G, pref(gdp)</i> and "
         "reshape with <i>reshape long gdp, i(id) j(country) str</i>, where <i>str</i> says that the new "
         "identifier is text."),
        ("p",
         "Next, the panel must be declared with <i>xtset</i>, which unlocks Stata’s xt commands and time-series "
         "operators such as lags. Typing <i>xtset country year</i> gives an error if country is text, so first "
         "type <i>encode country, gen(country1)</i>, which assigns numbers to the country names in alphabetical "
         "order and keeps the names as labels. Then <i>xtset country1 year</i> reports the time range and whether "
         "the panel is <b>balanced</b> (all entities observed in all years) or unbalanced (some entities missing "
         "in some years); Stata handles both automatically. <i>xtline gdp</i> draws one line per unit over time, "
         "and <i>xtline gdp, overlay</i> puts all lines in one graph."),
        ("h2", "The running example: trade and GDP"),
        ("p",
         "The example in this chapter uses World Development Indicators data from the World Bank, from 2000 to "
         "2021: GDP per capita (constant 2015 US$), exports and imports of goods and services (constant 2015 "
         "US$) and total labor force. Regions and countries with missing values were removed, leaving 126 "
         "countries, a strongly balanced panel of 2,772 rows (126 × 22). The variable <i>trade</i> is imports "
         "plus exports. The question is whether trade and labor force explain GDP per capita."),
        ("p",
         "GDP per capita, trade and labor force are highly skewed, as histograms show: a few rich or large "
         "countries have huge values. They are therefore log-transformed with <i>gen ln_gdppc = ln(gdppc)</i> "
         "and similar commands. The log of zero or a negative number does not exist, so if a variable has "
         "negative values you add a constant that makes the minimum above zero, preferably 1 (since ln(1) = 0). "
         "If the lowest value of varX is −1, type <i>gen ln_varX = ln(varX + 2)</i>."),
        ("p",
         "<i>sum</i> gives pooled descriptive statistics: mean GDP per capita is 14,925.78 US$ with a standard "
         "deviation of 19,561, from 261 to 112,418. <i>xtsum</i> splits each variable’s variation into "
         "<b>between</b> variation (differences across countries) and <b>within</b> variation (changes over time "
         "inside a country). For GDP per capita the between standard deviation is 19,404.61 and the within "
         "standard deviation only 2,991.20. Most of the variation is therefore between countries, which matters "
         "because fixed-effects models use only the within part."),
        ("h2", "Why panels help: unobserved heterogeneity"),
        ("p",
         "The main problem panel data solve is <b>omitted variable bias due to unobserved heterogeneity</b>. "
         "Entities have individual characteristics that may influence the predictors and the outcome: the "
         "business practices of a company may affect its stock price or spending, and attitudes or policies "
         "toward guns in a state may affect its gun violence. Such variables are usually unavailable or hard to "
         "measure. If they are correlated with the predictors and left out, a simple regression is biased. Panel "
         "data control for two kinds. Variables that differ across entities but do not change over time "
         "(cultural factors, business practices) are controlled by <b>entity fixed effects</b>. Variables that "
         "change over time but are the same for all entities (national policies, federal regulations, "
         "international agreements) are controlled by <b>time fixed effects</b>."),
        ("figure", ("c6_within", 140, "Figure 6.1 · Why fixed effects matter (illustrative data). Each country has its own level, and within each country the slope is 0.30. Pooled OLS mixes differences between countries with changes within countries and reports a steeper slope. Fixed effects compare each country only with itself.")),
        ("h2", "The fixed-effects model"),
        ("p",
         "The <b>fixed-effects (FE) model</b> is also called the covariance model, within estimator, individual "
         "dummy variable model or least squares dummy variable (LSDV) model. The entity FE model is "
         "Y<sub>it</sub> = α<sub>i</sub> + βX<sub>it</sub> + u<sub>i</sub> + e<sub>it</sub>, where "
         "α<sub>i</sub> is an unknown intercept for each entity (n entity-specific intercepts), X<sub>it</sub> "
         "are the predictors, u<sub>i</sub> is the within-entity error term and e<sub>it</sub> the overall error "
         "term. Adding δ<sub>t</sub>, a coefficient for each time period, gives the <b>entity and time</b> (two-way) "
         "FE model. FE assumes that an entity’s own characteristics may be correlated with its predictors (this "
         "is why we control for them), but that one entity’s fixed effect is not correlated with another’s."),
        ("p",
         "β is read as follows: <i>for a given entity</i>, when a predictor changes by one unit over time, the "
         "outcome changes by β units. β is a common effect across entities, controlling for individual (and, in "
         "the two-way model, time) heterogeneity. When both variables are logged, β is an <b>elasticity</b>: a "
         "1% increase in X over time goes with a β% change in Y. Because FE controls for all time-invariant "
         "differences between entities, its coefficients cannot be biased by omitted stable characteristics such "
         "as culture, religion, gender or race. The price, as Kohler and Kreuter explain, is that FE models "
         "cannot study time-invariant causes: technically, such characteristics are perfectly collinear with the "
         "entity dummies; substantively, FE models study the causes of change within an entity, and a constant "
         "characteristic cannot cause change. FE also removes only <i>stable</i> hidden factors; a hidden factor "
         "that changes within a unit over time, such as a new manager, can still bias β."),
        ("h2", "Reading fixed-effects output"),
        ("p",
         "The command <i>xtreg ln_gdppc ln_trade ln_labor, fe robust</i> regresses logged GDP per capita on "
         "logged trade and logged labor force with country fixed effects; <i>robust</i> gives standard errors "
         "that are robust to heteroskedasticity and here clustered by the 126 countries. Read the output from top "
         "to bottom. The header shows the number of rows (2,772), the number of entities (126) and 22 "
         "observations per group. <b>Prob &gt; F</b> = 0.0000 for F(2, 125) = 87.57 tests whether all "
         "coefficients are jointly different from zero; below .05 the model is acceptable."),
        ("p",
         "There are three R² values. <b>Within</b> R² (0.6267) shows how well the model explains change inside "
         "countries; this is the relevant one for FE. <b>Between</b> (0.3872) and <b>overall</b> (0.3906) refer "
         "to differences across countries and to the pooled data. <b>corr(u_i, Xb)</b> = 0.1067 shows the "
         "correlation between the entity errors and the predictors, which FE allows. In the coefficient table, "
         "each p-value tests whether that coefficient differs from zero. ln_trade = 0.3604 (robust SE 0.0737, "
         "t = 4.89, p &lt; .001, 95% CI 0.215 to 0.506): when a country’s trade rises by 1% over time, its GDP "
         "per capita rises by about 0.36%. ln_labor = 0.0532 (p = .742) is not significant. At the bottom, "
         "sigma_u = 1.1156 is the standard deviation of the entity effects u<sub>i</sub>, sigma_e = 0.1099 the "
         "standard deviation of the overall error e<sub>it</sub>, and <b>rho</b> = σ<sub>u</sub>² / "
         "(σ<sub>u</sub>² + σ<sub>e</sub>²) = 0.99 is the intraclass correlation: 99% of the variance in the "
         "outcome is due to differences across countries."),
        ("p",
         "Adding year dummies (<i>xtreg ln_gdppc ln_trade ln_labor i.year, fe robust</i>) gives the two-way "
         "model, with F(23, 125) = 34.28 and within R² = 0.7083. Trade falls to 0.2401 (SE 0.0695, t = 3.45, p "
         "= .001) and labor becomes −0.2959 (SE 0.0811, t = −3.65, p &lt; .001). Common global shocks, which "
         "the year dummies now absorb, were partly driving the earlier estimates. The year coefficients show "
         "these shocks, for example 2001 = 0.0120 (p = .006) relative to 2000. Using lagged predictors "
         "(<i>L1.ln_trade L1.ln_labor</i>) asks whether last year’s values predict this year’s GDP, which "
         "reduces worries that GDP drives trade rather than the reverse. The sample drops to 2,646 rows because "
         "the first year has no lag; lagged trade is 0.3386 (p &lt; .001), lagged labor 0.0581 (p = .711), "
         "within R² = 0.6054 and rho ≈ .99."),
        ("p",
         "The user-written command <i>reghdfe</i> gives the same coefficients: <i>reghdfe ln_gdppc ln_trade "
         "ln_labor, absorb(country1) vce(cluster country1)</i> reproduces 0.3604 and 0.0532 with within R² = "
         "0.6267, and <i>absorb(country1 year)</i> reproduces the two-way results (0.2401 and −0.2959). Its "
         "ordinary R² (0.9943) is high because it includes the fixed effects; adjusted R² corrects for the number "
         "of variables. Its within R² for the two-way model (0.3050) differs from xtreg’s (0.7083) because the "
         "year effects are absorbed rather than counted as predictors. Use reghdfe when controlling for several "
         "sets of fixed effects or when xtreg, fe cannot run because there are too many panels; type <i>xtset "
         "country1 year</i> before using lags in it. The <b>LSDV</b> approach runs ordinary regression with a "
         "dummy for every country (<i>reg ln_gdppc ln_trade ln_labor bn.country1, vce(cluster country1) "
         "hascons</i>) and gives the same coefficients again. <i>outreg2</i> places the three versions side by "
         "side in one Word table, with rows such as “Country FE: YES”."),
        ("p",
         "Comparing OLS without and with fixed effects shows why FE matters. Pooled OLS fits one line through all "
         "2,772 points and mixes differences between countries with changes within them. With country dummies, "
         "each country gets its own line with its own intercept, and the slope is estimated only from movements "
         "along those lines. A plot of the predicted values per country next to the pooled line shows that the "
         "two slopes can be quite different."),
        ("h2", "The random-effects model"),
        ("p",
         "The <b>random-effects (RE) model</b>, also called the random intercept or partial pooling model, assumes "
         "that the variation across entities is random and <i>uncorrelated</i> with the predictors. Greene "
         "stresses that the crucial distinction between fixed and random effects is whether the unobserved "
         "individual effect contains elements that are correlated with the regressors, not whether these effects "
         "are random. The model is Y<sub>it</sub> = α + βX<sub>it</sub> + γZ<sub>i</sub> + u<sub>i</sub> + "
         "e<sub>it</sub>, where Z<sub>i</sub> are time-invariant variables. Use RE if you believe differences "
         "across entities influence the outcome but are not correlated with the predictors. Its advantages are "
         "that time-invariant variables such as gender can be included (in FE they are absorbed by the "
         "intercept), that it is more efficient, and that inferences can be generalized beyond the sample. Its "
         "risk is that you must specify the entity characteristics yourself, and those that are unavailable lead "
         "to omitted variable bias."),
        ("p",
         "<i>xtreg ln_gdppc ln_trade ln_labor, re robust</i> gives Wald χ²(2) = 192.71 (p &lt; .001), within R² "
         "= 0.6110, between R² = 0.7295 and overall R² = 0.7212, with corr(u_i, X) = 0 assumed. ln_trade = "
         "0.4176 (z = 5.49, p &lt; .001) and ln_labor = −0.1598 (p = .223); rho = 0.93. The RE coefficient is an "
         "average effect over time and across entities: when trade increases on average by 1%, GDP per capita "
         "changes by 0.42%."),
        ("h2", "Choosing the model and testing assumptions"),
        ("p",
         "Use fixed effects whenever there is a clear reason to think that each entity’s own characteristics "
         "affect the regressors. Macroeconomic data on countries are a typical case: a country’s government type, "
         "political environment, culture and public policies plausibly shape both its trade and its GDP. Use "
         "random effects when those characteristics are believed to be unrelated to the regressors. The "
         "<b>Hausman test</b> checks this formally. Run the FE model and type <i>estimates store fixed</i>, run "
         "the RE model and type <i>estimates store random</i>, then <i>hausman fixed random, sigmamore</i>. The "
         "null hypothesis is that the entity effects are not correlated with the regressors, so RE is consistent "
         "and efficient; FE is consistent in either case. If the FE and RE coefficients differ systematically "
         "(here 0.3604 versus 0.4176 for trade), the null is rejected. In the example χ²(2) = 484.43, p &lt; "
         ".001, so fixed effects are used. The table summarizes this and the other diagnostic tests."),
        ("caption", "Panel tests: what each one asks and what to do (results from the GDP example)"),
        ("table", ([
            ["Test (Stata)", "Null hypothesis", "If p &lt; .05", "GDP example"],
            ["Hausman (hausman fixed random)", "Unit effects not correlated with X (RE is fine)", "Use fixed effects", "χ²(2) = 484.43, p &lt; .001: FE"],
            ["testparm i.year", "All year effects are jointly zero", "Add time fixed effects", "F(21, 125) = 4.44, p &lt; .001"],
            ["Breusch–Pagan LM (xttest0)", "No panel effect: Var(u) = 0 (pooled OLS is fine)", "Use RE rather than OLS", "χ̄² = 19,981.51, p &lt; .001"],
            ["B-P LM independence (xttest2)", "Residuals not correlated across units", "Cross-sectional dependence", "χ²(7875) = 73,886.2, p &lt; .001"],
            ["Pesaran CD (xtcsd, pesaran abs)", "Residuals not correlated across units", "Driscoll–Kraay errors (xtscc)", "9.266, p &lt; .001"],
            ["Modified Wald (xttest3)", "Constant error variance across units", "Use robust standard errors", "χ²(126) = 3.3 × 10⁵, p &lt; .001"],
            ["Wooldridge (xtserial)", "No first-order autocorrelation", "Cluster or correct errors", "F(1, 125) = 289.85, p &lt; .001"],
        ], [42, 50, 40, 44], None)),
        ("p",
         "Each test is read the same way: if p &lt; .05, reject the null and take the action in the third "
         "column. <i>testparm i.year</i>, run after the two-way FE model, is a joint F-test that all year "
         "coefficients equal zero; here it is rejected, so time fixed effects are needed. The Breusch–Pagan "
         "Lagrange multiplier test (<i>xttest0</i>, run after RE) decides between RE and simple OLS; its null is "
         "that the variance across entities is zero, meaning no panel effect, and rejecting it means RE is "
         "preferred to OLS. Two tests check <b>cross-sectional dependence</b> (contemporaneous correlation), "
         "which means that the residuals of different countries are correlated, for example because of a shared "
         "crisis; it can bias test results. Following Baltagi, it is mainly a problem in macro panels with long "
         "time series (over 20–30 years). Both tests reject independence here (the Pesaran average absolute "
         "correlation is 0.588), and Hoechle suggests Driscoll–Kraay standard errors in that case. The modified "
         "Wald test shows <b>heteroskedasticity</b> (unequal error variances across countries), which is handled "
         "with the <i>robust</i> option (Huber/White or sandwich standard errors). The Wooldridge test shows "
         "<b>serial correlation</b>, meaning that errors are correlated over time within a country; it makes "
         "standard errors too small and R² too high. Like cross-sectional dependence, it matters in long macro "
         "panels and much less in micro panels with a few waves. In practice, cluster standard errors by unit."),
        ("h2", "Reporting and limitations"),
        ("p",
         "A results section reports the choices and the main estimates in plain words, for example: “We estimate "
         "two-way fixed-effects models with country and year effects and standard errors clustered by country. "
         "The Hausman test (χ² = 484.43, p &lt; .001) rejects random effects, and the year dummies are jointly "
         "significant (F = 4.44, p &lt; .001). A 1% increase in trade is associated with a 0.24% increase in GDP "
         "per capita within countries (p = .001).” Each sentence answers a question a reviewer would ask: which "
         "model, why, which errors, and what the effect means. The main limitations to mention are that FE "
         "cannot estimate stable characteristics, that time-varying hidden factors and reverse causality can "
         "still bias results (lags only reduce this worry), and that panel attrition can make the sample "
         "selective."),
        ("p",
         "The assigned paper, Chatterjee and Hambrick (2007), follows CEOs and their firms over several years. "
         "CEO narcissism is measured without asking the CEO, using unobtrusive indicators: the size of the CEO’s "
         "photo in annual reports, the CEO’s prominence in press releases, the use of first-person singular "
         "pronouns (“I”, “me”) in interviews, and the CEO’s pay relative to the second-highest-paid executive. "
         "The study finds that narcissistic CEOs choose bolder strategies and produce more extreme and less "
         "stable performance."),
        ("terms", [
            ("Long form", "Data layout with one row per unit and period, variables in columns."),
            ("Within variation", "Change inside the same unit over time; what fixed-effects models use."),
            ("Fixed effects", "Unit (and/or time) intercepts that absorb stable unobserved differences."),
            ("Random effects", "Treats unit differences as random and unrelated to X; more efficient if true."),
            ("Hausman test", "Tests whether FE and RE estimates differ; p &lt; .05 means use FE."),
            ("rho", "Share of the outcome’s variance that comes from differences between units."),
        ]),
        ("remember",
         "Panels turn a snapshot into a film. Fixed effects compare each unit with itself and remove stable "
         "hidden differences; justify FE versus RE with the Hausman test, and always state which fixed effects "
         "and which standard errors you used."),
    ],
}

CHAPTERS_OUT = [ch4, ch5, ch6]
