ch10 = {
    "title": "Chapter 10 · Event studies",
    "topics": "Session 10 · what an event study is, efficient markets and the Grossman–Stiglitz paradox, FFJR (1969), "
              "the seven steps, estimation and event windows, normal and abnormal returns, the market model, "
              "aggregation into CAR, testing, design choices, econometric problems",
    "blocks": [
        ("p", "Imagine that a listed company announces at 10 a.m. that hackers have stolen its customer data. By the "
              "end of the day its share price is down 3%. On the same day, however, the whole stock market fell by 2%. "
              "How much of the 3% fall was caused by the news? An <b>event study</b> is the method that answers this "
              "kind of question."),
        ("p", "An <b>event</b> is the public announcement of a corporate action or of news about a firm. Usually the "
              "action is voluntary, meaning that managers chose to do it. Typical examples are a merger, a security "
              "issue, an earnings announcement, a new investment, a stock split or a new product launch. An <b>event study</b> is an econometric procedure that isolates the impact of the event on the "
              "stock price, and therefore on firm value. The seminal papers are Fama, Fisher, Jensen and Roll (1969), "
              "usually called FFJR, and Brown and Warner (1980, 1985). MacKinlay (1997), published in the <i>Journal "
              "of Economic Literature</i>, is the standard review of the method."),
        ("h2", "Why stock prices can measure the effect of news"),
        ("p", "The event study rests on the <b>efficient market hypothesis (EMH)</b>. It says that stock prices fully "
              "and accurately reflect available information. The reason is competition: as soon as information "
              "becomes available, many market participants analyze it and trade on it, and their trading moves the "
              "price until no easy profit is left. If this is true, the price change around an announcement is a "
              "direct measure of how the market values the news; there is no need to wait years to see whether a "
              "merger created value."),
        ("p", "The EMH also explains why stock prices look random. Prices react to information, and new information "
              "arrives at random (otherwise it would not be new). Therefore price changes are random. This is called "
              "a <b>random walk</b>. Strictly speaking, prices follow a <b>submartingale</b>: the expected price rises "
              "slowly over time (investors expect a positive return), and actual prices move randomly around this "
              "upward trend."),
        ("p", "There are three forms of the EMH. The <b>weak form</b> says that prices reflect all information in past "
              "stock prices, so you cannot earn extra returns by studying price charts. The <b>semi-strong form</b> "
              "says prices reflect all public information, such as annual reports and news. The <b>strong form</b> "
              "says prices reflect all information, including private information known only to insiders. Event "
              "studies rely on the semi-strong form: a public announcement should be priced around the announcement "
              "day."),
        ("p", "Market efficiency matters for business and corporate finance. If the market sees through managers' "
              "actions, it helps to reduce agency problems, because bad decisions are punished by a falling share "
              "price. For investors it implies that it is impossible to \u201cbeat the market\u201d consistently. "
              "The <b>Grossman–Stiglitz paradox</b> points to a logical problem. If a market were perfectly "
              "efficient, prices would contain all information, so no investor would pay to collect and analyze "
              "information. But if everyone \u201cfree-rides\u201d on prices, prices lose their source of fresh "
              "information and stop being efficient. In short: for a market to be efficient, investors must pay "
              "costs to collect information, yet if it is truly efficient, they lose the motivation to do so."),
        ("h2", "The original study: FFJR (1969)"),
        ("p", "Fama, Fisher, Jensen and Roll published \u201cThe Adjustment of Stock Prices to New Information\u201d "
              "in the <i>International Economic Review</i> (vol. 10, pp. 1–21, February 1969). They studied stock "
              "splits. A stock split (for example, one old share becomes two new shares) does not change the firm's "
              "cash flows, but it may carry information, because firms often split after good performance and "
              "before raising dividends. FFJR asked whether prices adjust to this information, which made the study "
              "a test of market efficiency. Their design of comparing actual returns with expected returns over the "
              "days around the event became the template for later event studies."),
        ("h2", "The seven steps of an event study"),
        ("p", "MacKinlay (1997) describes seven steps. <b>Step 1, event definition</b>: the researcher defines the "
              "event of interest (for example, announcements of data breaches) and the event window, the period over "
              "which its effect on prices will be examined. Every later choice depends on this. <b>Step 2, firm "
              "selection</b>: the researcher sets criteria for entering the sample, such as availability of price "
              "data, and describes the sample, because it limits how far results generalize."),
        ("p", "<b>Step 3, measuring normal and abnormal returns</b>: the abnormal return is the actual return minus "
              "the normal return, where the normal return is the return we would expect if the event had not "
              "occurred. <b>Step 4, estimation procedure</b>: the parameters of the normal-return model are estimated "
              "over an estimation period, usually before the event, so that the event itself does not influence the "
              "estimate. <b>Step 5, testing procedure</b>: the researcher states the null hypothesis (the event has "
              "no effect), decides how to aggregate the abnormal returns across firms and days, and chooses the "
              "statistical tests. <b>Step 6, empirical results</b>: results are reported with diagnostics, such as "
              "sample size and possible violations of assumptions. <b>Step 7, interpretation and conclusions</b>: the researcher explains "
              "the economic meaning of the event for firm value and discusses competing explanations."),
        ("h2", "Questions to ask about the event"),
        ("p", "Four questions decide how strong an event study can be. First, exactly when did the news hit the "
              "market: at 11:15 a.m., today, this week or this month? The more precise the answer, the shorter the "
              "event window can be, and the more powerful the analysis, because fewer unrelated price movements are "
              "mixed into the measurement. Second, was the event partly anticipated through rumors, leaks or "
              "analysts' predictions? If investors already expected the news, part of the price reaction happened "
              "before the announcement, so the measured effect is smaller. The less the event is anticipated, the "
              "more powerful the study."),
        ("p", "Third, was the event voluntary, meaning that managers had a choice? Voluntary events, such as deciding "
              "to issue shares, reveal more of managers' private information about the firm, so the market reaction "
              "can be interpreted as a signal. Fourth, does the event trigger future events? A merger may trigger an "
              "antitrust complaint; an initial tender offer may trigger a competing bid; an initial public offering "
              "(IPO) may be followed by a seasoned (second) equity offering (SEO). When an event triggers others, the "
              "price reaction also prices what will follow. The fewer the triggering events, the easier the "
              "interpretation."),
        ("h2", "The timeline: estimation, event and post-event windows"),
        ("p", "Returns are indexed in <b>event time</b>, not calendar time. Day 0 is the event date for each firm, "
              "even if the firms' announcements happened in different years. The timeline is divided by four points "
              "T<sub>0</sub> &lt; T<sub>1</sub> &lt; T<sub>2</sub> &lt; T<sub>3</sub>. The <b>estimation window</b> "
              "runs from T<sub>0</sub>+1 to T<sub>1</sub>, so its length is L<sub>1</sub> = T<sub>1</sub> − "
              "T<sub>0</sub>. It lies before the event so that the news cannot \u201ccontaminate\u201d the estimate "
              "of normal behavior. The <b>event window</b> runs from T<sub>1</sub>+1 to T<sub>2</sub> (length "
              "T<sub>2</sub> − T<sub>1</sub>) and is set around day 0, for example (0, +1) or (−1, 0, +1). Including "
              "the day before and after allows for news that leaked a little early or was announced after the market "
              "closed. A <b>post-event window</b> (T<sub>2</sub> to T<sub>3</sub>) is sometimes added."),
        ("p", "The length of the event window depends on whether the researcher studies short-run or long-run "
              "effects. A common short-run window covers ten trading days before the event up to ten trading days "
              "after (t = −10, −9, …, 0, …, +9, +10), and the analysis can be done separately for each day. Long-run "
              "windows can cover a month, a year or even several years after the event. MacKinlay (1997) shows that "
              "the power of event studies to detect abnormal performance is much greater with daily data than with "
              "monthly, quarterly or annual data, because a daily window contains less unrelated noise. Intraday data "
              "are even finer, but they are full of <b>microstructure noise</b> (price jumps caused by the mechanics "
              "of trading, such as the bid–ask spread), so they are rarely used."),
        ("p", "For the estimation window, Armitage (1995) suggests about 100 to 300 days for daily data and 24 to 60 "
              "months for monthly data. A longer window gives more precise estimates of normal returns, but if it "
              "goes too far back, the firm's risk may have changed."),
        ("figure", ("c10_timeline", 150, "Figure 10.1 · The event-study timeline in event time. Normal returns are estimated in a window before the event, so the news cannot contaminate them; abnormal returns are measured in the event window around day 0.")),
        ("h2", "Normal returns: four models"),
        ("p", "To find the effect of the event we must separate it from unrelated price movements. Suppose a firm is "
              "announced as a new member of a stock index and its price rises 4% that day. If the prices of all "
              "other stocks also rose 4%, it would be wrong to say that the announcement caused the increase. The "
              "<b>normal return</b> (also called the expected return) is the benchmark that removes such general "
              "movements. There are four common ways to compute it."),
        ("p", "The <b>constant mean return model</b> is the simplest. The expected return of stock i is its average "
              "return over the estimation window: R<sub>it</sub> = μ<sub>i</sub> + ξ<sub>it</sub>, with "
              "E(ξ<sub>it</sub>) = 0 and var(ξ<sub>it</sub>) = σ²<sub>ξi</sub>. It usually uses nominal daily "
              "returns; with monthly data both nominal and real (inflation-adjusted) returns are used. The "
              "<b>market-adjusted model</b> subtracts the return on a market index on day t from the stock's return. "
              "This removes general market movements in a rough way and is the same as assuming that the stock's "
              "beta equals one."),
        ("p", "The <b>market model</b> is the most common approach. For each firm, the researcher runs a regression "
              "in the estimation window of the stock's return on a constant and the market return: R<sub>it</sub> = "
              "α<sub>i</sub> + β<sub>i</sub>R<sub>mt</sub> + ε<sub>it</sub>, with E(ε<sub>it</sub>) = 0 and "
              "var(ε<sub>it</sub>) = σ²<sub>εi</sub>. The market is usually proxied by a broad stock index such as "
              "the FTSE All-Share or the S&amp;P 500. The coefficient β<sub>i</sub> shows how strongly the stock "
              "moves with the market. The expected return on any day of the event window is then α̂<sub>i</sub> + "
              "β̂<sub>i</sub>R<sub>mt</sub>, using the actual market return that day. Extra factors such as firm "
              "size can be added (as in the Fama–French three-factor model), but the gains from such multifactor "
              "models are limited."),
        ("p", "The fourth approach uses a <b>control portfolio</b>: a group of firms that are as similar as possible "
              "to the event firm, matched on firm size, beta, industry, book-to-market ratio and so on. The return on "
              "this portfolio is used as the expected return."),
        ("h2", "Abnormal returns and the null hypothesis"),
        ("p", "The <b>abnormal return (AR)</b> is AR<sub>it</sub> = R<sub>it</sub> − E(R<sub>it</sub> | "
              "X<sub>t</sub>), where X<sub>t</sub> is the information used for the normal return. With the market "
              "model, AR<sub>it</sub> = R<sub>it</sub> − α̂<sub>i</sub> − β̂<sub>i</sub>R<sub>mt</sub>. Here is an "
              "illustrative example with invented numbers. In the estimation window a firm has α̂ = 0.02% and β̂ = "
              "1.2. On the announcement day the market falls 2% and the stock falls 3%. The expected return is 0.02% "
              "+ 1.2 × (−2%) = −2.38%. The abnormal return is −3% − (−2.38%) = −0.62%. So only about 0.6 percentage "
              "points of the fall can be attributed to the news; the rest reflects the market and the stock's high "
              "beta."),
        ("p", "The null hypothesis H<sub>0</sub> is that the event has no impact. Under H<sub>0</sub>, abnormal "
              "returns are jointly normal with mean zero: AR<sub>iτ</sub> ~ N(0, σ²(AR<sub>iτ</sub>)). The variance "
              "has two parts: σ²(AR<sub>iτ</sub>) = σ²<sub>εi</sub> + (1/L<sub>1</sub>)[1 + (R<sub>mτ</sub> − "
              "μ̂<sub>m</sub>)² / σ̂²<sub>m</sub>]σ²<sub>εi</sub>. The first part is the normal day-to-day noise of "
              "the stock. The second part is extra uncertainty because α and β were estimated rather than known; it "
              "becomes small when the estimation window L<sub>1</sub> is long, which is one reason for using a long "
              "estimation window."),
        ("h2", "Aggregating abnormal returns into CAR"),
        ("p", "One firm's abnormal return on one day is very noisy, so abnormal returns are aggregated across firms "
              "(rows 1 to N) and over the days of the event window (columns). The first way is to average across firms for each day and then "
              "add up over time. The <b>average abnormal return</b> on day τ is AAR<sub>τ</sub> = (1/N) "
              "Σ<sub>i</sub> AR<sub>iτ</sub>, with variance var(AAR<sub>τ</sub>) = (1/N²) Σ<sub>i</sub> "
              "σ²<sub>εi</sub>. Adding these averages from day τ<sub>1</sub> to τ<sub>2</sub> gives the "
              "<b>cumulative average abnormal return</b>, CAAR(τ<sub>1</sub>, τ<sub>2</sub>) = Σ<sub>τ</sub> "
              "AAR<sub>τ</sub>, whose variance is the sum of the daily variances."),
        ("p", "The second way is to add up over time for each firm first, giving each firm's <b>cumulative abnormal "
              "return</b> CAR<sub>i</sub>(τ<sub>1</sub>, τ<sub>2</sub>) = Σ<sub>τ</sub> AR<sub>iτ</sub>, and then "
              "average the CARs across firms. Both ways give the same mean. The test statistic is the mean CAR "
              "divided by its standard deviation, compared with the standard normal (or t) distribution. If, for "
              "example, the mean CAR over (−1, +1) is −1.5% with a t-value of −3.2 (illustrative numbers), the "
              "researcher concludes that the event significantly reduced firm value by about 1.5% on average over "
              "three days. A plot of CAAR against event time is usually shown; an efficient market predicts a jump "
              "at day 0 and a flat line afterwards."),
        ("h2", "Organizing the study and the main econometric problems"),
        ("p", "Following MacKinlay (1997) and Dwyer (2001), who asked \u201cwhat makes something an event?\u201d, a "
              "study is organized as follows: define the event and the market response predicted by theory; choose "
              "the firms and exact event dates (the choice of firms can strongly affect results); remove firms with "
              "confounding events; compute and graph the abnormal returns; test their significance; and check "
              "robustness with different windows."),
        ("p", "McWilliams and Siegel (1997), \u201cEvent Studies in Management Research: Theoretical and Empirical "
              "Issues\u201d (<i>Academy of Management Journal</i>, 40(3), 626–657), list the critical problems that "
              "management researchers often ignore. <b>Outliers</b>: one extreme firm can drive the mean, so "
              "identify outliers and test sensitivity without them. <b>Confounding "
              "effects</b>: if a firm announced earnings or a lawsuit in the same window, the abnormal return mixes "
              "two pieces of news. <b>Market efficiency</b>: the whole method assumes that markets are efficient, "
              "which may not hold in every market. <b>Sample size</b>: small samples give weak tests, and the normal "
              "approximation may fail. <b>Window length</b>: long windows let in more confounding events and must be "
              "justified. <b>Explaining the abnormal returns</b>: CARs are often regressed on firm characteristics; "
              "a poor fit may signal confounding events, which should be modeled or removed."),
        ("p", "Common mistakes include using a date that is not when the news first became public, letting the "
              "estimation window overlap the event, and reporting a significant CAR without theory. An example of the method in "
              "management is the assigned paper by Martin, Borah and Palmatier (2017), which uses event-study logic "
              "to show how data breaches and firms' data privacy practices affect customers and firm value."),
        ("terms", [
            ("Event", "A public announcement of a corporate action or news, such as a merger or stock split."),
            ("Efficient market hypothesis", "Prices quickly and fully reflect available information; weak, semi-strong and strong forms."),
            ("Estimation window", "The period before the event used to estimate normal returns, so the news does not contaminate them."),
            ("Event window", "The days around the announcement (day 0) over which abnormal returns are measured."),
            ("Market model", "R<sub>it</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>mt</sub> + ε<sub>it</sub>; gives each firm's expected return."),
            ("Abnormal return (AR)", "Actual return minus the normal return expected without the event."),
            ("CAR", "Cumulative abnormal return: abnormal returns added up over the event window."),
        ]),
        ("remember", "An event study measures how news changes firm value by comparing actual returns with normal "
                     "returns estimated before the event, usually with the market model. Abnormal returns are averaged "
                     "across firms and summed over a short, justified window, and the mean CAR is tested against zero. "
                     "Use daily data, a precise event date and clean samples free of confounding news."),
    ],
}

