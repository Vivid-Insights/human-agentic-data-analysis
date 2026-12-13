# [Title]

*Suggested at the end of step 6, once the argument is settled.*

## Abstract

*Written last, in step 6, after every other section is final.*

## Introduction

*Background and prior literature to be added later.*

We look at malaria infection in children under five in Uganda, as found by microscopy of a blood smear in the 2018–19 Uganda Malaria Indicator Survey. Each tested child is linked to three sets of characteristics. For the child: age, sex, and whether they slept under an insecticide-treated net. For the household: wealth, the materials of the floor, walls and roof, whether the dwelling had been sprayed against mosquitoes, and urban or rural residence. For the surroundings of the survey cluster: rainfall, day and night land surface temperature, vegetation, soil moisture and altitude. The environmental measures come from satellite products for the one or two months before the interview.

The questions we look at here are of association rather than cause. We fit a logistic regression of infection on all of these characteristics together. This gives each factor's odds ratio adjusted for the others, and we rank the factors by the strength of their association. We also estimate malaria prevalence in each of Uganda's 15 regions, using the survey's sampling weights, and map it.

Finally, we ask how malaria among young children might change if more homes were sprayed with insecticide or had finished roofs. We answer this in two ways. First, we apply the differences in the odds of infection that spraying and a finished roof showed in the regression to a mix of children in which more homes are protected. Second, we set up a model of transmission between children and mosquitoes for each region, matched to its observed prevalence. It follows how infection passes between the two over time, and gives the reproduction number: how many children one infected child goes on to infect through mosquitoes. The results are "what if" scenarios rather than forecasts.

1. Which factors are most strongly associated with malaria infection in children under five, and how large is each association?
2. How does malaria prevalence among children under five differ across Uganda's regions?
3. If more homes were sprayed with insecticide or had finished roofs, how would malaria prevalence among children under five change in each region, how quickly, and would transmission fall below the level at which it sustains itself?

## Methods

### Data

The data are from the 2018–19 Uganda Malaria Indicator Survey, a household survey run with the DHS Program and designed to be representative at the national and regional levels (Uganda National Malaria Control Division et al., 2020). The interviews in the data took place in December 2018 and January 2019. In surveyed households, children aged 0–59 months were tested for malaria with both a rapid diagnostic test and microscopy of a blood smear. We use the microscopy result. The survey's rapid test detects the HRP2 antigen, which stays in the blood for one to five weeks after effective treatment, so it cannot tell a current infection from one recently treated (World Health Organization, 2026). Of the 7,780 children with a positive or negative smear result, we use the 7,053 living in the 316 survey clusters with a recorded location. The 727 children left out are 674 in 22 refugee-settlement clusters, whose locations the survey withholds, and 53 in two clusters whose location could not be verified. Our results therefore describe Uganda's non-refugee population. Household wealth, housing materials and indoor spraying come from the household interview. Floor, wall and roof are grouped as finished or not finished using the survey's own classification of materials.

The environmental factors are satellite-derived estimates, extracted through Google Earth Engine as averages over 2 km around each cluster's recorded location. They are rainfall (CHIRPS), day and night land surface temperature and the vegetation indices NDVI and EVI (MODIS), and soil moisture (SMAP), each for the calendar month or months before the interview month. Altitude comes from an elevation model. The survey displaces each cluster's recorded location by up to 2 km in towns and 5 km in rural areas, and by up to 10 km for 1% of rural clusters, to protect respondents. The environmental values therefore describe the area around a cluster rather than its exact site. No missing value was imputed. The 41 children whose household did not know whether it had been sprayed are kept as a separate category, and the 4 whose wall material was recorded only as "other" are left out of the regression.

### Sub-question 1: factors associated with malaria infection

