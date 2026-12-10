# [Title]

*Suggested at the end of step 6, once the argument is settled.*

## Abstract

*Written last, in step 6, after every other section is final.*

## Introduction

*Background and prior literature to be added later.*

We look at malaria infection in children under five in Uganda, as found by microscopy of a blood smear in the 2018–19 Uganda Malaria Indicator Survey. Each tested child is linked to three sets of characteristics. For the child: age, sex, and whether they slept under an insecticide-treated net. For the household: wealth, the materials of the floor, walls and roof, whether the dwelling had been sprayed against mosquitoes, and urban or rural residence. For the surroundings of the survey cluster: rainfall, day and night land surface temperature, vegetation, soil moisture and altitude. The environmental measures come from satellite products for the one or two months before the interview.

The questions we look at here are of association rather than cause. We fit a logistic regression of infection on all of these characteristics together. This gives each factor's odds ratio adjusted for the others, and we rank the factors by the strength of their association. We also estimate malaria prevalence in each of Uganda's 15 regions, using the survey's sampling weights, and map it.

1. Which factors are most strongly associated with malaria infection in children under five, and how large is each association?
2. How does malaria prevalence among children under five differ across Uganda's regions?

## Methods

*Written in step 4, one sub-heading per sub-question, in step with `Results`.*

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

### Sub-question 2: malaria prevalence by region

Figures 3 and 4 show the same regional figures in two ways. Each region's prevalence is the share of its tested children who were positive, weighted with the survey's sampling weights, so that each region's figure estimates its population of children under five rather than describing only the children sampled. The map in Figure 3 shades each of the 15 regions by its prevalence and prints the value inside it. Kampala is too small to hold its label, which sits outside with a line to the region. Figure 4 lists the regions in order from highest to lowest prevalence and gives the number of children and survey clusters behind each estimate. The grey line marks the prevalence across all regions together, 9.1%. Neither figure shows how uncertain each region's figure is.

![Figure 3](Code/outputs/figures/fig3_region_map.png)

<small><b>Figure 3.</b> Weighted percentage of children aged 0–59 months testing positive by microscopy, by region, 7,053 children in 316 survey clusters with a recorded location. Darker shading is higher prevalence. Region boundaries from the UDHS_Regions_2019 shapefile; its "South Central" and "North Central" regions are the survey's South Buganda and North Buganda.</small>

![Figure 4](Code/outputs/figures/fig4_region_ranked.png)

<small><b>Figure 4.</b> The regional prevalences of Figure 3 ranked from highest to lowest, each labelled with its weighted percentage and the number of children and survey clusters it rests on. Grey line: weighted prevalence across all 15 regions, 9.1%. Children in refugee-settlement clusters and in the two clusters without a verified location are not included, so West Nile's figure covers its host communities only. No uncertainty interval is shown.</small>

Prevalence was highest in Karamoja, 34.4%, followed by West Nile, 22.0%, and Busoga, 21.2%. It was lowest in Kampala, 0.2%, Kigezi, 0.3%, and South Buganda, 0.6%; these three figures rest on 1, 1 and 5 children who tested positive. The higher figures lie in the north-east, north-west and east of the country, and the lower ones in the centre and south-west.

## Discussion

*Written in step 5, organised by theme rather than by sub-question.*

## Limitations

*Written in step 5, alongside the discussion. What qualifies the findings taken together, collected in one place.*

## Disclaimer

This report was written with the help of agentic AI at every stage: importing and describing the data, cleaning it, framing the questions, choosing and fitting the models, producing the figures, and drafting the text. Each step was directed and reviewed by the author, who agreed every method before it was applied, and each number reported here comes from code that can be re-run. The record of what was done, including what was tried and abandoned, is in the appendix.

## Appendix

*A pointer to [Appendix.md](Appendix.md), where the data, the decisions and the full workings are recorded.*

## References

*Added as sources are cited. Always the last section.*