ch11 = {
    "title": "Chapter 11 · Qualitative research and grounded theory",
    "topics": "Session 11 · what qualitative research is, qualitative versus quantitative, validity and reliability, "
              "action research, case study, ethnography, historical research, grounded theory (origin, three schools, "
              "process, three-stage coding, four techniques, quality criteria, misuse)",
    "blocks": [
        ("p", "Why do former leaders still shape an organization years after they have left? Before anyone can measure "
              "such influence with a questionnaire, someone must find out what it is, how people experience it and "
              "which words they use for it. This kind of open, meaning-centered inquiry is the territory of "
              "<b>qualitative research</b>. It is often called <b>interpretive research</b>, because it tries to "
              "interpret phenomena in terms of the meanings people bring to them. Its methods rely heavily on "
              "\u201cthick\u201d verbal descriptions: detailed accounts of what people said and did in a particular "
              "social setting, together with the context that makes those actions meaningful."),
        ("p", "Kirk and Miller (1986) describe qualitative research as \u201ca particular tradition in social science "
              "that fundamentally depends on watching people in their own territory and interacting with them in "
              "their own language, on their own terms.\u201d It is useful for describing or answering questions about "
              "particular, local events or contexts, and the perspectives of a group of participants toward events, "
              "beliefs or practices. It is especially helpful for exploring a complex area about which little is "
              "known. For a long time it had a weaker reputation. Holman (1993) observed that quantitative researchers "
              "have generally seen qualitative inquiry as \u201cless rigorous or objective, less generalizable, and "
              "hence less meritorious.\u201d For this reason the analysis of qualitative data can and should be done "
              "with explicit, systematic and reproducible methods."),
        ("h2", "Qualitative and quantitative approaches compared"),
        ("caption", "Qualitative versus quantitative research"),
        ("table", ([
            ["", "Qualitative", "Quantitative"],
            ["Questions answered", "Why? How?", "How many? When? Where?"],
            ["Phase of research", "Formative, earlier phases", "Tests hypotheses, later phases"],
            ["Data", "\u201cRich\u201d and time-consuming to analyze", "More efficient, but may miss contextual detail"],
            ["Design", "May emerge as the study unfolds", "Decided in advance"],
            ["Reasoning", "Inductive", "Deductive"],
            ["Sampling method", "Theoretical", "Statistical"],
            ["Main strength", "Validity", "Reliability"],
        ], [38, 68, 69], None)),
        ("p", "The table compares the two approaches line by line. Qualitative research answers <i>why</i> and "
              "<i>how</i> questions, for example why employees resist a new system. Quantitative research answers "
              "<i>how many, when</i> and <i>where</i>, for example how many employees use the system each week. "
              "Qualitative work is usually <b>formative</b>: it comes early, when concepts are still unclear, and "
              "produces ideas and preliminary questions that later quantitative studies can test. Its data are rich "
              "(long transcripts, field notes, documents) and slow to analyze, while quantitative data are efficient "
              "to process but may lose the context that explains a number."),
        ("p", "The design of a qualitative study may change while it unfolds: if early interviews reveal an "
              "unexpected theme, the researcher can follow it. A quantitative design is fixed in advance so that the "
              "test is fair. Qualitative reasoning is <b>inductive</b>, moving from specific observations to general "
              "statements; quantitative reasoning is <b>deductive</b>, moving from a theory to hypotheses that are "
              "tested with data. Qualitative studies use <b>theoretical sampling</b>, choosing cases that help develop "
              "ideas, while quantitative studies use <b>statistical sampling</b>, choosing cases that represent a "
              "population. Finally, the main strength of qualitative research is <b>validity</b> (a true and full "
              "picture of the constructs studied), and the main strength of quantitative research is "
              "<b>reliability</b> (consistent results that others can replicate)."),
        ("p", "Both approaches seek reliable and valid results, but they stress different sides. In quantitative work, "
              "reliability means that data are consistent or stable, shown by the ability to replicate the findings. "
              "In qualitative work, validity is paramount: the data must represent a true and full picture of the "
              "constructs being studied. The choice between the two is guided first by the research question and "
              "also by the situation, such as access, time and resources. The approaches are complementary rather "
              "than rivals, and research is often more complete when both are used. Each requires resources and "
              "time, and qualitative methods can be adapted for rapid analysis when needed."),
        ("h2", "Five families of qualitative methods"),
        ("p", "<b>Action research</b> is research directed at improving a practitioner's own practice by doing or "
              "changing something and studying the result. For example, a manager introduces a new feedback routine "
              "in her team, observes what happens, adjusts it and observes again. The researcher is part of the "
              "change, not a distant observer."),
        ("p", "A <b>case study</b> examines the characteristics of a particular entity, phenomenon or person. It seeks "
              "to understand the complexity and special features of one case, treated as a <b>bounded system</b>: "
              "an entity with clear limits, such as one firm or one project, that is worth close watching. The goal "
              "is to understand and report what makes the case unique, including both its commonalities with and "
              "differences from other cases. Like ethnography, it uses three kinds of fieldwork: <b>asking</b> "
              "(interviews that gather narrative and testimony), <b>watching</b> (observation) and <b>searching</b> "
              "(written records and artifacts). In reporting, the researcher develops a conceptual structure and "
              "looks for patterns, consistencies, repetitions and expressions relevant to the research question. "
              "Chapter 12 explains case study design in detail."),
        ("p", "<b>Ethnography</b> studies the cultural patterns and perspectives of participants in their natural "
              "setting, with the researcher becoming part of that setting. It produces a picture of the \u201cway of "
              "life\u201d of an identifiable group. It comes from anthropology, where it is called \u201cdoing "
              "fieldwork\u201d or \u201cgoing native\u201d, and it is concerned with culture and how people interact. "
              "Ethnography is both a research process and a product; its outcome is an ethnographic account. The "
              "ethnographer is the primary research instrument and usually stays one year or more in the field, long "
              "enough to see a full cycle of activity, such as a whole school year. The researcher must balance "
              "involvement and detachment: the insider view brings familiarity, empathy and identification with the "
              "group, while the outsider view keeps a broad and analytical perspective."),
        ("p", "<b>Historical research</b> uses available data, such as archives, letters and records, to study, "
              "understand and interpret past events. <b>Grounded theory</b> investigates how a theory about a "
              "phenomenon can be derived inductively from, and grounded in, the data of a particular setting. It is "
              "explained in the rest of this chapter."),
        ("h2", "What qualitative researchers have in common"),
        ("p", "Across these methods, qualitative researchers spend a great deal of time in the settings they study "
              "(fieldwork). They rely on themselves as the main instrument of data collection, which brings "
              "subjectivity and intersubjectivity (shared understanding between researcher and participants). They "
              "analyze data through interpretive lenses, use expressive language and voice in their descriptions, "
              "and seek depth through ongoing analysis in successive \u201cwaves of data\u201d. Their work is judged "
              "by believability, trustworthiness, coherence and the logic behind the researcher's interpretations, "
              "rather than by statistical tests."),
        ("p", "The general characteristics are: data are descriptive; the approach is holistic, looking at both "
              "processes and outcomes; data sources are real-world situations; analysis is inductive; and findings "
              "describe meanings from the perspective of the participants. Inductive reasoning develops "
              "generalizations from a limited number of specific observations or experiences. Its weakness is that "
              "the generalization is highly dependent on the number and representativeness of those observations; "
              "a theory built from three unusual interviews may not hold elsewhere."),
        ("h2", "Grounded theory: building theory from the bottom up"),
        ("p", "<b>Grounded theory</b> is a qualitative method in which concepts and categories are developed "
              "inductively from systematically collected data, and their relationships are integrated into a "
              "<b>middle-range theory</b> that explains a social phenomenon. A middle-range theory explains a "
              "specific process in a specific domain (for example, how employees cope with a former leader's "
              "legacy), rather than all of society. The two key words explain the method. <i>Grounded</i> means that "
              "the analysis and conclusions rest on the collected data and are supported by empirical evidence. "
              "<i>Theory</i> means an explanatory structure of developed concepts, categories and their "
              "relationships, not just a description."),
        ("p", "The method was created by the sociologists Barney Glaser and Anselm Strauss, who studied how hospital "
              "staff handled dying patients. They saw that quantitative research relied too much on hypotheses fixed "
              "in advance, while qualitative research mostly stopped at description and lacked a systematic way to "
              "generate theory. Their book <i>The Discovery of Grounded Theory: Strategies for Qualitative "
              "Research</i> (1967) set three goals: to provide a systematic procedure from data to theory, to bridge "
              "the gap between observation and theory building, and to establish the legitimacy of qualitative "
              "research in social science. The core stance follows from this. Usually no hypothesis is set in "
              "advance; theory must come from data, not be deduced beforehand; the aim is new explanation, not mere "
              "description; and data collection and analysis proceed in parallel and alternately."),
        ("h2", "The research process: collecting and analyzing in turn"),
        ("p", "Grounded theory follows a <b>zig-zag</b> between data collection and analysis. The researcher conducts "
              "a first interview and analyzes it at once, producing preliminary categories. A second interview is "
              "then chosen and analyzed, which refines the categories. A third interview makes them more refined, "
              "and so on, until the categories are close to saturated. The cycle is: initial collection, coding and "
              "comparison, theoretical sampling, integration of categories, and saturation. Coding is not left "
              "until all data are gathered. Each new piece of data is compared with existing concepts, and the next "
              "round of sampling is guided by the emerging categories. Collection stops at theoretical saturation, "
              "after which the theory is checked against the data and stated."),
        ("p", "Theoretical sampling begins by selecting new cases that seem similar to those that produced the "
              "concepts already found, so that those concepts can be confirmed and developed; later the researcher "
              "may seek contrasting cases to test the limits of a category."),
        ("h2", "Three-stage coding"),
        ("p", "<b>Open coding</b> breaks the data apart line by line, staying close to the text. The researcher "
              "names initial concepts, merges similar ones into categories, and specifies each category's "
              "properties and dimensions. For an illustrative example, a sentence such as \u201cWe still ask what "
              "the old CEO would have done\u201d might be coded as \u201cimagined consultation\u201d, which becomes "
              "part of a category \u201ckeeping the leader present\u201d, with a dimension of frequency (rare to "
              "daily). <b>Axial coding</b> then relates categories around a main category. Using a coding paradigm, "
              "the researcher maps the causal conditions, the phenomenon, the context, the intervening conditions, "
              "the action and interaction strategies, and the consequences. <b>Selective coding</b> finally abstracts "
              "a <b>core category</b> that ties all categories together, integrates their relationships, and writes "
              "the theoretical framework as a storyline."),
        ("h2", "Four core techniques"),
        ("p", "Four techniques run through the whole study. <b>Constant comparison</b> means repeatedly comparing new "
              "data with existing concepts and categories: within one source, between sources, concept with category "
              "and category with category. It keeps categories sharp and shows where they differ. <b>Theoretical "
              "sampling</b> selects the next participants, sites or events according to the concepts emerging from "
              "analysis, in order to develop their properties, not to pre-test hypotheses or to represent a "
              "population. <b>Memo writing</b> records the researcher's reflections, insights and emerging "
              "assumptions about concepts, categories and relations; memos are the bridge from coding to theory. "
              "<b>Theoretical saturation</b> is the point to stop: new data no longer yield new concepts, categories "
              "or relations. It is saturation of theoretical information, not a fixed number of interviews."),
        ("h2", "Three schools of grounded theory"),
        ("caption", "Three schools of grounded theory"),
        ("table", ([
            ["Dimension", "Classic (Glaser)", "Strauss and Corbin", "Constructivist (Charmaz)"],
            ["Philosophy", "Positivist leaning; theory emerges naturally", "Post-positivist, symbolic interactionist; procedural", "Constructivist, pragmatist; theory co-constructed"],
            ["Coding terms", "Open, selective, theoretical coding", "Open, axial, selective coding", "Initial, focused, theoretical coding"],
            ["Researcher role", "Stay theoretically sensitive; avoid subjective interference", "Actively map category relations via the coding paradigm", "Reflect on own stance; co-construct with participants"],
        ], [30, 48, 48, 49], None)),
        ("p", "After the original book the founders went separate ways. Glaser's classic version leans toward "
              "positivism: theory should emerge naturally from data, and the researcher should stay theoretically "
              "sensitive while avoiding personal interference. Strauss and Corbin (1990) made the method more "
              "procedural, adding axial coding and the coding paradigm. Charmaz (2014) developed a constructivist "
              "version in which theory is co-constructed by researcher and participants, so the researcher must "
              "reflect on his or her own position. A study should state which school it follows, because the coding "
              "terms and the role of the researcher differ."),
        ("h2", "When to use grounded theory, and how it differs from other methods"),
        ("p", "Grounded theory suits situations where existing theory does not explain a process or experience well, "
              "where the focus is a social process, action and interaction rather than a static theme, where the "
              "question is framed as \u201chow\u201d or \u201cthrough what process\u201d, where the goal is a middle-range "
              "theory rather than a summary of themes, and where the phenomenon lacks a mature explanatory framework. "
              "It is less suited to testing whether an existing hypothesis holds, to statistical inference, "
              "population representativeness or large-scale measurement, to describing only the distribution of "
              "themes or the meaning of an experience, and to projects with too little time for repeated rounds of "
              "collection and comparison."),
        ("p", "It also divides work with other qualitative methods. Grounded theory generates a middle-range theory "
              "that explains a process by building relations among categories. <b>Phenomenology</b> derives the "
              "common essence of a lived experience; it describes meaning but does not build a theoretical framework. "
              "Ethnography describes a cultural group's shared patterns through long fieldwork; its focus is holistic "
              "culture and immersion, not theory generation. A case study is an in-depth, multi-source study of one "
              "or a few bounded cases; it does not require bottom-up theory building."),
        ("h2", "Quality criteria, limits and common misuse"),
        ("p", "A solid grounded theory study shows six qualities. <b>Data grounding</b>: every concept, category and "
              "proposition can be traced back to original statements or observations. <b>Conceptual density</b>: "
              "categories have clear properties and dimensions, and their relations are argued, not merely labeled. "
              "<b>Process presentation</b>: the theory explains action and interaction unfolding over time, not a "
              "static classification. <b>Adequate comparison</b>: constant comparison runs throughout, including "
              "deviant and negative cases that might contradict the theory. <b>Reflexive transparency</b>: the "
              "researcher states his or her sensitivity and stance, and coding, memos and integration are traceable. "
              "<b>Theoretical saturation</b>: stopping is based on no new theoretical information, not on a sample "
              "quota."),
        ("p", "The method has inherent limits. It is time-consuming because it needs repeated rounds of collection "
              "and analysis. It yields middle-range theory, so transferability to other contexts is bounded. It "
              "demands high sensitivity and analytical skill from the researcher, and the coexistence of several "
              "schools can make method descriptions blurred. Common misuses are presenting only a coding table with "
              "no relations among categories and no theoretical storyline; forcing the data into a framework chosen "
              "beforehand; stopping at a fixed number of interviews instead of saturation; and treating the method as "
              "a labeling technique while ignoring its epistemological stance. In summary, grounded theory "
              "inductively generates explanatory theory from data through coding, constant comparison, theoretical "
              "sampling, memos and saturation working together, with collection and analysis alternating in a cycle "
              "that moves from concepts to categories to a core category. The assigned paper, Bednar and Brown "
              "(2024), uses this kind of theory building to explain \u201cghostly encounters\u201d with former "
              "organizational members."),
        ("terms", [
            ("Qualitative (interpretive) research", "Research that interprets phenomena through the meanings people give them, using rich verbal data."),
            ("Middle-range theory", "A theory that explains a specific process in a specific domain, not all of society."),
            ("Theoretical sampling", "Choosing the next cases to develop emerging categories, not to represent a population."),
            ("Constant comparison", "Repeatedly comparing new data with existing codes and categories."),
            ("Memo", "A written note on emerging ideas about concepts and relations; the bridge from codes to theory."),
            ("Theoretical saturation", "The point where new data add no new concepts, categories or relations."),
        ]),
        ("remember", "Qualitative research answers how and why questions with rich data, inductive reasoning and "
                     "theoretical sampling, and its strength is validity. Grounded theory turns data into middle-range "
                     "theory through open, axial and selective coding, constant comparison, memos and saturation. A "
                     "good study states its school, shows how every concept traces to data, and explains why it stopped "
                     "collecting."),
    ],
}