We fitted a logistic regression of the microscopy result on all the factors together, so that each odds ratio is adjusted for the others. The sample is the 7,053 children in survey clusters with a recorded location, less 4 whose wall material was recorded only as "other": 7,049 children, of whom 784 tested positive. Age enters in 12-month bands and household wealth as quintiles. Indoor spraying has a third category for the 41 children whose household did not know whether it had been sprayed. Floor, wall and roof enter as finished or not finished. The environmental factors enter per standard deviation, except rainfall in each of the two months before the interview. Its relationship with the log-odds of infection departed from a straight line, so under a rule set before fitting it enters as quartiles. We left out land surface temperature two months before the interview and the EVI vegetation index, because they moved almost in step with the month-before temperatures and with NDVI (rank correlations 0.91 to 0.96).

Children in the same survey cluster share their surroundings, so the 95% confidence intervals use standard errors clustered on the 316 survey clusters. The model is unweighted, and a version using the survey's sampling weights was fitted as a check. Household wealth and housing materials are both in the model, and the survey's wealth index is built partly from the same materials, so each odds ratio for wealth or housing is net of the other. We test the null hypothesis that every odds ratio equals 1 with a joint Wald test, and rank the factors by the joint Wald statistic of each factor's terms. The assumption checks (linearity in the logit, collinearity, separation and the number of positive cases per estimated parameter) are in the appendix.

### Sub-question 2: malaria prevalence by region

Each region's prevalence is the share of its tested children who were positive, weighted with the survey's sampling weights. The 7,053 children are treated as a subgroup of the full survey, so the uncertainty is calculated from the whole sampling design: its 16 strata and 340 survey clusters, including those outside the subgroup. The 95% confidence intervals use the variance from this design and are calculated on the log-odds scale. On that scale, the interval for a region with very few positive children cannot fall below zero. We test the null hypothesis that all 15 regions have the same prevalence with a design-based Wald test.

### Sub-question 3: what if more homes were sprayed or had finished roofs

In sub-question 1, the four factors most strongly associated with infection were age, household wealth, indoor spraying and roof material, and we first planned to build the scenarios on all four. We use two of them. Age can't be changed by any intervention. Household wealth is not something a malaria programme can change in the short term: Tusting et al. (2013) present socioeconomic development as a long-term complement to malaria control, not a replacement for it. Indoor spraying and roof material are both things a programme or housing policy can change. WHO recommends indoor residual spraying in areas with ongoing malaria transmission (World Health Organization, 2026), and Uganda's national plan includes it among its vector-control interventions and commits to exploring housing modification (Ministry of Health Uganda, 2023). Both reach the households of young children. WHO estimates that 95% of the roughly 610,000 malaria deaths in 2024 were in its African Region, most of them among children under five (World Health Organization, 2025).

In each region we divide children into four groups, by whether their home was sprayed in the past 12 months and whether it has a finished roof, and weight each group by its share of the region's children using the survey's sampling weights. The 41 children whose household did not know whether it had been sprayed are left out. Within a region, the odds of infection in each group are those of children in unsprayed homes with unfinished roofs, multiplied by the adjusted odds ratios from sub-question 1, 0.23 for spraying and 0.34 for a finished roof. The odds for that reference group are set so that the four groups together reproduce the region's prevalence from sub-question 2. A scenario moves children at random from unprotected to protected homes, for each lever independently, and recomputes the region's prevalence from the new mix. In the first scenario, spraying reaches 90% of children in every region. This follows the national plan's target that at least 90% of the population at risk is protected by vector control (Ministry of Health Uganda, 2023), a target for vector control as a whole rather than for spraying alone. In the second, the share of children under a finished roof is raised to the national share, 73.7%, in each region below it. No policy sets a target for roofs, so this scenario is illustrative. The third combines the two. The ranges reported are the 2.5th to 97.5th percentiles of 2,000 draws in which the two odds ratios and each region's prevalence vary across their 95% intervals. The scenarios hold each region's exposure to infectious mosquitoes fixed: they carry only the protection that spraying and a finished roof gave children in their own homes, and leave out any effect wider coverage would have on the number of infectious mosquitoes. They also take each odds ratio as the effect of its lever, although sub-question 1 measures association, not cause.

 bzWe also set up a model of transmission between children and mosquitoes for each region, in the Ross–Macdonald family (Smith et al., 2012). Each child is uninfected (S), infected but not yet detectable by microscopy (E), or infected (I). Children who clear an infection return to S, because children who clear infections are not immune to new infections (Smith et al., 2005). Each mosquito is uninfected (S<sub>v</sub>), infected but not yet infectious (E<sub>v</sub>), or infectious (I<sub>v</sub>). Mosquitoes never recover, and as they die they are replaced by uninfected ones. Figure 1 shows the compartments and the flows between them.

