# Investigating the dynamics of health and happiness at a country level

## Abstract

National differences in how people rate their own lives are large, and income accounts for much but not all of those differences. Deaton (2008), analysing the Gallup World Poll that underlies the World Happiness Report, found that the level of life expectancy had no apparent effect on life evaluations once income was allowed for, although changes in life expectancy did appear to raise them. We look again at this question, focussing on whether life expectancy affects year-to-year changes in happiness. We take a dynamical systems approach to presenting how happiness grows over time across countries. We find that countries whose populations live longer do report higher life evaluations, and about half of that association remains once income is accounted for. From one year to the next, happiness moves toward a level that rises with healthy life expectancy. We can't test the reverse direction, because the source builds its life expectancy series by interpolation. What we now know is that countries' happiness tends to settle at a level set partly by how long their people live in good health.

## Introduction

Whether people in healthier countries rate their lives more highly is not a settled question. Among individuals the association between health and wellbeing is well established and runs in both directions: reviews of prospective studies argue that subjective wellbeing itself contributes to health and longevity rather than merely following from illness, while cautioning that confounding and reverse causation remain the central difficulties and that observational work cannot settle them (Diener & Chan, 2011; Steptoe, 2019). Across countries the evidence is thinner and more awkward. National life evaluations rise with income, strongly and with no evident satiation point (Stevenson & Wolfers, 2008), and it is the evaluative judgement rather than everyday emotional experience that income tracks (Kahneman & Deaton, 2010). But when the Gallup World Poll was first examined against objective measures of health, life expectancy explained almost nothing: conditional on income its level had no apparent effect on life satisfaction, and only changes in it did (Deaton, 2008). Whether that pattern holds in the longer panel now available, whether any association survives adjustment for income given how closely health and income travel together, and whether the year-to-year record can say anything about which of them moves first, are the questions we take up here.

One way of measuring happiness is to use the national average Cantril ladder score (Cantril, 1965), where respondents place their life on a 0–10 scale running from the worst to the best possible life for them. Healthy life expectancy is expected years lived in good health at birth, derived from World Health Organization estimates (World Health Organization, n.d.). Both are drawn from the underlying panel of the *World Happiness Report 2024* (Helliwell et al., 2024a), which combines Gallup World Poll survey responses (Gallup, n.d.) with statistical series from other sources and covers 164 countries annually from 2007 to 2023. Variable definitions follow the report's own statistical appendix (Helliwell et al., 2024b).

The questions we look at here are primarily of association rather than cause. Countries are not assigned life expectancies at random, and wellbeing is itself associated with health and longevity. Nor is the data about individuals, so we can't say how personal happiness is impacted by health. We can ask, however, whether a change in one follows the level of the other. That question is in the spirit of Granger causality (Granger, 1969), which asks whether the past of one series improves the prediction of another beyond the second's own past. We also treat the two variables as a dynamical system and plot the direction of movement in the plane they span, following the approach Ranganathan et al. (2014) take to democracy and income.

Three sub-questions were set before any analysis was carried out:

1. Across countries, is higher healthy life expectancy associated with higher life-ladder scores?
2. Does that association survive accounting for income?
3. Year to year within countries, does the growth rate of happiness depend on healthy life expectancy, and does it slow as happiness rises?

## Methods

### Data

The analysis uses the World Happiness Report's panel of raw underlying variables (Helliwell et al., 2024a), which reports each measure in its own units rather than as a modelled contribution. Coverage was restricted to 2007–2023, the years in which the panel runs at 102 or more countries and 86–93% complete. Two known defects in the source — Haiti's healthy life expectancy for 2008–2012 and Venezuela's GDP series — were set to missing rather than corrected. No values were imputed anywhere: gaps are left as gaps, and where a variable is systematically absent the excluded countries are named. Full provenance, scope and cleaning decisions are in [Appendix.md](Happiness%20Appendix.md#data-summary).