ch12 = {
    "title": "Chapter 12 · Case study research",
    "topics": "Session 12 · Yin's definition, when to use a case study, comparison with other strategies, purposes "
              "and traditions, design components, single versus multiple cases, four quality tests, protocol, six "
              "evidence sources, three principles, analysis strategies, reporting, strengths, criticism and pitfalls",
    "blocks": [
        ("p", "How does a firm manage to look different from its competitors and still be accepted as legitimate when "
              "its market keeps changing? A researcher cannot assign firms to conditions in an experiment, and a "
              "survey of hundreds of firms would show correlations but not the process by which managers balance the "
              "two goals. To answer such a question the researcher needs to follow a few firms closely over time. "
              "This is the case study. The standard reference is Robert Yin's book <i>Case Study Research</i> (4th "
              "edition 2009; 6th edition 2018), which organizes the method into six stages: plan, design, prepare, "
              "collect, analyze and share."),
        ("h2", "What a case study is and when to use it"),
        ("p", "Yin defines a case study as \u201can empirical inquiry that investigates a contemporary phenomenon "
              "within its real-life context; when the boundaries between phenomenon and context are not clearly "
              "evident; and in which multiple sources of evidence are used.\u201d In simpler words, it is an in-depth "
              "inquiry into one or a few cases in their real-world setting. It keeps the holistic nature of events, "
              "meaning that people, teams, organizations, decisions and processes are studied together rather than "
              "cut into separate variables. It builds understanding by bringing together several sources of evidence "
              "that point to the same conclusion, which is called <b>triangulation</b>."),
        ("p", "A case study is the right method when four conditions hold. First, the research question asks "
              "<b>how</b> or <b>why</b>: the aim is to explain processes and causal links, not to estimate frequencies "
              "or distributions. Second, the phenomenon is <b>contemporary</b> and is studied as it unfolds in its "
              "actual organizational or social context. Third, the researcher has <b>no control over events</b>: "
              "conditions cannot be manipulated or assigned as in an experiment, so behavior is observed as it "
              "occurs. Fourth, a <b>holistic account</b> is required: the goal is to understand the whole phenomenon "
              "and its context, not to isolate a small number of variables."),
        ("caption", "Case study versus other research strategies"),
        ("table", ([
            ["Strategy", "Researcher control", "Primary focus"],
            ["Experiment", "Controls behavioral events", "Tests causal relations; isolates whether an effect occurs"],
            ["Survey", "No control", "Measures attitudes, frequencies and patterns across a sample"],
            ["Archival analysis", "No control", "Traces historical or longitudinal records that already exist"],
            ["Case study", "No control", "Holistic inquiry into a contemporary \u201chow\u201d and \u201cwhy\u201d in context"],
        ], [35, 45, 95], None)),
        ("p", "The table shows how the case study differs from other strategies. Only the experiment gives the "
              "researcher control over events, which is why it is best for isolating whether an effect occurs. A "
              "survey has no control and measures how often attitudes or behaviors occur across a sample. Archival "
              "analysis also has no control and works with records that already exist, often about the past. The case "
              "study shares the lack of control, but it focuses on a current phenomenon and asks how and why it "
              "happens in its context."),
        ("h2", "Purposes and traditions"),
        ("p", "Case studies serve three purposes. An <b>exploratory</b> case study is a pilot or groundwork for a new "
              "topic: it identifies what to study and generates questions and hypotheses for later research. A "
              "<b>descriptive</b> case study describes a phenomenon and its context in full, mapping its features, "
              "events, actors and meanings. An <b>explanatory</b> case study explains causes and links: it builds or "
              "tests causal and process explanations of why events unfold as they do."),
        ("p", "Three traditions appear in the literature. <b>Yin</b> is positivist and design-oriented: he uses a "
              "structured case protocol and explicit tests of construct validity, internal validity, external "
              "validity and reliability. <b>Eisenhardt</b> (1989; Eisenhardt and Graebner, 2007) uses cases for "
              "inductive theory building: iterative within-case and cross-case analysis yields new, testable theory "
              "grounded in data. <b>Robert E. Stake</b> (1995) is interpretivist: the aim is to understand the "
              "particular case itself. He distinguishes <b>intrinsic</b> cases (studied because the case itself is of "
              "interest), <b>instrumental</b> cases (studied to understand a broader issue) and <b>collective</b> "
              "cases (several cases studied together to understand an issue)."),
        ("h2", "Designing the study"),
        ("p", "The <b>research design</b> is the logic that links the data to be collected to the initial questions, "
              "so that there is a clear logical connection between questions and findings. The design moves from the "
              "research question to a theoretical framework, then to the unit of analysis, the propositions and the "
              "selection of cases. Yin lists five components. The <b>study questions</b>, usually how and why. The "
              "<b>propositions</b>, statements of what the researcher expects, which direct attention to what should "
              "be examined. The <b>unit(s) of analysis</b>, which define what the \u201ccase\u201d is: an "
              "individual, a team, a firm, a decision or a process. The <b>logic linking the data to the "
              "propositions</b>, such as pattern matching. And the <b>criteria for interpreting the findings</b>, "
              "for example how rival explanations will be ruled out."),
        ("p", "Theory plays a central role. A study of inter-organizational partnerships, for example, might draw on "
              "organizational theories of bureaucracy, structure and function, excellence in performance, or "
              "partnerships to build its framework. Case selection is <b>purposive</b>, not random: cases are chosen "
              "because they fit the question and framework, not to represent a population. This is why case studies "
              "aim at <b>analytic generalization</b> (generalizing to a theory, by showing that the theory explains "
              "the case) rather than <b>statistical generalization</b> (generalizing from a sample to a population)."),
        ("h2", "Single versus multiple cases"),
        ("p", "A <b>single-case design</b> is justified in four situations: when the case is a <b>critical test</b> "
              "of an established theory (if the theory fails here, it fails); when it is <b>revelatory</b>, giving "
              "access to a phenomenon that was previously inaccessible; when it is an <b>extreme, deviant or "
              "unique</b> case; or when it is a <b>typical</b> case that reveals ordinary conditions. A "
              "<b>multiple-case design</b> uses <b>replication logic</b>: each case is treated like a repeated "
              "experiment. <b>Literal replication</b> chooses a case expected to give similar results; "
              "<b>theoretical replication</b> chooses a case expected to give contrasting results for predictable "
              "reasons. Multiple cases give stronger cross-case inference and better external generalization, and "
              "they allow comparison and contrast across settings, but they need more time, access and resources. "
              "The comparative case method is a distinctive form of multiple-case study."),
        ("h2", "Four tests of design quality"),
        ("p", "<b>Construct validity</b> means identifying correct operational measures for the concepts studied. "
              "The problem is that case evidence can be subjective. The tactics are to use multiple sources of "
              "evidence, establish a chain of evidence, and have key informants review the draft report. "
              "<b>Internal validity</b> means establishing a causal relationship, in which certain conditions lead to "
              "other conditions. It is mainly a concern for explanatory case studies, where the researcher makes "
              "inferences about events not directly observed. The tactics are pattern matching, explanation building, "
              "addressing rival explanations and using logic models."),
        ("p", "<b>External validity</b> means defining the domain to which findings can be generalized. This is a "
              "major concern in case studies. The tactics are to use theory in single-case studies and replication "
              "logic in multiple-case studies. <b>Reliability</b> means that the operations of the study, such as "
              "data collection, can be repeated with the same results; the aim is to minimize errors and biases. The "
              "tactics are to use a case study protocol and to develop a case study database. Gibbert, Ruigrok and "
              "Wicki (2008) examined how far published case studies actually report these tests."),
        ("h2", "Preparing for data collection"),
        ("p", "The investigator needs certain skills: to ask good questions, to be a good listener, to be adaptive and "
              "flexible, to have a firm grasp of the issues being studied, and to be unbiased by preconceived "
              "notions. The <b>case study protocol</b> is the major way to increase reliability. It guides the "
              "investigator during data collection and contains an overview of the project, the field procedures, "
              "the case study questions, and a guide for the case study report. If another researcher followed the "
              "same protocol, he or she should collect similar evidence."),
        ("h2", "Six sources of evidence"),
        ("caption", "Strengths and weaknesses of the six sources of case evidence"),
        ("table", ([
            ["Source", "Strengths", "Weaknesses"],
            ["Documents (reports, memos, emails, press)", "Stable, unobtrusive, exact, broad coverage", "Retrievability, biased selectivity, reporting bias, access"],
            ["Archival records (budgets, personnel records, datasets)", "As documents; precise and usually quantitative", "As documents; access limited for privacy reasons"],
            ["Interviews (open-ended, key informants)", "Targeted, insightful", "Poorly worded questions, response bias, poor recall, reflexivity"],
            ["Direct observation (meetings, setting)", "Reality, context", "Time-consuming, selective, reflexivity, cost"],
            ["Participant observation", "As direct observation; insight into interpersonal behavior and motives", "As direct observation; researcher may manipulate events"],
            ["Physical artifacts (devices, tools, works of art)", "Insight into culture and technical operations", "Selectivity, availability"],
        ], [55, 60, 60], None)),
        ("p", "Each source has a different profile, as the table shows. Documents are stable and unobtrusive (they "
              "were not created for the study, so they do not react to the researcher), but they may be hard to "
              "retrieve and may have been selected or written with a bias. They are used to corroborate and add to "
              "evidence from other sources, and an Internet search before the field visit is useful. Archival records "
              "such as budgets or personnel files are precise and often quantitative, but access may be limited for "
              "privacy reasons, and their usefulness ranges from essential to marginal. Interviews are targeted and "
              "insightful, but answers can be biased by poorly worded questions, by the wish to please the "
              "interviewer, by poor memory, and by <b>reflexivity</b> (the interviewee being influenced by the "
              "interviewer). Direct observation of meetings, factory work or classrooms shows reality in context but "
              "is costly and covers only selected moments. In participant observation the researcher takes a role in "
              "the setting, which gives insight into motives but risks changing the events. Physical artifacts reveal "
              "culture and technical operations but are limited by what is available."),
        ("h2", "Three principles of data collection"),
        ("p", "<b>Principle 1: use multiple sources of evidence.</b> This is a main strength of the case study. When "
              "interviews, documents and observations converge (triangulation), findings are more convincing and "
              "accurate and construct validity is stronger. When sources do not converge, this is also informative. "
              "Using several sources costs more and requires knowledge of several collection methods. <b>Principle "
              "2: create a case study database</b>, an organized record of all data collected, kept separate from "
              "the final report. It contains case study notes (from interviews and observations), documents, tabular "
              "materials (such as survey or other quantitative data) and narratives (open-ended answers). It "
              "increases reliability because others can inspect the evidence. <b>Principle 3: maintain a chain of "
              "evidence</b>, so that an external observer can follow the derivation of any evidence from the initial "
              "questions to the final conclusions, including the circumstances in which it was collected."),
        ("h2", "Analyzing case evidence"),
        ("p", "Yin names four general strategies: relying on theoretical propositions, developing a case description, "
              "using both qualitative and quantitative data, and examining rival explanations. Practical analysis "
              "starts with a <b>within-case analysis</b>, a rich write-up of each case, and <b>coding and "
              "categorization</b>, tagging events, constructs and emerging themes. Five specific techniques follow."),
        ("p", "<b>Pattern matching</b> compares an observed pattern with a predicted one (or with a rival pattern). "
              "If a theory predicts that firms facing new competitors first imitate and later differentiate, and the "
              "case shows exactly that sequence, the match strengthens internal validity. <b>Explanation building</b> "
              "constructs an explanation of the case, usually in narrative form, mainly in explanatory studies. It is "
              "iterative: the researcher states an initial explanation, compares it with the case, revises it, and "
              "repeats; the risk is drifting away from the original question. <b>Time-series analysis</b> uses the "
              "case study's ability to trace change over time, from a single variable with statistical tests to "
              "complex series and chronologies. <b>Logic models</b> specify a complex chain of events over an "
              "extended period, with repeated cause-effect-cause-effect links, and match observed events to "
              "theoretically predicted ones; they are a form of pattern matching. <b>Cross-case synthesis</b> applies "
              "to multiple cases, possibly from different studies, and compares them to replicate, contrast or "
              "extend the findings."),
        ("h2", "Reporting the case study"),
        ("p", "There is no fixed form for a case study report, and it should be targeted to its audience. Yin lists "
              "six structures. The <b>linear-analytic</b> structure (problem, literature, method, findings, "
              "conclusions), the <b>comparative</b> structure (the same case described repeatedly from different "
              "viewpoints) and the <b>chronological</b> structure can be used for all types of case study. The "
              "<b>theory-building</b> structure, in which each section reveals part of the theoretical argument, "
              "suits explanatory and exploratory studies. The <b>suspense</b> structure, which states the answer "
              "first and then explains it, is only for explanatory studies. The <b>unsequenced</b> structure, where "
              "sections can be read in any order, is only for descriptive studies."),
        ("h2", "Strengths, criticism and common pitfalls"),
        ("p", "Case studies capture complex, context-dependent phenomena and processes in depth. They have strong "
              "ecological validity (they are close to real management problems), they allow inductive theory "
              "building in new fields, and they address how and why questions that variable-centered methods miss. "
              "Their limitations are that statistical generalization is limited and generalization must run through "
              "theory; that good case studies take much time and resources; that analysis partly depends on judgment "
              "and is open to researcher bias; and that they are a weak basis for estimating how common something is. "
              "Critics also say that case research lacks rigor, gives little basis for scientific generalization, "
              "produces long and unreadable documents, and cannot directly establish causal relationships."),
        ("p", "Common pitfalls are treating the case as an anecdote without a protocol or evidence trail; selecting "
              "cases to fit a preferred conclusion; relying on one informant or one type of document without "
              "triangulation; confusing description of the case with causal explanation; using thin constructs with "
              "no chain of evidence back to the data; and over-generalizing from one or two cases. A good answer to "
              "\u201chow would you show rigor in a case study?\u201d therefore names the four tests and their tactics: "
              "multiple sources, a chain of evidence and informant review; pattern matching and rival explanations; "
              "theory and replication logic; and a protocol and database. The assigned paper, Su, Gao and Tan "
              "(2024), uses case evidence to study how firms achieve optimal distinctiveness, being different "
              "enough from rivals while remaining legitimate."),
        ("terms", [
            ("Case study", "An empirical inquiry into a contemporary phenomenon in its real-life context, using multiple sources of evidence."),
            ("Unit of analysis", "What the \u201ccase\u201d is: a person, team, firm, decision or process."),
            ("Analytic generalization", "Generalizing from cases to a theory rather than from a sample to a population."),
            ("Replication logic", "Treating each extra case like a repeated experiment: literal (similar) or theoretical (contrasting) replication."),
            ("Triangulation", "Checking a finding with several types of evidence that point the same way."),
            ("Case study protocol", "The written plan of procedures and questions that guides data collection and raises reliability."),
            ("Chain of evidence", "A traceable path from research question to data to conclusion."),
        ]),
        ("remember", "Use a case study for how and why questions about a contemporary phenomenon you cannot control. "
                     "Choose cases purposively, generalize to theory, and secure quality through multiple sources, a "
                     "chain of evidence, pattern matching, replication, a protocol and a database."),
    ],
}

