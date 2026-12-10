# [Title]

*Suggested at the end of step 6, once the argument is settled.*

## Abstract

*Written last, in step 6, after every other section is final.*

## Introduction

*Background and prior literature to be added later.*

We look at malaria infection in children under five in Uganda, as found by microscopy of a blood smear in the 2018–19 Uganda Malaria Indicator Survey. Each tested child is linked to three sets of characteristics. For the child: age, sex, and whether they slept under an insecticide-treated net. For the household: wealth, the materials of the floor, walls and roof, whether the dwelling had been sprayed against mosquitoes, and urban or rural residence. For the surroundings of the survey cluster: rainfall, day and night land surface temperature, vegetation, soil moisture and altitude. The environmental measures come from satellite products for the one or two months before the interview.

The questions we look at here are of association rather than cause. We fit a logistic regression of infection on all of these characteristics together. This gives each factor's odds ratio adjusted for the others, and we rank the factors by the strength of their association. We also estimate malaria prevalence in each of Uganda's 15 regions, using the survey's sampling weights, and map it.

Finally, we set up a model of malaria transmission between people and mosquitoes for each region, matched to that region's observed prevalence. With it we ask how prevalence among young children might change if more homes were sprayed with insecticide or had finished roofs. The model's transmission parameters come from published studies, and its results are "what if" scenarios rather than forecasts.

1. Which factors are most strongly associated with malaria infection in children under five, and how large is each association?
2. How does malaria prevalence among children under five differ across Uganda's regions?
3. In a model of transmission between people and mosquitoes, matched to each region's prevalence, how would malaria prevalence among children under five change if more homes were sprayed with insecticide or had finished roofs?

## Methods

### Data

The data are from the 2018–19 Uganda Malaria Indicator Survey, a household survey run with the DHS Program and designed to be representative at the national and regional levels (Uganda National Malaria Control Division et al., 2020). The interviews in the data took place in December 2018 and January 2019. In surveyed households, children aged 0–59 months were tested for malaria with both a rapid diagnostic test and microscopy of a blood smear. We use the microscopy result. The survey's rapid test detects the HRP2 antigen, which stays in the blood for one to five weeks after effective treatment, so it cannot tell a current infection from one recently treated (World Health Organization, 2026). Of the 7,780 children with a positive or negative smear result, we use the 7,053 living in the 316 survey clusters with a recorded location. The 727 children left out are 674 in 22 refugee-settlement clusters, whose locations the survey withholds, and 53 in two clusters whose location could not be verified. Our results therefore describe Uganda's non-refugee population. Household wealth, housing materials and indoor spraying come from the household interview. Floor, wall and roof are grouped as finished or not finished using the survey's own classification of materials.

The environmental factors are satellite-derived estimates, extracted through Google Earth Engine as averages over 2 km around each cluster's recorded location. They are rainfall (CHIRPS), day and night land surface temperature and the vegetation indices NDVI and EVI (MODIS), and soil moisture (SMAP), each for the calendar month or months before the interview month. Altitude comes from an elevation model. The survey displaces each cluster's recorded location by up to 2 km in towns and 5 km in rural areas, and by up to 10 km for 1% of rural clusters, to protect respondents. The environmental values therefore describe the area around a cluster rather than its exact site. No missing value was imputed. The 41 children whose household did not know whether it had been sprayed are kept as a separate category, and the 4 whose wall material was recorded only as "other" are left out of the regression.

### Sub-question 1: factors associated with malaria infection

We fitted a logistic regression of the microscopy result on all the factors together, so that each odds ratio is adjusted for the others. The sample is the 7,053 children in survey clusters with a recorded location, less 4 whose wall material was recorded only as "other": 7,049 children, of whom 784 tested positive. Age enters in 12-month bands and household wealth as quintiles. Indoor spraying has a third category for the 41 children whose household did not know whether it had been sprayed. Floor, wall and roof enter as finished or not finished. The environmental factors enter per standard deviation, except rainfall in each of the two months before the interview. Its relationship with the log-odds of infection departed from a straight line, so under a rule set before fitting it enters as quartiles. We left out land surface temperature two months before the interview and the EVI vegetation index, because they moved almost in step with the month-before temperatures and with NDVI (rank correlations 0.91 to 0.96).