![Figure 1](Code/outputs/figures/fig1_sq3_model_diagram.png)

<small><b>Figure 1.</b> Compartments of the transmission model and the flows between them. Children (top) move from uninfected (S) to infected but not yet detectable by microscopy (E) to infected (I), and back to uninfected on recovery. Mosquitoes (bottom, right to left) are born uninfected (S<sub>v</sub>), become infected but not yet infectious (E<sub>v</sub>), then infectious (I<sub>v</sub>), and die from each compartment. Dashed arrows: infectious bites infect children, and bites on infected children infect mosquitoes. Spraying and finished roofs act by cutting bites on both links. Symbols as in the equations below.</small>

In equations, within each of the four groups of children, with every set of compartments adding up to one:

$$\frac{dS}{dt} = -\lambda S + \rho(\lambda)\, I, \qquad \frac{dE}{dt} = \lambda S - \sigma_h E, \qquad \frac{dI}{dt} = \sigma_h E - \rho(\lambda)\, I$$

$$\frac{dS_v}{dt} = g - a c X S_v - g S_v, \qquad \frac{dE_v}{dt} = a c X S_v - (\sigma_v + g) E_v, \qquad \frac{dI_v}{dt} = \sigma_v E_v - g I_v$$

Each equation is the flow into a compartment minus the flow out of it. Uninfected children are infected at the force of infection λ = ε s m a b I<sub>v</sub>: there are m mosquitoes per child, each bites a children a day, a share I<sub>v</sub> of them are infectious, and each infectious bite infects with probability b. Here ε is the exposure of the child's group relative to children in unsprayed homes with unfinished roofs, and s is the child's own biting weight. Infected children become detectable after the prepatent period, 1/σ<sub>h</sub>, and recover at the rate ρ(λ) = λ/(e<sup>λ/r</sup> − 1), which is the recovery rate r slowed by repeated infection (Smith et al., 2012). Mosquitoes are infected at the rate a c X, where X is the share of bites that land on infected children and c is the chance that such a bite infects the mosquito. They become infectious after 1/σ<sub>v</sub> days, and die at the rate g.

The reproduction number R<sub>c</sub> is the number of children one infected child goes on to infect through mosquitoes, at the coverage of spraying and roofs in place. When R<sub>c</sub> is above 1 malaria sustains itself, and when it is below 1 transmission dies out (Smith et al., 2012). In this model R<sub>c</sub> = m a² b c P (1 + α) Σ w<sub>i</sub> ε<sub>i</sub>² / (g r), where P = σ<sub>v</sub>/(σ<sub>v</sub> + g) is the share of infected mosquitoes that live to become infectious, w<sub>i</sub> is the share of children in group i, and R<sub>0</sub> is the same quantity with no spraying and no finished roofs. Spraying and roofs enter squared, because they cut bites both on a protected child and from that child to mosquitoes. With spraying coverage S and finished-roof coverage F spread independently, R<sub>c</sub> = R<sub>0</sub> (1 − 0.973 S)(1 − 0.937 F). Bites are uneven between children. We give each child a biting weight from a gamma distribution whose variance, α = 4.1, makes the fifth of children bitten most receive 80% of infections, as Smith et al. (2005) found in African children; this raises R by the factor 1 + α (Smith et al., 2007). The exposure factors for spraying and a finished roof, 0.17 and 0.25, are chosen so that the model, given the survey's children in each region, reproduces the adjusted odds ratios of sub-question 1. Each region's mosquito density m is chosen so that the model reproduces its prevalence from sub-question 2.