ch13 = {
    "title": "Chapter 13 · Large language model (LLM) based research methods",
    "topics": "Session 13 · what an LLM is, why management research needs it, six uses, classification prompts and "
              "template, qualitative support, literature review, raters and synthetic data, comparison with "
              "traditional text methods, rigorous workflow, four validity checks, risks and ethics, reporting checklist",
    "blocks": [
        ("p", "A researcher has 50,000 online customer reviews and wants to know which ones complain about privacy. "
              "Coding them by hand would take months. A list of keywords such as \u201cleak\u201d or \u201cdata\u201d "
              "would be fast, but it would miss irony (\u201cgreat, another data leak\u201d), negation (\u201cno "
              "privacy problems at all\u201d) and reviews written in other languages. Large language models offer a "
              "third way, and they are quickly becoming a standard tool for analyzing text in management research. "
              "This chapter explains what they are, what research tasks they can do, and how to use them with the "
              "same rigor expected of any other method."),
        ("h2", "What a large language model is"),
        ("p", "A <b>large language model (LLM)</b> is a generative model pretrained on very large text collections "
              "(corpora) to predict the next <b>token</b>, a word or part of a word. Researchers give it tasks "
              "through <b>prompts</b>, written instructions in ordinary language, and the model returns text, labels "
              "or structured output. Four features make LLMs useful for research. <b>Large-scale pretraining</b> "
              "gives the model knowledge of language, common sense and many domains. <b>In-context learning</b> lets "
              "it handle new tasks from zero or a few examples in the prompt, without retraining the model. "
              "<b>Understanding and generation</b> mean that it can code and classify text, but also summarize, "
              "rewrite and extract information. <b>Emergent capabilities</b>, such as handling long documents, "
              "reasoning and working across languages, appear only when models reach a large scale."),
        ("h2", "Why management research needs to engage with LLMs"),
        ("p", "Unstructured text keeps growing: reviews, interviews, emails, reports, social media posts and meeting "
              "notes. LLMs capture meaning and context, handling negation, irony and cross-language text beyond "
              "keyword matching. They lower the entry cost of coding, because zero- or few-shot coding can start "
              "without a large labeled dataset, and coding schemes can be revised quickly. They also widen the range "
              "of feasible questions, making open-ended survey answers, multilingual corpora and syntheses of long "
              "documents manageable. New tools bring new responsibilities, however: reliability, validity, "
              "reproducibility and ethics must be examined again for each study."),
        ("p", "There are six main uses in management research. (1) <b>Text classification and coding</b>: labeling "
              "passages, posts or comments according to a coding scheme. (2) <b>Sentiment and tone</b>: detecting "
              "attitude, emotional tone and how prominent a stance is. (3) <b>Topic and concept extraction</b>: "
              "identifying themes, constructs, keywords and typical expressions. (4) <b>Qualitative analysis</b>: "
              "coding interviews and open-ended answers and organizing example quotes. (5) <b>Literature review and "
              "summary</b>: scanning and synthesizing papers and extracting claims, evidence and disagreements. (6) "
              "<b>Expert judgment and synthetic data</b>: acting as a rater, simulating respondents or generating "
              "sample data."),
        ("h2", "Method 1: text classification and coding"),
        ("p", "The task is to assign each text to a defined category of a coding scheme and give a brief reason. "
              "There are two prompting modes. In <b>zero-shot</b> prompting the researcher gives only the category "
              "definitions and the text. In <b>few-shot</b> prompting the researcher also attaches a few labeled "
              "examples, which help the model draw the boundary between categories the way the researcher intends. "
              "The categories must be <b>mutually exclusive</b> (a text cannot belong to two) and <b>exhaustive</b> "
              "(every text fits somewhere). The rules and edge cases must be explicit, the output format fixed, and "
              "ambiguous items should be labeled \u201cuncertain\u201d rather than forced into a category."),
        ("p", "A classification prompt has five parts, each with a purpose. (1) A <b>role and task statement</b> "
              "tells the model what corpus it is coding and for what study, which sets the context. (2) <b>Category "
              "definitions and edge cases</b> transfer the researcher's construct definitions to the model. (3) "
              "<b>Labeled few-shot examples</b> calibrate borderline judgments. (4) The <b>text to be coded</b>. (5) "
              "A <b>fixed output</b> of label plus rationale, so that results can be processed automatically and the "
              "rationale can be checked against the text. A reusable template looks like this:"),
        ("note", "Role: You are coding [corpus, e.g., customer reviews] for a study of [research topic]. Task: Assign "
                 "each text to one category from the scheme below. Coding scheme: [Category A]: definition; typical "
                 "edge cases. [Category B]: definition; typical edge cases. Uncertain: use when the text does not "
                 "clearly fit any category. Example: Text: \u201c[example response]\u201d → Label: [X]; Rationale: "
                 "\u201c...\u201d. Text to code: \u201c[paste the text]\u201d. Output (strict): Label: [category] · "
                 "Rationale: [one sentence grounded in the text]."),
        ("p", "Before running the template on the full data, the researcher should fill in all the brackets, keep "
              "the scheme and output format fixed for the whole run, save the exact prompt and the model version, and "
              "pilot it on a sample whose results are reviewed by hand. Changing the prompt halfway through would "
              "mean that different texts were coded by different instruments."),
        ("h2", "Method 2: thematic and coding analysis of qualitative data"),
        ("p", "Here the task is to derive themes, extract example quotes and assist coding of interview transcripts "
              "and open-ended answers. The LLM can take two roles. As a <b>novice research assistant</b>, it "
              "organizes passages and tags themes within a scheme the researcher already has. As a <b>framework "
              "collaborator</b>, it proposes candidate categories that the researcher accepts or rejects. In the "
              "workflow, interview transcripts lead to candidate themes and tagged passages, then to a revised coding "
              "scheme, then to the researcher's confirmation and choices, and finally to archived examples that can be "
              "traced to their source. The operating rules are to keep original quotes and their locations, to "
              "ground theme names in the data, and for the researcher to stay in direct contact with the data rather "
              "than reading only the model's summaries."),
        ("h2", "Method 3: literature review, summarization and extraction"),
        ("p", "LLMs can summarize long documents, compare several papers, extract key fields, and point out "
              "disagreements and gaps. They are useful at three stages: the early literature scan, a draft synthesis, "
              "and building an <b>evidence table</b> that lists each paper's research question and theoretical lens; "
              "sample, data and method; main findings and conclusions; limitations and boundaries; and points of "
              "consensus and disagreement across papers. The boundaries are strict. Every summary must be checked "
              "against the original, every citation must be traced to its source, and papers or claims invented by "
              "the model must never be trusted. LLMs can produce references that look real but do not exist."),
        ("h2", "Method 4: raters, expert judgment and synthetic data"),
        ("p", "As a <b>rater</b>, an LLM scores or ranks proposals, answers or text quality, replacing part of human "
              "review. As an <b>expert</b>, it gives domain judgments under structured prompts, which can serve for "
              "triangulation or sensitivity checks. As a source of <b>synthetic data</b>, it simulates respondent "
              "answers, scenarios or training samples, which are useful for pretesting a questionnaire or rehearsing "
              "a workflow. Several limits must be addressed first: rating agreement must be checked against human "
              "scores; synthetic data cannot replace a real population; model bias enters both ratings and samples; "
              "and the data source and the way outputs were generated must be reported."),
        ("h2", "LLMs compared with traditional text methods"),
        ("caption", "Text analysis approaches: strengths and limitations"),
        ("table", ([
            ["Approach", "Strengths", "Limitations"],
            ["Dictionary methods", "Transparent, reproducible, low cost", "Handle negation and irony poorly"],
            ["Bag-of-words + supervised learning", "Low cost and stable after labeling", "Needs many labels; weak transfer to new data"],
            ["Embedding + clustering", "No preset categories; sensitive to meaning", "Number of topics must be tuned; labels made by researcher"],
            ["LLM direct coding", "No training data; cheap revisions of the scheme", "Outputs vary; cost grows with scale"],
            ["Distillation (LLM labels train a small model)", "Balances cost and stability", "Depends on the quality of the LLM labels"],
        ], [50, 60, 65], None)),
        ("p", "LLMs are the newest step in a family of text methods. <b>Dictionary methods</b> count words from a "
              "predefined list (for example, a list of negative words); they are transparent and cheap but cannot "
              "see negation or irony. <b>Bag-of-words with supervised learning</b> represents each text by its word "
              "counts and trains a classifier on hand-labeled examples; it is cheap and stable once trained, but "
              "needs many labels and transfers poorly to new kinds of text. <b>Embeddings with clustering</b> turn "
              "texts into numeric vectors that capture meaning and group similar texts; no categories are needed in "
              "advance, but the number of topics must be tuned and the researcher must name the clusters. <b>Direct "
              "LLM coding</b> needs no training data and the scheme is easy to revise, but outputs can vary between "
              "runs and the cost grows with the number of texts. <b>Distillation</b> uses LLM labels to train a "
              "smaller, cheaper model, which balances cost and stability but can only be as good as the LLM labels."),
        ("h2", "A rigorous LLM-assisted workflow"),
        ("p", "A rigorous study follows six steps. First, define the research question and the coding scheme, because "
              "the scheme is the measurement instrument. Second, design the prompts, including examples and the "
              "output format. Third, pilot on a small sample and validate the results by hand, revising the prompt "
              "until agreement with human coding is acceptable. Fourth, scale up to the full data while recording "
              "the prompts and the model version. Fifth, check agreement and reliability. Sixth, interpret the "
              "results and run robustness checks, for example with a different model or prompt wording."),
        ("h2", "Four reliability and validity checks"),
        ("p", "<b>Construct validity</b>: the coding scheme must match the definitions of the constructs. The "
              "researcher should avoid concept drift (categories slowly changing meaning during coding) and mixing of "
              "theories. <b>Prompt sensitivity</b>: wording, examples and the <b>temperature</b> setting (which "
              "controls how random the output is) all affect results, so they must be fixed and fully documented, "
              "and it is good practice to show that results hold under small changes. <b>Rating agreement</b>: "
              "consistency should be checked across people, across models and across repeated runs, and reported "
              "with reliability coefficients such as Cohen's kappa. <b>Hallucination check</b>: a hallucination is "
              "output that sounds plausible but is not supported by the source, so every conclusion must be traced "
              "back to the source text, with no unsupported inference or completion."),
        ("h2", "Limitations, risks and ethical boundaries"),
        ("p", "<b>Reproducibility</b>: models keep being updated, so the researcher must lock the model version and "
              "keep all prompts and outputs. <b>Data privacy</b>: before uploading interviews or other sensitive "
              "data, the researcher must check de-identification (removing names and identifying details) and legal "
              "compliance. <b>Bias and representativeness</b>: bias in the training data may enter the model's "
              "judgments, so sample controls and multiple checks are needed. <b>Ethics and authorship</b>: AI is not "
              "an author; the researcher bears final responsibility for the analysis and conclusions. <b>Causal "
              "boundary</b>: LLMs are good at association and interpretation, but they do not replace research "
              "designs and experiments for causal identification. An LLM can measure a variable, but a causal claim "
              "still needs a design such as an experiment or a natural experiment."),
        ("h2", "What to report in the methods section"),
        ("p", "A methods section that uses an LLM should report the model name and version and the date of access; "
              "the full prompts and the fixed output format; the sampling unit, the sample size and the share of "
              "outputs reviewed by humans; the agreement or reliability metrics and how the comparison was done; and "
              "the known limitations, biases and boundaries of applicability. The main lesson is that LLMs are a "
              "usable research aid under good practice, and that rigor comes from design, human validation and "
              "transparent reporting. For further reading, see Geraldi et al. (2024) on AI in management and "
              "organization research, and Davison (2024) on the ethics of generative AI in qualitative analysis. The "
              "assigned paper, Yang et al. (2025), studies how U.S. firms adjust their supply chains amid U.S.–China "
              "rivalry."),
        ("terms", [
            ("Large language model (LLM)", "A generative model pretrained on huge text corpora to predict the next token, given tasks through prompts."),
            ("Zero-shot / few-shot prompt", "A prompt with only definitions (zero-shot) or with a few labeled examples added (few-shot)."),
            ("In-context learning", "Doing a new task from instructions and examples in the prompt, without retraining."),
            ("Prompt sensitivity", "Changes in results caused by small changes in wording, examples or temperature."),
            ("Hallucination", "Model output that sounds plausible but is not supported by the source."),
            ("Distillation", "Using LLM labels to train a smaller, cheaper and more stable model."),
        ]),
        ("remember", "An LLM is a research assistant, not a judge. Define the scheme, fix and save the prompt and model "
                     "version, pilot and validate against human coding, check agreement, prompt sensitivity and "
                     "hallucinations, and report everything so the study can be reproduced."),
    ],
}

CHAPTERS_OUT = [ch10, ch11, ch12, ch13]