Children in the same survey cluster share their surroundings, so the 95% confidence intervals use standard errors clustered on the 316 survey clusters. The model is unweighted, and a version using the survey's sampling weights was fitted as a check. Household wealth and housing materials are both in the model, and the survey's wealth index is built partly from the same materials, so each odds ratio for wealth or housing is net of the other. We test the null hypothesis that every odds ratio equals 1 with a joint Wald test, and rank the factors by the joint Wald statistic of each factor's terms. The assumption checks (linearity in the logit, collinearity, separation and the number of positive cases per estimated parameter) are in the appendix.

### Sub-question 2: malaria prevalence by region

Each region's prevalence is the share of its tested children who were positive, weighted with the survey's sampling weights. The 7,053 children are treated as a subgroup of the full survey, so the uncertainty is calculated from the whole sampling design: its 16 strata and 340 survey clusters, including those outside the subgroup. The 95% confidence intervals use the variance from this design and are calculated on the log-odds scale. On that scale, the interval for a region with very few positive children cannot fall below zero. We test the null hypothesis that all 15 regions have the same prevalence with a design-based Wald test.

## Results

### Sub-question 1: factors associated with malaria infection
#### Child and household factors
To explore which factors are linked to malaria infection, Figure 1 compares the share of children testing positive across the groups of each child and household factor. Each bar is one group of children, labelled with the percentage who tested positive and the number of children in it (n). The grey line is the rate for all 7,053 children together, 11.1%, so a bar above the line is a group in which malaria was more common than overall.

![Figure 1](Code/outputs/figures/fig1_positivity_by_factor.png)

<small><b>Figure 1.</b> Percentage of children aged 0–59 months testing positive by microscopy, by group, for each child factor (blue) and household factor (orange). Unweighted; 7,053 children in the 316 survey clusters with a recorded location, of whom 784 tested positive. Age is shown in 12-month bands. "Finished" floor, wall and roof follow the Demographic and Health Surveys classification of materials. The spraying chart leaves out 41 children whose household did not know whether it had been sprayed, and the wall chart 4 children whose wall material was recorded only as "other". No uncertainty interval is shown.</small>

The largest differences were by household wealth and by roof material. Malaria fell as household wealth rose, from 20.1% of children in the poorest households to 1.0% in the richest. It was higher under unfinished roofs, such as grass-thatch, than under finished ones such as metal sheets, 20.4% compared with 5.6%, and floors and walls of unfinished materials showed differences in the same direction. Malaria was also more common in older children, rising from 4.4% in children under one year to 15.7% in children aged four. It was more common in rural than in urban households, 12.9% compared with 4.3%, and among children who had not slept under a treated net or whose home had not been sprayed. Boys and girls had almost the same rate.

Each chart looks at one factor on its own, and many of these factors go together: poorer households are more often rural and more often live in houses made of unfinished materials. The figure therefore cannot say which factor matters most once the others are taken into account; the logistic regression, reported below, does that.

#### Environmental factors
The environmental factors are measured for the survey cluster, not the child, so Figure 2 plots clusters rather than children. Each point is one cluster in one interview month, placed by its value of the factor and the share of its tested children who were positive, and sized by the number of children tested. Many points lie on the zero line, because in 164 of the 318 cluster-months no tested child was positive. The black line is the share positive within each tenth of the clusters, taken in order along the horizontal axis. It summarises the points beneath it and is not a fitted model.

![Figure 2](Code/outputs/figures/fig2_positivity_by_environment.png)

<small><b>Figure 2.</b> Percentage of tested children who were positive, against each environmental factor of their survey cluster: rainfall (CHIRPS) and soil moisture (SMAP), day and night land surface temperature (MODIS), the vegetation indices NDVI and EVI (MODIS), and altitude from an elevation model. Values are averages over 2 km around the cluster's location, for the calendar month before the interview month or the month before that. One point per cluster and interview month, 318 points from 316 clusters, 7,053 children; point area shows the number of children tested. Black line: share positive within each tenth of the clusters. Unweighted.</small>