Both sub-questions are answered on a cross-section of one row per country, at its most recent year in which the variables required are present. 135 of the 160 countries contribute 2023 and 25 an earlier year, back to 2007. We kept the countries whose coverage stops early, because coverage tends to end where there is instability.

### Sub-question 1: across countries

Happiness was regressed on healthy life expectancy by ordinary least squares across the 160 countries carrying both measures. Standard errors are heteroscedasticity-robust (HC3), because the vertical spread of the scatter is visibly wider at high healthy life expectancy than at low. The slope is reported per decade so that its size is interpretable against the ladder's own 0–10 scale. Checks on influential countries are in [Appendix.md](Happiness%20Appendix.md#step-4-the-fit).

### Sub-question 2: accounting for income

Income is measured as log GDP per capita, so that equal increments represent equal proportional differences in income. On the 152 countries that also carry an income figure, we fitted happiness on healthy life expectancy alone, on income alone, and on both together, with HC3 robust standard errors.

### Sub-question 3: the growth of happiness

This sub-question uses the full panel rather than a cross-section. The sample is every pair of consecutive calendar years in which the life ladder, log GDP per capita and healthy life expectancy are all present in both years — 1,872 pairs from 151 countries.

The model is

$$\Delta H \;=\; k + a_0 H_t + a_1 H_t^2 + a_2 E_t + \varepsilon$$

where $H$ is happiness — the national average life ladder — and $E$ is healthy life expectancy in years. It is fitted by ordinary least squares, pooled across countries, with standard errors clustered by country because each country contributes many overlapping pairs. Setting $\Delta H = 0$ gives the level at which happiness would settle, which we report at stated values of healthy life expectancy.

A further model was fitted on the same pairs to test whether happiness predicts how fast healthy life expectancy rises:

$$\Delta E \;=\; k + a_1 E_t + a_2 E_t^2 + a_3 H_t + \varepsilon$$

Taken together the two models define a dynamical system in the plane of healthy life expectancy and happiness: at any point, the pair $(\Delta E, \Delta H)$ gives the direction and magnitude of one year's expected movement. Drawing that vector on a grid is a phase portrait, following Ranganathan et al. (2014), who use the same construction to plot democracy against log GDP per capita. The curve on which $\Delta H = 0$, the happiness nullcline, divides the plane into a region where happiness rises and one where it falls. Trajectories step the system forward a year at a time from observed starting positions.

The second model has a defect the first does not. The source interpolates healthy life expectancy, so its year-on-year change is the gradient of an interpolation rather than a measured change: Japan, for example, gains exactly 0.12 years in each of sixteen consecutive years. The second model can therefore say nothing about whether happiness affects health, and we use it only to draw the phase portrait.

## Results

### Sub-question 1: across countries

Across the 160 countries with both measures, higher healthy life expectancy is associated with greater happiness. Each additional decade of healthy life expectancy corresponds to +1.47 ladder points (95% CI +1.26 to +1.68), and the fitted line accounts for 59% of the cross-country variance in ladder scores (Figure 1). Leaving out the most influential countries changes little.

![Figure 1](Code/outputs/figures/sq1_scatter.png)

<small><b>Figure 1.</b> Life ladder against healthy life expectancy at birth, one point per country at its most recent year in which both were recorded (n = 160). Ladder scores span 1.45 to 7.70 and healthy life expectancy 45.3 to 74.6 years. Line fitted by ordinary least squares with heteroscedasticity-robust (HC3) standard errors. Ringed points, each with a leader line to its label, are the extreme country on each axis and the three countries nearest the centre of the distribution.</small>

### Sub-question 2: accounting for income

On the 152 countries that also carry an income figure, healthy life expectancy alone gives +1.42 ladder points per decade; adding log GDP per capita reduces this to +0.59 (95% CI +0.18 to +1.00), so about two-fifths of the slope remains and the interval excludes zero. Among countries of similar income, then, a decade more healthy life expectancy corresponds to about half a ladder point. Income and healthy life expectancy are closely related (r = 0.84), so their separate contributions can't be divided sharply. Income alone accounts for slightly more of the variance than healthy life expectancy alone (63% against 58%).