The other parameters come from published work: a = 0.3 bites per mosquito per day, b = c = 0.5, g = 0.1 per day and an average infection of 100 days (Smith & McKenzie, 2004), a mosquito latent period of 10 days, the midpoint of 5–15 days (Mandal et al., 2011), and a prepatent period of 10 days (Roestenberg et al., 2012). We start each region at its observed prevalence, apply the three scenarios above, and follow the model until it settles. We measure how quickly malaria is curbed by the time for prevalence to halve and the time for it to fall below 1%; both thresholds are our own choice. The ranges are the 2.5th to 97.5th percentiles of 2,000 draws across the published ranges of a, g, the two latent periods and the infection duration (55–220 days; Bretscher et al., 2011), together with the odds ratios and regional prevalences. The timings use the first 100 draws, each followed for five years. The survey has no measure of mosquitoes, so the model's R is set by prevalence alone, through the model's assumptions. Studies that measured infectious bites as well as prevalence put R<sub>0</sub> in 121 African populations at a median of 115 (Smith et al., 2007). If the true R<sub>0</sub> is that high, more coverage would be needed to bring R<sub>c</sub> below 1 and the declines would be slower than the model shows, so we also give the spraying needed at published values of 30 and 115. The parameters are generic rather than Ugandan, the model has no seasons, and children under five stand for everyone the mosquitoes bite. How the model departs from the basic SIR model is set out in the appendix.

## Results

### Sub-question 1: factors associated with malaria infection
#### Child and household factors
To explore which factors are linked to malaria infection, Figure 2 compares the share of children testing positive across the groups of each child and household factor. Each bar is one group of children, labelled with the percentage who tested positive and the number of children in it (n). The grey line is the rate for all 7,053 children together, 11.1%, so a bar above the line is a group in which malaria was more common than overall.

![Figure 2](Code/outputs/figures/fig2_positivity_by_factor.png)

<small><b>Figure 2.</b> Percentage of children aged 0–59 months testing positive by microscopy, by group, for each child factor (blue) and household factor (orange). Unweighted; 7,053 children in the 316 survey clusters with a recorded location, of whom 784 tested positive. Age is shown in 12-month bands. "Finished" floor, wall and roof follow the Demographic and Health Surveys classification of materials. The spraying chart leaves out 41 children whose household did not know whether it had been sprayed, and the wall chart 4 children whose wall material was recorded only as "other". No uncertainty interval is shown.</small>

The largest differences were by household wealth and by roof material. Malaria fell as household wealth rose, from 20.1% of children in the poorest households to 1.0% in the richest. It was higher under unfinished roofs, such as grass-thatch, than under finished ones such as metal sheets, 20.4% compared with 5.6%, and floors and walls of unfinished materials showed differences in the same direction. Malaria was also more common in older children, rising from 4.4% in children under one year to 15.7% in children aged four. It was more common in rural than in urban households, 12.9% compared with 4.3%, and among children who had not slept under a treated net or whose home had not been sprayed. Boys and girls had almost the same rate.

Each chart looks at one factor on its own, and many of these factors go together: poorer households are more often rural and more often live in houses made of unfinished materials. The figure therefore cannot say which factor matters most once the others are taken into account; the logistic regression, reported below, does that.

#### Environmental factors
The environmental factors are measured for the survey cluster, not the child, so Figure 3 plots clusters rather than children. Each point is one cluster in one interview month, placed by its value of the factor and the share of its tested children who were positive, and sized by the number of children tested. Many points lie on the zero line, because in 164 of the 318 cluster-months no tested child was positive. The black line is the share positive within each tenth of the clusters, taken in order along the horizontal axis. It summarises the points beneath it and is not a fitted model.

![Figure 3](Code/outputs/figures/fig3_positivity_by_environment.png)