The share of children testing positive was lower at higher altitude, from 17.6% in the lowest tenth of clusters to 3.9% in the highest. It was lowest in the coolest clusters: along night surface temperature in the month before the interview, it rose from 1.6% in the coolest tenth to 17.8% in the fifth, and day temperature rose similarly across its cooler tenths. Rainfall and the two vegetation indices did not move in one steady direction. As in Figure 1, each chart takes one factor on its own, and several of these factors move together, such as temperature, vegetation and altitude (Appendix, Figure A1).

#### Adjusted associations

In the logistic regression of 7,049 children (784 positive, 316 clusters), the joint test that every odds ratio equals 1 gave χ² = 481.6 on 27 degrees of freedom, p < 0.001. Ranked by their joint Wald statistic, the factors most strongly associated with infection were age, household wealth, indoor spraying, roof material and treated-net use. Compared with children under one year, the adjusted odds of infection were 2.13 (95% CI 1.49–3.05) at 12–23 months and 4.79 (3.45–6.64) at 48–59 months. They were lower among children who had slept under a treated net (adjusted odds ratio 0.67, 0.55–0.81), in homes sprayed in the past year (0.23, 0.13–0.39), under a finished roof (0.34, 0.22–0.52), and in the richer and richest wealth quintiles compared with the poorest (0.35, 0.21–0.57; 0.09, 0.04–0.20). They were higher with a finished wall (1.90, 1.23–2.95), and per standard deviation of day surface temperature (1.43, 1.06–1.93) and of NDVI (1.41, 1.04–1.89). For sex, residence, floor material, soil moisture, night surface temperature, altitude and both rainfall factors, the 95% intervals include 1. With the survey's sampling weights, the intervals for the richer wealth quintile, finished wall and NDVI also include 1 (Appendix).

Figure 3 shows every adjusted odds ratio from the model. Each row is one term, compared with its reference group: a point left of the vertical line at 1 means lower odds of infection than the reference, and a point to the right means higher odds. A horizontal bar that crosses the line is an interval that includes 1.

![Figure 3](Code/outputs/figures/fig3_sq1_forest.png)

<small><b>Figure 3.</b> Adjusted odds ratios of malaria infection with 95% confidence intervals, from one logistic regression of 7,049 children (784 positive) with standard errors clustered on 316 survey clusters; unweighted. Horizontal axis on a log scale. References: age 0–11 months, male, no treated net, dwelling not sprayed, poorest quintile, urban, floor, wall and roof not finished. Environmental factors per standard deviation, except rainfall in quartiles against the lowest quartile. Colours as in Figures 1 and 2: child factors blue, household orange, environmental green. The aOR and interval for each row are printed on the right.</small>

### Sub-question 2: malaria prevalence by region

Figures 4 and 5 show the same regional figures in two ways. Each region's prevalence is the share of its tested children who were positive, weighted with the survey's sampling weights, so that each region's figure estimates its population of children under five rather than describing only the children sampled. The map in Figure 4 shades each of the 15 regions by its prevalence and prints the value inside it. Kampala is too small to hold its label, which sits outside with a line to the region. Figure 5 lists the regions in order from highest to lowest prevalence, with each region's 95% confidence interval as a bar and the number of children and survey clusters behind each estimate. The grey line marks the prevalence across all regions together, 9.1%.

![Figure 4](Code/outputs/figures/fig4_region_map.png)

<small><b>Figure 4.</b> Weighted percentage of children aged 0–59 months testing positive by microscopy, by region, 7,053 children in 316 survey clusters with a recorded location. Darker shading is higher prevalence. Region boundaries from the UDHS_Regions_2019 shapefile; its "South Central" and "North Central" regions are the survey's South Buganda and North Buganda.</small>

![Figure 5](Code/outputs/figures/fig5_region_ranked.png)

<small><b>Figure 5.</b> The regional prevalences of Figure 4 ranked from highest to lowest, each with its 95% confidence interval from the survey design (strata and clusters), labelled with the estimate, the interval, and the number of children and survey clusters it rests on. Interval limits below 1% are given to two decimals. Grey line: weighted prevalence across all 15 regions, 9.1%. Children in refugee-settlement clusters and in the two clusters without a verified location are not included, so West Nile's figure covers its host communities only.</small>