### Sub-question 3: the growth of happiness

Happiness grows more slowly the higher it already is, and faster where people live longer in good health. Each additional year of healthy life expectancy is associated with +0.016 ladder points of annual growth (95% CI +0.011 to +0.020). So each country's happiness moves toward a resting level that rises with healthy life expectancy: 4.4 ladder points at 54 years, 5.6 at the median of 65, and 6.5 at 71. That is about 1.3 points per decade, close to the 1.47 found across countries in sub-question 1. The model accounts for only 7% of the variance in individual year-on-year changes.

![Figure 2](Code/outputs/figures/sq3_growth.png)

<small><b>Figure 2.</b> Change in happiness from one year to the next, against happiness at the start of the pair, over the 1,872 observed year-on-year changes in grey. Curves are the fitted model at the 10th, 50th and 90th percentile of healthy life expectancy: 54, 65 and 71 years. Healthy life expectancy enters the model additively, so the three curves are vertical shifts of one another. The curve crosses zero where the model predicts no further change in happiness.</small>

In Figure 2, each grey point is one country in one year: how happy it was, and how far its happiness moved over the next year. The curves slope downward, so the happier a country already was, the less it gained. They sit in ascending order, so at any level of happiness, countries whose people live longer in good health gained more. Where a curve crosses zero is the resting level.

Figure 3 puts the two models together. Happiness moves vertically toward the blue curve, where its change is zero, and rising healthy life expectancy carries countries to the right along it. As the curve rises, happiness climbs with it.

![Figure 3](Code/outputs/figures/phase_portrait.png)
<small><b>Figure 3.</b> Phase portrait of the two fitted models, after Ranganathan et al. (2014). Arrows give one year of expected movement, magnified twice, drawn only where the data lies. The blue curve is the happiness nullcline, where the change in happiness is zero. Green paths step the system forward 45 years from the first observed position of three countries. Grey points are the observed country-years. The horizontal movement comes from an interpolated series.</small>


## Discussion

Deaton (2008) found that, once income was allowed for, the level of life expectancy had no apparent effect on life evaluations. In the longer panel now available, about two-fifths of the association remains after allowing for income. Income still accounts for slightly more of the differences between countries, as Stevenson and Wolfers (2008) would lead us to expect, and the two are too closely related to say which matters more. Like Kahneman and Deaton (2010), we measure life evaluation rather than everyday mood, so these results say nothing about how people feel from day to day.

Looking year to year, happiness doesn't simply rise with health. It settles toward a resting level, and that level is higher where people live longer in good health. A country whose healthy life expectancy stopped rising would therefore stop gaining happiness. In the fitted model healthy life expectancy rises everywhere, so the 79 of 151 countries below their resting level move up, while the other 72, Denmark and Finland among them, fall back toward it (Figure 3). The model explains only 7% of the year-to-year changes, so this is a tendency, not a prediction for any one country.

Reviews of individuals find that health and wellbeing affect each other in both directions (Diener & Chan, 2011; Steptoe, 2019), and Helliwell, Huang, Shiplett and Wang (2024, p. 22) expect the same "vicious or virtuous circles" between countries. We can't test the reverse direction here. The source builds healthy life expectancy by interpolation, so its yearly changes come from that construction, not from measurement, and a year's value partly uses later observations, which rules out a Granger-style test (Granger, 1969). What we can say is that health preceding happiness is consistent with these data, though not established by them.

## Disclaimer

This report was written with the help of agentic AI at every stage: importing and describing the data, cleaning it, framing the questions, choosing and fitting the models, producing the figures, and drafting the text. Each step was directed and reviewed by the author, who agreed every method before it was applied, and each number reported here comes from code that can be re-run. The record of what was done, including what was tried and abandoned, is in [Happiness Appendix.md](Happiness%20Appendix.md).

## Appendix