<small><b>Figure 3.</b> Percentage of tested children who were positive, against each environmental factor of their survey cluster: rainfall (CHIRPS) and soil moisture (SMAP), day and night land surface temperature (MODIS), the vegetation indices NDVI and EVI (MODIS), and altitude from an elevation model. Values are averages over 2 km around the cluster's location, for the calendar month before the interview month or the month before that. One point per cluster and interview month, 318 points from 316 clusters, 7,053 children; point area shows the number of children tested. Black line: share positive within each tenth of the clusters. Unweighted.</small>

The share of children testing positive was lower at higher altitude, from 17.6% in the lowest tenth of clusters to 3.9% in the highest. It was lowest in the coolest clusters: along night surface temperature in the month before the interview, it rose from 1.6% in the coolest tenth to 17.8% in the fifth, and day temperature rose similarly across its cooler tenths. Rainfall and the two vegetation indices did not move in one steady direction. As in Figure 2, each chart takes one factor on its own, and several of these factors move together, such as temperature, vegetation and altitude (Appendix, Figure A1).

#### Adjusted associations

In the logistic regression of 7,049 children (784 positive, 316 clusters), the joint test that every odds ratio equals 1 gave χ² = 481.6 on 27 degrees of freedom, p < 0.001. Ranked by their joint Wald statistic, the factors most strongly associated with infection were age, household wealth, indoor spraying, roof material and treated-net use. Compared with children under one year, the adjusted odds of infection were 2.13 (95% CI 1.49–3.05) at 12–23 months and 4.79 (3.45–6.64) at 48–59 months. They were lower among children who had slept under a treated net (adjusted odds ratio 0.67, 0.55–0.81), in homes sprayed in the past year (0.23, 0.13–0.39), under a finished roof (0.34, 0.22–0.52), and in the richer and richest wealth quintiles compared with the poorest (0.35, 0.21–0.57; 0.09, 0.04–0.20). They were higher with a finished wall (1.90, 1.23–2.95), and per standard deviation of day surface temperature (1.43, 1.06–1.93) and of NDVI (1.41, 1.04–1.89). For sex, residence, floor material, soil moisture, night surface temperature, altitude and both rainfall factors, the 95% intervals include 1. With the survey's sampling weights, the intervals for the richer wealth quintile, finished wall and NDVI also include 1 (Appendix).

Figure 4 shows every adjusted odds ratio from the model. Each row is one term, compared with its reference group: a point left of the vertical line at 1 means lower odds of infection than the reference, and a point to the right means higher odds. A horizontal bar that crosses the line is an interval that includes 1.

![Figure 4](Code/outputs/figures/fig4_sq1_forest.png)

<small><b>Figure 4.</b> Adjusted odds ratios of malaria infection with 95% confidence intervals, from one logistic regression of 7,049 children (784 positive) with standard errors clustered on 316 survey clusters; unweighted. Horizontal axis on a log scale. References: age 0–11 months, male, no treated net, dwelling not sprayed, poorest quintile, urban, floor, wall and roof not finished. Environmental factors per standard deviation, except rainfall in quartiles against the lowest quartile. Colours as in Figures 2 and 3: child factors blue, household orange, environmental green. The aOR and interval for each row are printed on the right.</small>

### Sub-question 2: malaria prevalence by region

Figures 5 and 6 show the same regional figures in two ways. Each region's prevalence is the share of its tested children who were positive, weighted with the survey's sampling weights, so that each region's figure estimates its population of children under five rather than describing only the children sampled. The map in Figure 5 shades each of the 15 regions by its prevalence and prints the value inside it. Kampala is too small to hold its label, which sits outside with a line to the region. Figure 6 lists the regions in order from highest to lowest prevalence, with each region's 95% confidence interval as a bar and the number of children and survey clusters behind each estimate. The grey line marks the prevalence across all regions together, 9.1%.

![Figure 5](Code/outputs/figures/fig5_region_map.png)