Prevalence was highest in Karamoja, 34.4% (95% CI 25.8–44.3), followed by West Nile, 22.0% (17.3–27.5), and Busoga, 21.2% (13.3–32.1). It was lowest in Kampala, 0.2% (0.03–1.5), Kigezi, 0.3% (0.04–1.9), and South Buganda, 0.6% (0.21–1.5); these three figures rest on 1, 1 and 5 children who tested positive. The higher figures lie in the north-east, north-west and east of the country, and the lower ones in the centre and south-west. Across all regions together, prevalence was 9.1% (7.4–11.0), from 7,053 children in 316 clusters. The test that all 15 regions have the same prevalence gave F = 15.5 on 14 and 311 degrees of freedom, p < 0.001.

### Sub-question 3: what if more homes were sprayed or had finished roofs

The transmission model starts from where each region stands on the two levers. Figure 6 puts the regions in the same order as Figure 5 and shows three things for each: its malaria prevalence with the 95% interval, the share of its children living in a home sprayed in the past 12 months, and the share living under a finished roof. All three are weighted with the survey's sampling weights and measured over children, because children under five are both the outcome's population and the model's.

![Figure 6](Code/outputs/figures/fig6_sq3_levers_by_region.png)

<small><b>Figure 6.</b> For each region, ordered by prevalence: weighted malaria prevalence with 95% confidence interval (as in Figure 5); weighted percentage of children in a dwelling sprayed against mosquitoes in the past 12 months; and weighted percentage of children under a finished roof. 7,053 children in 316 survey clusters; the spraying percentage leaves out the 41 children whose household did not know whether it had been sprayed.</small>

Spraying reached 66.4% of children in Bukedi, 60.7% in Lango and 44.4% in Teso, followed by Acholi at 18.4% and Busoga at 10.6%. It was below 7% in the other ten regions, and 12.2% across all regions. Finished roofs covered 6.4% of children in Karamoja, 14.9% in Acholi, 17.2% in West Nile, 23.4% in Teso and 32.4% in Lango. They covered more than 70% in each of the other ten regions, and 73.7% across all regions. In Karamoja and West Nile, the two regions with the highest prevalence, spraying reached 1.6% and 1.4% of children.

The model divides children into four groups by these two levers. Figure 7 shows how many children are in each group and the share of them who tested positive.

![Figure 7](Code/outputs/figures/fig7_sq3_irs_roof_groups.png)

<small><b>Figure 7.</b> Percentage of children testing positive by microscopy in each combination of dwelling spraying (past 12 months) and roof material, with the number of children in each group. Unweighted; 7,012 children whose household knew whether it had been sprayed, 781 of them positive. Grey line: all 7,012 children, 11.1%. Each group is compared with no other factor held fixed; the adjusted associations are in Figure 3.</small>

Among children in homes that were neither sprayed nor had a finished roof, 24.3% tested positive (2,077 children). The share was 5.9% with a finished roof only (3,921 children), 5.5% with spraying only (547 children), and 3.2% with both (467 children).

## Discussion

*Written in step 5, organised by theme rather than by sub-question.*

## Limitations

*Written in step 5, alongside the discussion. What qualifies the findings taken together, collected in one place.*

## Disclaimer

This report was written with the help of agentic AI at every stage: importing and describing the data, cleaning it, framing the questions, choosing and fitting the models, producing the figures, and drafting the text. Each step was directed and reviewed by the author, who agreed every method before it was applied, and each number reported here comes from code that can be re-run. The record of what was done, including what was tried and abandoned, is in the appendix.

## Appendix

*A pointer to [Appendix.md](Appendix.md), where the data, the decisions and the full workings are recorded.*

## References

Uganda National Malaria Control Division (NMCD), Uganda Bureau of Statistics (UBOS) and ICF (2020). [Uganda Malaria Indicator Survey 2018-19](https://www.dhsprogram.com/pubs/pdf/MIS34/MIS34.pdf). Kampala, Uganda, and Rockville, Maryland, USA: NMCD, UBOS and ICF.

World Health Organization (2026). [WHO guidelines for malaria, 10 September 2026](https://doi.org/10.2471/B09879). Geneva: World Health Organization.