The data and how it was prepared, the decisions taken and what each cost, the full workings behind every figure and estimate, and a guide to the analysis code are all in [Appendix.md](Happiness%20Appendix.md). The scripts themselves are in [Code/](Code/), and [Setup.md](../Setup.md) gives the commands needed to rebuild the environment and reproduce every number in this report.

## References

Cantril, H. (1965). *The Pattern of Human Concerns*. New Brunswick, NJ: Rutgers University Press. [https://archive.org/details/patternofhumanco0000cant](https://archive.org/details/patternofhumanco0000cant)

Deaton, A. (2008). Income, health, and well-being around the world: Evidence from the Gallup World Poll. *Journal of Economic Perspectives*, 22(2), 53–72. [https://doi.org/10.1257/jep.22.2.53](https://doi.org/10.1257/jep.22.2.53)

Diener, E., & Chan, M. Y. (2011). Happy people live longer: Subjective well-being contributes to health and longevity. *Applied Psychology: Health and Well-Being*, 3(1), 1–43. [https://doi.org/10.1111/j.1758-0854.2010.01045.x](https://doi.org/10.1111/j.1758-0854.2010.01045.x)

Gallup. (n.d.). *Gallup World Poll*. [https://www.gallup.com/analytics/318875/global-research.aspx](https://www.gallup.com/analytics/318875/global-research.aspx)

Granger, C. W. J. (1969). Investigating causal relations by econometric models and cross-spectral methods. *Econometrica*, 37(3), 424–438. [https://doi.org/10.2307/1912791](https://doi.org/10.2307/1912791)

Helliwell, J. F., Huang, H., Shiplett, H., & Wang, S. (2024). Happiness of the younger, the older, and those in between. In *World Happiness Report 2024* (pp. 9–60). University of Oxford: Wellbeing Research Centre. [https://doi.org/10.18724/whr-f1p2-qj33](https://doi.org/10.18724/whr-f1p2-qj33)

Helliwell, J. F., Layard, R., Sachs, J. D., De Neve, J.-E., Aknin, L. B., & Wang, S. (Eds.). (2024a). *World Happiness Report 2024*. University of Oxford: Wellbeing Research Centre. [https://www.worldhappiness.report/ed/2024/](https://www.worldhappiness.report/ed/2024/)

Helliwell, J. F., Layard, R., Sachs, J. D., De Neve, J.-E., Aknin, L. B., & Wang, S. (Eds.). (2024b). *Statistical appendix for Chapter 2*. In *World Happiness Report 2024*. University of Oxford: Wellbeing Research Centre. [https://files.worldhappiness.report/WHR24_Statistical_Appendix.pdf](https://files.worldhappiness.report/WHR24_Statistical_Appendix.pdf)

Kahneman, D., & Deaton, A. (2010). High income improves evaluation of life but not emotional well-being. *Proceedings of the National Academy of Sciences*, 107(38), 16489–16493. [https://doi.org/10.1073/pnas.1011492107](https://doi.org/10.1073/pnas.1011492107)

Ranganathan, S., Spaiser, V., Mann, R. P., & Sumpter, D. J. T. (2014). Bayesian dynamical systems modelling in the social sciences. *PLoS ONE*, 9(1), e86468. [https://doi.org/10.1371/journal.pone.0086468](https://doi.org/10.1371/journal.pone.0086468)

Steptoe, A. (2019). Happiness and health. *Annual Review of Public Health*, 40(1), 339–359. [https://doi.org/10.1146/annurev-publhealth-040218-044150](https://doi.org/10.1146/annurev-publhealth-040218-044150)

Stevenson, B., & Wolfers, J. (2008). Economic growth and subjective well-being: Reassessing the Easterlin paradox. *Brookings Papers on Economic Activity*, 2008(1), 1–87. [https://doi.org/10.1353/eca.0.0001](https://doi.org/10.1353/eca.0.0001)

World Health Organization. (n.d.). *Global Health Observatory*. [https://www.who.int/data/gho](https://www.who.int/data/gho)