<small><b>Figure 5.</b> Weighted percentage of children aged 0–59 months testing positive by microscopy, by region, 7,053 children in 316 survey clusters with a recorded location. Darker shading is higher prevalence. Region boundaries from the UDHS_Regions_2019 shapefile; its "South Central" and "North Central" regions are the survey's South Buganda and North Buganda.</small>

![Figure 6](Code/outputs/figures/fig6_region_ranked.png)

<small><b>Figure 6.</b> The regional prevalences of Figure 5 ranked from highest to lowest, each with its 95% confidence interval from the survey design (strata and clusters), labelled with the estimate, the interval, and the number of children and survey clusters it rests on. Interval limits below 1% are given to two decimals. Grey line: weighted prevalence across all 15 regions, 9.1%. Children in refugee-settlement clusters and in the two clusters without a verified location are not included, so West Nile's figure covers its host communities only.</small>

Prevalence was highest in Karamoja, 34.4% (95% CI 25.8–44.3), followed by West Nile, 22.0% (17.3–27.5), and Busoga, 21.2% (13.3–32.1). It was lowest in Kampala, 0.2% (0.03–1.5), Kigezi, 0.3% (0.04–1.9), and South Buganda, 0.6% (0.21–1.5); these three figures rest on 1, 1 and 5 children who tested positive. The higher figures lie in the north-east, north-west and east of the country, and the lower ones in the centre and south-west. Across all regions together, prevalence was 9.1% (7.4–11.0), from 7,053 children in 316 clusters. The test that all 15 regions have the same prevalence gave F = 15.5 on 14 and 311 degrees of freedom, p < 0.001.

### Sub-question 3: what if more homes were sprayed or had finished roofs

The scenarios start from where each region stands on the two levers. Figure 7 puts the regions in the same order as Figure 6 and shows three things for each: its malaria prevalence with the 95% interval, the share of its children living in a home sprayed in the past 12 months, and the share living under a finished roof. All three are weighted with the survey's sampling weights and measured over children, because children under five are the population of both the outcome and the scenarios.

![Figure 7](Code/outputs/figures/fig7_sq3_levers_by_region.png)

<small><b>Figure 7.</b> For each region, ordered by prevalence: weighted malaria prevalence with 95% confidence interval (as in Figure 6); weighted percentage of children in a dwelling sprayed against mosquitoes in the past 12 months; and weighted percentage of children under a finished roof. 7,053 children in 316 survey clusters; the spraying percentage leaves out the 41 children whose household did not know whether it had been sprayed.</small>

Spraying reached 66.4% of children in Bukedi, 60.7% in Lango and 44.4% in Teso, followed by Acholi at 18.4% and Busoga at 10.6%. It was below 7% in the other ten regions, and 12.2% across all regions. Finished roofs covered 6.4% of children in Karamoja, 14.9% in Acholi, 17.2% in West Nile, 23.4% in Teso and 32.4% in Lango. They covered more than 70% in each of the other ten regions, and 73.7% across all regions. In Karamoja and West Nile, the two regions with the highest prevalence, spraying reached 1.6% and 1.4% of children.

The scenarios divide children into four groups by these two levers (Appendix, Figure A2). Among children in homes that were neither sprayed nor had a finished roof, 24.3% tested positive (2,077 children). The share was 5.9% with a finished roof only (3,921 children), 5.5% with spraying only (547 children), and 3.2% with both (467 children).

Across all regions, raising spraying to 90% of children lowered prevalence in the scenarios from 9.1% to 3.5% (range 2.6–5.3). Raising finished roofs to the national share lowered it to 7.5% (6.3–9.7), and both together to 2.8% (2.0–4.4). With both levers, the largest falls were in Karamoja, from 34.4% to 7.6% (4.5–13.1), West Nile, from 22.0% to 4.7% (2.9–7.6), and Busoga, from 21.2% to 8.1% (4.5–15.0). In Kampala, Kigezi and South Buganda, where prevalence was below 1%, it fell by less than half a percentage point. The roof scenario left prevalence unchanged in the nine regions where finished roofs already covered more than 73.7% of children.

Figures 8 and 9 come from the transmission model. Figure 8 follows it over the three years after both levers are raised, in Karamoja, Bukedi and Teso. Each line is the share of children or of mosquitoes in one compartment, and the dotted line marks 1% of children infected. Figure 9 shows, on the left, each region's reproduction number now and under each scenario: a point left of the vertical line means that transmission would die out. On the right it shows the share of children in sprayed homes at which R<sub>c</sub> falls to 1.

At current coverage, R<sub>c</sub> was above 1 in every region, from 1.02 in Kampala (range 1.00–1.10) and Kigezi (1.00–1.15) to 16.9 in Karamoja (5.5–30.1). With finished roofs raised to the national share alone, it stayed above 1 in every region. With spraying at 90% alone, it fell below 1 in 12 regions and stayed above 1 in Karamoja (2.14, 0.69–3.93), Lango (1.56, 0.71–3.39) and Busoga (1.12, 0.47–2.71). With both, it fell below 1 in every region except Busoga, where finished roofs already covered more than the national share. In Karamoja it fell to 0.70 (0.22–1.36). If every child lived in a sprayed home under a finished roof, R<sub>c</sub> would be 0.17% of R<sub>0</sub>.

Once both levers were raised, the share of mosquitoes that were infectious fell within weeks, and the share of children infected followed over months. At central values prevalence halved in 85 to 125 days in every region, and the 2.5th–97.5th percentiles within regions ran from 50 to 225 days. It fell below 1% after 455 days in Karamoja (217–922) and 595 days in Busoga (245–1,196); in Busoga it was still above 1% after five years in 21 of the 100 draws, and in Karamoja in 4. With finished roofs at the national share, the spraying needed to bring R<sub>c</sub> below 1 at central values ran from 4.0% of children in Kigezi to 91.3% in Busoga. At a published R<sub>0</sub> of 30 it ran from 49.0% (Kampala) to 92.4% (Lango), and at 115 from 88.8% (Kampala) to 99.9%. At 815, no coverage of the two levers brought R<sub>c</sub> below 1.

![Figure 8](Code/outputs/figures/fig8_sq3_compartments.png)

<small><b>Figure 8.</b> Share of children and of mosquitoes in each compartment of the transmission model over the 36 months after spraying is raised to 90% of children and finished roofs to 73.7% where below it, in Karamoja, Bukedi and Teso (the regions with the highest prevalence, the highest current spraying, and the median prevalence). Top: children infected (I) and in the prepatent stage before parasites are detectable (E). Bottom: mosquitoes infectious (I) and infected but not yet infectious (E). The susceptible compartment is the remainder. Each panel has its own vertical scale. Model calibrated to each region's prevalence, central parameter values. Dotted line: 1% of children. The other twelve regions are in the appendix (Figure A3).</small>

![Figure 9](Code/outputs/figures/fig9_sq3_reproduction.png)

<small><b>Figure 9.</b> Left: the reproduction number under current coverage (R<sub>c</sub>, open circle) and under each scenario, by region, on a log scale; bars are the 2.5th–97.5th percentiles of 2,000 parameter draws, shown for now and for both levers together. Where raising roofs changes nothing, the spraying triangle lies under the circle for both levers. Vertical line: R<sub>c</sub> = 1. Right: the share of children in sprayed homes at which R<sub>c</sub> falls to 1, with finished roofs raised to 73.7% where below it, at the R<sub>0</sub> calibrated from the survey and at published entomological values of 30 and 115 (Smith et al., 2007); at a published value of 815 no coverage of these two levers brings R<sub>c</sub> below 1. Dotted line: 90% spraying. Regions in the order of Figure 6.</small>

## Discussion

*Written in step 5, organised by theme rather than by sub-question.*

## Limitations

*Written in step 5, alongside the discussion. What qualifies the findings taken together, collected in one place.*

## Disclaimer

This report was written with the help of agentic AI at every stage: importing and describing the data, cleaning it, framing the questions, choosing and fitting the models, producing the figures, and drafting the text. Each step was directed and reviewed by the author, who agreed every method before it was applied, and each number reported here comes from code that can be re-run. The record of what was done, including what was tried and abandoned, is in the appendix.

## Appendix

*A pointer to [Appendix.md](Appendix.md), where the data, the decisions and the full workings are recorded.*

## References

Bretscher, M.T., Maire, N., Chitnis, N., Felger, I., Owusu-Agyei, S. and Smith, T. (2011). [The distribution of *Plasmodium falciparum* infection durations](https://doi.org/10.1016/j.epidem.2011.03.002). *Epidemics*, 3(2), 109–118.

Mandal, S., Sarkar, R.R. and Sinha, S. (2011). [Mathematical models of malaria – a review](https://doi.org/10.1186/1475-2875-10-202). *Malaria Journal*, 10, 202.

Ministry of Health Uganda (2023). [Malaria Reduction and Elimination Strategic Plan 2021–2025, revised at mid-term, December 26, 2023](https://mesamalaria.org/wp-content/uploads/2026/07/MALARIA-REDUCTION-AND-ELIMINATION-STRATEGIC-PLAN-2021-2025.pdf). The Republic of Uganda, Ministry of Health.

Roestenberg, M., O'Hara, G.A., Duncan, C.J.A., Epstein, J.E., Edwards, N.J., Scholzen, A., van der Ven, A.J.A.M., Hermsen, C.C., Hill, A.V.S. and Sauerwein, R.W. (2012). [Comparison of clinical and parasitological data from controlled human malaria infection trials](https://doi.org/10.1371/journal.pone.0038434). *PLOS ONE*, 7(6), e38434.

Smith, D.L. and McKenzie, F.E. (2004). [Statics and dynamics of malaria infection in *Anopheles* mosquitoes](https://doi.org/10.1186/1475-2875-3-13). *Malaria Journal*, 3, 13.

Smith, D.L., Dushoff, J., Snow, R.W. and Hay, S.I. (2005). [The entomological inoculation rate and *Plasmodium falciparum* infection in African children](https://doi.org/10.1038/nature04024). *Nature*, 438(7067), 492–495.

Smith, D.L., McKenzie, F.E., Snow, R.W. and Hay, S.I. (2007). [Revisiting the basic reproductive number for malaria and its implications for malaria control](https://doi.org/10.1371/journal.pbio.0050042). *PLOS Biology*, 5(3), e42.

Smith, D.L., Battle, K.E., Hay, S.I., Barker, C.M., Scott, T.W. and McKenzie, F.E. (2012). [Ross, Macdonald, and a theory for the dynamics and control of mosquito-transmitted pathogens](https://doi.org/10.1371/journal.ppat.1002588). *PLOS Pathogens*, 8(4), e1002588.

Tusting, L.S., Willey, B., Lucas, H., Thompson, J., Kafy, H.T., Smith, R. and Lindsay, S.W. (2013). [Socioeconomic development as an intervention against malaria: a systematic review and meta-analysis](https://doi.org/10.1016/S0140-6736(13)60851-X). *The Lancet*, 382(9896), 963–972.

Uganda National Malaria Control Division (NMCD), Uganda Bureau of Statistics (UBOS) and ICF (2020). [Uganda Malaria Indicator Survey 2018-19](https://www.dhsprogram.com/pubs/pdf/MIS34/MIS34.pdf). Kampala, Uganda, and Rockville, Maryland, USA: NMCD, UBOS and ICF.

World Health Organization (2025). [New tools saved a million lives from malaria last year but progress under threat as drug resistance rises](https://www.who.int/news/item/04-12-2025-new-tools-saved-a-million-lives-from-malaria-last-year-but-progress-under-threat-as-drug-resistance-rises). News release, 4 December 2025. Geneva: World Health Organization.

World Health Organization (2026). [WHO guidelines for malaria, 10 September 2026](https://doi.org/10.2471/B09879). Geneva: World Health Organization.
