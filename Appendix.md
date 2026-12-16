# Appendix

*The running record. Filled from the first step, not at the end. Everything that does not belong in the report belongs here: the workings, the diagnostics, the decisions and what each one cost.*

## Data Summary

*Status: scope decisions taken; the analysis dataset is built (`Code/outputs/data/analysis.parquet`, 7,053 children). The description of the old two-column environmental export has been reduced to a note, since it is not used. PR and HR variables that were not selected are named once and not described. Step 1 closed on 2026-11-12. On 2026-12-07, during step 2, the scope was changed to drop the children without a location (see Building the analysis dataset). All counts are unweighted, from `Code/01_describe_sources.py` (full output in `Code/outputs/01_describe/describe.txt`) and the build scripts' logs.*

### Provenance

The DHS files are from the **2018–19 Uganda Malaria Indicator Survey (UMIS)**, not the Uganda Demographic and Health Survey. Three things in the files show this: the survey code `hv000 = UG7`, the GPS year `DHSYEAR = 2018`, and `UGGE7IFL/DATA_NOTE.txt`, which is headed "Data Note - 2018 Uganda MIS (UGGE7IFL)". The `7I` in the file names is the DHS Program's code for this survey. The project brief calls the person file "UDHS Malaria Survey Data", which should be corrected to UMIS 2018–19.

The download date and account are not recorded in the files. The DHS file timestamps are 26–27 March 2026. The DHS Program dataset page (`dhsprogram.com/data/dataset/Uganda_MIS_2018.cfm`) refuses scripted requests (HTTP 403), so its contents have not been checked against the files. The survey report (DHS publication MIS34) was downloaded by the user on 2026-12-10, filed as `Attachments/literature/UMIS_2018-19_report_MIS34.pdf` (git-ignored; SHA-256 `7e7cea59…`), and read for the points cited here (Uganda National Malaria Control Division et al., 2020). It confirms the survey design used throughout: "representative at the national and regional levels, and for urban and rural areas" (p. 23). Interviews ran in December and January in every region listed (p. 138).

| File | What it is | Origin | SHA-256 |
| --- | --- | --- | --- |
| `UGPR7IFL.DTA` | Household Member Recode (PR), Stata | DHS Program, UMIS 2018–19 | `929b7fb5011c32c7621161ba88e19ea4d09f4577ec873cc9ae09548aa474a712` |
| `UGHR7IFL.DTA` | Household Recode (HR), Stata | DHS Program, UMIS 2018–19 | `9abaecd83a4d005ad06f496bb9b723586a0f9ad46dbe5cf9aee72398c90efa59` |
| `UGGE7IFL/UGGE7IFL.shp` (+ `.dbf`, `.shx`, `.prj`, `.cpg`, `.sbn`, `.sbx`, `.shp.xml`) | Cluster GPS points | DHS Program, UMIS 2018–19 | `.shp` `7db80af9806421e4b0f20eccbcb0e864c8b43634ee9a19bc0e8201bec4aa3684`; `.dbf` `a5d49d8de5da5cc8690ab5969313648441a39f6fd0f5a127f19290902518a3d6` |
| `UGGE7IFL/DATA_NOTE.txt`, `DHS_README.txt`, `GPS_Displacement_README.txt` | DHS documentation of the GPS file | DHS Program | `254fe94f…`, `0f5e0baf…`, `c493dc13…` |
| `UGGE7IFL.shp` (Attachments root) | Byte-identical copy of `UGGE7IFL/UGGE7IFL.shp` with no sidecar files, so it cannot be opened on its own. Kept at the user's request; not read by any script. | Copy | `7db80af9806421e4b0f20eccbcb0e864c8b43634ee9a19bc0e8201bec4aa3684` |
| `Region/UDHS_Regions_2019.shp` (+ `.dbf`, `.shx`, `.prj`) | Region polygons | Not the DHS Program. The attribute table records a source path to Ministry of Health GML files prepared for DHIS2 (HISP). Publisher and date unconfirmed. | `.shp` `740c3b8334f429e975af00f763a7ed28f4316d79e1d80c7b641e37dd7087dd45`; `.dbf` `3f9aba921cc3bf3ed886dd298950d15ca2c932be4c7ba84634a443da785e4969` |
| `malaria_points_for_gee.csv` | Derived: tested children with cluster coordinates, prepared as input to Google Earth Engine | Derived from PR and GE outside this workspace; no script present | `cbcd2d88dcd5380d36d28f0949cf7e6717f8a4031c3078fbb5fe3c02eb1520de` |
| `Uganda_Malaria_Env_Full.csv` (not used) | Old two-column Earth Engine export, a re-saved copy | GEE export made outside this workspace by the commented-out script. The user decided to move it to trash; still on disk because the Obsidian CLI is not enabled. | `e1c0c74550ec0153a139caada23406154cf37eafda33d7d88f7f93e0089da678` |
| `Uganda_Malaria_Env_Full-new.csv` (current) | Nine-column Earth Engine export from the active script: rainfall, day and night land surface temperature, NDVI, EVI, soil moisture (see Derived CSVs) | GEE export, attached by the user 2026-11-12 14:48, replacing the file of the same name below | `1e9900d8025202c84603c9370eebafc37eb558e22548008090d1829c6292fbdc` |
| `Uganda_Malaria_Env_Full-new.csv` (superseded, no longer on disk) | Two-column export, the full-precision original of `Uganda_Malaria_Env_Full.csv` | Attached by the user earlier on 2026-11-12; overwritten by the nine-column file | `fad1d8f3ef6a66f0c3fd65f2497e0c0579f7d3bf3ddd899f28a3d9573d780df8` |
| `Earth_Engine_Script_code.txt` | Google Earth Engine JavaScript, pasted as text by the user on 2026-11-12 because it could not be downloaded. Two versions: an active one and a commented-out one. | User's GEE project (`projects/my-malaria-research-project`) | `634c5bc47b864004772101c1ceec13b7239ababafdedc0e77332ce9b756c8651` |

Best available form of the data. There are four UMIS rounds: 2009, 2014–15, 2018–19 and 2024–25. A web search returned a DHS Program dataset page for the **2024–25 UMIS** (fieldwork 29 November 2024 – 3 February 2025, 322 clusters, according to the World Bank Microdata Library catalogue entry `UGA_2024_MIS_v01_M`). It lists household, household member and geographic files behind registered access. Search results give the file names as `UGPR91DT`, `UGHR91DT`, `UGGE91FL`, and a geospatial covariates file `UGGC91FL`. Neither page could be opened by script, so this is unverified. The DHS Program also publishes geospatial covariate files for some surveys; whether one exists for the 2018–19 survey has not been checked.

**Decision (survey round): the 2018–19 UMIS only.** Taken by the user. Reason: it is the data already obtained, and every file supplied belongs to this one round. Rejected: the 2024–25 round instead of it, and several rounds pooled. Cost: the analysis covers one survey of about two months' fieldwork (December 2018 – January 2019). There is no variation between survey years, and the most recent round is not used. A one-catalogue description says the 2024–25 round may have tested a different age range and used PCR. That is unverified and now has no bearing on this analysis.

### Structure and linkage

| File | Rows | Columns | Unit of observation | Key | Duplicates on key |
| --- | --- | --- | --- | --- | --- |
| PR | 45,767 | 236 | Household member | `hv001`, `hv002`, `hvidx` | 0 |
| HR | 8,957 | 1,829 | Household | `hv001`, `hv002` | 0 |
| GE | 340 | 20 + geometry | Survey cluster | `DHSCLUST` (= `hv001`) | 0 |

All 8,957 households in PR match HR, and all 340 PR clusters match GE in both directions. Interviews were held in two calendar months: December 2018 (`hv008` = 1428; 16,935 persons) and January 2019 (`hv008` = 1429; 28,832 persons). There are 16 sampling strata (`hv022`): the 15 regions plus "refugee settlements". The region variable `hv024` has 15 values, and the refugee clusters are assigned to the region they lie in. `hv025` is urban (9,639 persons), rural (32,647) or refugee (3,481). `shdistrict` holds 123 labelled districts. The sample weight `hv005` is stored as an integer with 6 implied decimals.

### Malaria test results (PR)

Children aged 0–59 months are tested: 8,125 children are eligible, and 7,780 have a usable microscopy result (the rest were not present, refused, or had an unusable sample). Both test results are biomarker measurements, not reports or model outputs.

| Variable | Label | Coding and counts among the 7,780 (unweighted) |
| --- | --- | --- |
| `hml32` (outcome) | final result of malaria from blood smear (microscopy) | 0 negative 6,897; 1 positive 883 |
| `hml35` (carried, not the outcome) | result of malaria rapid test (RDT) | 0 negative; 1 positive; present for all 7,780 |

The RDT was the "SD BIOLINE Malaria Ag P.f. (HRP-II)" test, which "detects the histidine-rich protein II antigen" of *P. falciparum* (Uganda National Malaria Control Division et al., 2020, p. 29). Children who tested positive were given malaria medication (p. 29).

### Household and person characteristics

The selected variables, as carried in the analysis dataset. Codes are DHS codes.

| Variable | Source file | Meaning | Coding / unit |
| --- | --- | --- | --- |
| `hv104` | PR | sex | 1 male, 2 female |
| `hml16a` | PR | age in months (corrected from the individual file) | months, 0–59 |
| `hml19` | PR | slept under an ever-treated net last night | 0 no, 1 yes |
| `hv253` | HR | dwelling sprayed against mosquitoes (IRS) in last 12 months | 0 no, 1 yes; "don't know" set to missing |
| `hv270` | HR | wealth index quintile | 1 poorest … 5 richest. DHS builds the index as a principal-components score from asset and housing items, so it is a constructed score, not a measurement. |
| `hv213`, `hv214`, `hv215` | HR | main floor, wall and roof material | DHS categorical codes (e.g. roof: thatch 2,986, iron sheets 5,737 households in HR). Kept as the source of the grouped variables below. |
| `floor_finished`, `wall_finished`, `roof_finished` | derived from `hv213`, `hv214`, `hv215` | finished floor, wall, roof | 1 finished (DHS code 30s), 0 natural or rudimentary (10s, 20s), missing for "other" (96). See the housing decision under Building the analysis dataset. |
| `hv005`, `hv022`, `hv001` | PR | sample weight (÷ 1,000,000), stratum, cluster (= PSU) | survey design |
| `hv008`, `hv024`, `hv025` | PR | interview month (CMC), region, place of residence | as described under Structure and linkage; in the analysis dataset `hv025` is 1 urban or 2 rural only, since the refugee children were dropped |

`hv253` records whether the dwelling was sprayed in the 12 months before the interview, not when relative to the malaria test.

Not selected, and not described further: the other malaria-module variables (test status `hml33`, species `hml32a`–`d`, other net variables), who sprayed and when (`hv253a`–`z`, `sh117a`), the wealth factor score `hv271`, water, toilet and electricity (`hv201`, `hv205`, `hv206`), haemoglobin and anaemia (`hc56`, `hc57`), age in years `hv105`, and district `shdistrict`. All remain in the source files; `Code/outputs/01_describe/PR_variables.csv` and `HR_variables.csv` list every variable.

### Geography

GE coordinates are decimal degrees, WGS84 (EPSG:4326). They span latitude −1.364 to 3.569 and longitude 29.623 to 34.922, excluding the zero points below. Coordinates are deliberately displaced by DHS (`GPS_Displacement_README.txt`): urban clusters by up to 2 km, rural by up to 5 km, and 1% of rural clusters by up to 10 km. Displacement keeps each point inside its true admin-2 area. 84 clusters are urban and 256 rural; all 22 refugee clusters are coded rural.

24 clusters have coordinates (0, 0), meaning no location:

| Clusters | `SOURCE` | Why |
| --- | --- | --- |
| 321–342 (22 refugee clusters) | WTH | Withheld for confidentiality (`DATA_NOTE.txt`). DHS points to `shdistrict` as the finest location available for them. |
| 172 (Lango), 208 (Acholi) | MIS | Location could not be verified |

Altitude is in metres. `ALT_GPS` (from the GPS receiver) is coded 9999 (missing) for 49 clusters and otherwise ranges 591–2,290 m. `ALT_DEM` (SRTM elevation model, about 1 km grid, so a model-derived value) is 9999 for 4 clusters and otherwise ranges 619–2,282 m. Twenty of the withheld refugee clusters still carry altitudes. Clusters 172, 208, 324 and 329 have none.

The region shapefile has 16 polygons in EPSG:4326, all geometrically valid, covering 15 named regions. Bukedi appears twice with identical geometry. Two names differ from the DHS names: the shapefile's "South Central" and "North Central" are DHS "South Buganda" and "North Buganda". The attribute columns other than `Name` (`Dname2016`, `Dc2017`, `Male`, `Female`, `Totalpopn`, `Popn`) each hold the values of a single district, not of the region, and are not region attributes. All 316 located clusters fall inside a polygon. In all but one the polygon is the cluster's DHS region; cluster 46 (DHS South Buganda) falls in the North Central polygon. No district boundary file is in `Attachments/`, although the brief mentions district boundaries and `shdistrict` has 123 districts.

**Decision (spatial unit): region, not district.** Taken by the user. Mapping and spatial summaries are by region, using `UDHS_Regions_2019.shp`, so no district boundary file is needed. Cost: no map below region level, though `shdistrict` remains in the data. The user downloaded the region shapefile about five months before 2026-11-12, consistent with the folder date of 6 June 2026; the files inside are dated 26 August 2019. **Accepted as-is: publisher unknown.** The user does not know where it was published. The only trace is the source path in its attribute table (Ministry of Health GML files prepared for DHIS2). It cannot be cited as a versioned source, and its region boundaries are used without a check against an official boundary file.

### Derived CSVs

`malaria_points_for_gee.csv` has 7,780 rows and 8 columns: `hv001`, `hv002`, `hvidx`, `LATNUM`, `LONGNUM`, `hv008`, `year`, `month`. Every row matches a PR child, with no duplicates. The rows are exactly the children whose microscopy result `hml32` is negative or positive. The 7 children with an RDT result but a microscopy code of "undetermined" (5) or "not found" (2) are left out. `year` and `month` are the interview month decoded from `hv008`. The coordinates are copied from GE, including the (0, 0) of the 24 unlocated clusters. The file holds no test result or covariate.

**Not used: the old two-column export.** `Uganda_Malaria_Env_Full.csv` (and a full-precision copy of it, once attached as `…-new.csv` and since overwritten) held two columns, made by the commented-out code in `Earth_Engine_Script_code.txt`. `precip_lag2` was mean daily CHIRPS rainfall (mm/day) over the two calendar months before the interview month. `temp_lag2` was mean daytime MODIS land surface temperature (°C) over the same two months. Both were read at the cluster point with no buffer. The user's earlier work used these two columns. **Decision: replaced by the nine-column export below, and the file moved to trash** (taken by the user). Cost: none for the data, since the new file's two monthly rainfall totals reproduce the old two-month figure (construction check below), and it carries day temperature for each month separately. Results from the user's earlier work that used the old columns do not carry over by name. How the file was identified is in the `Analysis Log` (rows 3, 5, 7).

### The nine-column environmental export

At 14:48 on 2026-11-12 the user attached the output of the active script, under the same name `Uganda_Malaria_Env_Full-new.csv` (SHA-256 `1e9900d8…`), replacing the two-column file. It is described by `Code/01b_describe_env_new.py` (output in `Code/outputs/01_describe/describe_env_new.txt`). The user's earlier work read only `hv001`, `hv002`, `hvidx`, `precip_lag2` and `temp_lag2` from the old `Uganda_Malaria_Env_Full.csv`.

Structure. 7,780 rows × 19 columns, the same children as `malaria_points_for_gee.csv` (all keys match, none duplicated). Besides the 9 environmental columns it carries the uploaded identifiers and dates (`hv001`, `hv002`, `hvidx`, `hv008`, `year`, `month`, all identical to the upload) and coordinates. `LATNUM` is identical. `LONGNUM` differs in 206 rows (10 clusters) by at most 1.9 × 10⁻⁶ degrees, about 0.2 m, a difference in stored decimal places. `system:index` and `.geo` are export columns that hold no data.

What the active script does, read from the code. It applies to every column:

- **Windows.** `lag1` is the calendar month before the interview month and `lag2` the calendar month before that. December 2018 interviews get lag1 = November 2018 and lag2 = October 2018; January 2019 interviews get lag1 = December 2018 and lag2 = November 2018. NDVI, EVI and soil moisture are for the lag1 month only.
- **Location.** The mean over a 2 km buffer around the cluster's displaced GPS point, reduced at 1 km scale (`bestEffort`). The script's comment notes a 5 km buffer as a possible sensitivity check for rural clusters, which DHS displaces by up to 5 km (10 km for 1%). This export uses 2 km for all clusters.

| Column | Present | Min – median – max | Unit | Product; measurement or model |
| --- | --- | --- | --- | --- |
| `precip_lag1`, `precip_lag2` | 7,053 | 7.4 – 89.7 – 205.2; 7.2 – 102.7 – 215.4 | mm, total over the month | CHIRPS daily (`UCSB-CHG/CHIRPS/DAILY`), summed. A gridded estimate blending satellite data and stations; a model output, not a gauge reading. |
| `temp_day_lag1`, `temp_day_lag2` | 7,053 | 18.5 – 30.4 – 41.0; 18.3 – 30.5 – 42.5 | °C, monthly mean | MODIS Terra `MOD11A1` v6.1 `LST_Day_1km`, raw × 0.02 − 273.15. Satellite retrieval of land surface temperature, not air temperature; cloudy days drop out. |
| `temp_night_lag1`, `temp_night_lag2` | 7,053 | 9.6 – 18.7 – 22.2; 9.3 – 18.5 – 21.9 | °C, monthly mean | As above, `LST_Night_1km`. |
| `ndvi_lag1` | 7,053 | 0.290 – 0.640 – 0.861 | index, unitless (−1 to 1) | MODIS `MOD13Q1` v6.1 16-day composites (250 m) dated in the lag1 month, mean, × 0.0001. Satellite retrieval. |
| `evi_lag1` | 7,053 | 0.152 – 0.388 – 0.615 | index, unitless | As above, `EVI`. |
| `soil_moisture` | 7,053 | 0.075 – 0.220 – 0.382 | m³/m³, surface layer, monthly mean | NASA SMAP Level-4 (`NASA/SMAP/SPL4SMGP/007`), `sm_surface`. A model output: a land-surface model that assimilates SMAP satellite observations. |

The product details (resolution, overpass, how each product is built) are from general knowledge of these datasets. They have not yet been checked against their documentation pages, and none is in `References` yet.

**Name clash with the old file.** `precip_lag2` means different things in the two files. In the old two-column file it is a daily mean (mm/day) over the two months before the interview month, read at a point. In the nine-column file it is a monthly total (mm) for the single month two months before, over a 2 km buffer. `temp_lag2` (old, two-month mean of daytime LST) has no column of the same name here. The closest are `temp_day_lag1` and `temp_day_lag2`.

**Construction check.** The two files' rainfall should agree once units are matched: old `precip_lag2` × 61 days (the window is 61 days for both interview months) against new `precip_lag1` + `precip_lag2`. Over the 318 cluster-months with values, the ratio new/old has median 1.000, with 90% of cluster-months between 0.949 and 1.081. The spread is what averaging over a 2 km buffer rather than reading one point would produce. This confirms that both files are what their code says.

**Missing values.** All 9 columns are missing for the same 727 rows, exactly the 24 clusters at (0, 0) (674 refugee, 53 in clusters 172/208). None is missing anywhere else. Every value is constant within cluster and interview month (342 cluster-month cells).

### Building the analysis dataset

The user's direction is one combined dataset, built from the original DHS files in this workspace rather than supplied pre-merged. It is built one merge at a time.

**Decision (outcome): `hml32`, the microscopy result.** Taken by the user. The user's working notes had the labels of `hml32` and `hml35` the wrong way round. The file labels them: `hml32` "final result of malaria from blood smear test", `hml35` "result of malaria rapid test". This was raised and the user confirmed `hml32`. Rows kept: `hml32` = 0 (negative) or 1 (positive). Cost: 7 tested children are dropped, those with `hml32` = 6 "test undetermined" (5) or 7 "sample not found in lab database" (2). All 7 have an RDT result. `hml35` (RDT) is kept as a column but is not the outcome.

**Decision (net use): `hml19` only.** Taken by the user. `hml19` is "person slept under an ever-treated net" and `hml20` is "person slept under an LLIN net". The user's notes had these labels swapped as well. In this survey the two are identical for every one of the 45,767 persons (26,239 yes, 19,528 no), so dropping `hml20` loses nothing. Neither measures sleeping under *any* net; that would be `hml12` ≠ 0, which also counts 687 persons under untreated nets only. `hml12` is not selected.

**Merge 1: tested children (PR) + household (HR)** — `Code/02_merge_pr_hr.py`.

| Stage | Rows |
| --- | --- |
| PR, all household members | 45,767 |
| dropped: `hml32` missing (not a tested child) | 37,980 |
| dropped: `hml32` = 6 or 7 | 7 |
| tested children kept | 7,780 |
| after left join to HR on `hv001`, `hv002` | 7,780 (all matched; HR keys unique) |

Result: 7,780 children in 4,991 households and 340 clusters, with 18 columns. From PR: `hv001`, `hv002`, `hvidx`, `hv005`, `hv008`, `hv022`, `hv104`, `hv024`, `hv025`, `hml32`, `hml35`, `hml16a`, `hml19`. From HR: `hv270`, `hv213`, `hv214`, `hv215`, `hv253`. Values are DHS numeric codes, with labels as in the tables above, except for the one cleaning step below. `hv005` is still the stored integer (divide by 1,000,000 for the weight). Outcome among the 7,780: negative 6,897, positive 883.

- **Decision (age): `hv105` dropped; `hml16a` is the age variable.** Taken by the user. `hv105` (age in completed years, household schedule) runs 0–5 among the tested children. 155 of them have `hv105` = 5 although all are 0–59 months by `hml16a` (age in months, corrected from the individual file). For some the two disagree by more than the rounding of years: 4 children under 12 months by `hml16a` have `hv105` = 5. `hml16a` is the age measure for the tested children. Supersedes the first build of merge 1, which kept `hv105` (18 columns).
- **Decision (survey design variables): `hv022` added.** Taken by the user. The weight `hv005` and the stratum `hv022` (16 strata: the 15 regions and refugee settlements) are carried. The primary sampling unit `hv021` is identical to `hv001` for every person in PR, so `hv001` serves as the PSU and `hv021` is not duplicated. Reason: regional prevalence needs the weight, and its confidence intervals need PSU and stratum. Children in one cluster share their environmental values and are not independent, which also matters for how a model's train/test split is drawn. The weight is not uniform: across clusters, `hv005` ÷ 1,000,000 runs from 0.08 to 15.50. Before → after: 17 → 18 columns in merge 1.
- **Cleaning (IRS "don't know").** Taken by the user. `hv253` = 8 ("don't know") set to missing for 41 children (74 households in all of HR), leaving 6,721 no and 1,018 yes. Reason: "don't know" is not an answer about spraying, and coding it as "no" would assert one. It is now the only column with missing values in merge 1. Supersedes the first build, which left it coded 8.

**Merge 2: + cluster GPS (GE)** — `Code/03_merge_gps.py`. Left join on `hv001` = `DHSCLUST`; GPS cluster ids are unique, every child's cluster matched, and the row count is unchanged at 7,780. Columns added: `LATNUM`, `LONGNUM` (decimal degrees, WGS84, displaced by DHS), `ALT_GPS`, `ALT_DEM` (metres), `SOURCE`. Result: 7,780 rows × 23 columns (22 before `hv022` was added).

Cleaning in merge 2, agreed with the user. Both are DHS placeholder codes, not wrong values, and setting them to missing stops them being read as data:

| Change | Clusters | Children |
| --- | --- | --- |
| `LATNUM`, `LONGNUM` at (0, 0) set to missing (`SOURCE` = WTH, withheld: 22 refugee clusters; MIS, unverified: clusters 172, 208) | 24 | 727 (674 refugee, 53 in 172/208) |
| `ALT_GPS` = 9999 set to missing | 49 | 1,088 |
| `ALT_DEM` = 9999 set to missing | 4 | 120 |

After cleaning, located clusters span latitude −1.364 to 3.569 and longitude 29.623 to 34.922. `ALT_GPS` runs 591–2,290 m and `ALT_DEM` 619–2,282 m. `ALT_DEM` is far more complete than `ALT_GPS` (120 children missing against 1,088).

**Decision (altitude): `ALT_DEM` only.** Taken by the user. `ALT_GPS` is not carried into the analysis dataset. Reason: `ALT_DEM` is missing for 120 children (4 clusters, all without coordinates), against 1,088 for `ALT_GPS`. Both are in metres, and `ALT_DEM` is the SRTM elevation-model value at the displaced point, so it is a model-derived value.

**Merge 3: + environmental columns** — `Code/04_merge_env.py`. All nine columns of `Uganda_Malaria_Env_Full-new.csv` (decision taken by the user), left-joined on `hv001`, `hv002`, `hvidx`; one-to-one, every child matched.

**Decision (scope, current): children without a location are dropped from the whole analysis.** Taken by the user on 2026-12-07, "for clean work". This is the third version of this decision; the history is below. The 727 children without coordinates are exactly the 727 without environmental values. They are:
- 674 in 22 refugee-settlement clusters, whose locations DHS withheld;
- 53 in clusters 172 (Lango) and 208 (Acholi), whose locations DHS could not verify.

All 727 are dropped, so every analysis uses the same children.

| | Children | Households | Clusters |
| --- | --- | --- | --- |
| Before | 7,780 | 4,991 | 340 |
| Dropped: `SOURCE` WTH (refugee settlements, withheld) | 674 | | 22 |
| Dropped: `SOURCE` MIS (clusters 172 Lango, 208 Acholi, location unverified) | 53 | | 2 |
| Dropped, total | 727 | 417 | 24 |
| **Analysis dataset** | **7,053** | **4,574** | **316** |

What this costs:
- The analysis dataset contains no refugee-settlement children. `hv025` is now urban 1,482 and rural 5,571; the "refugee" category and stratum 16 of `hv022` are empty, leaving 15 strata. Inferences cannot extend to the refugee population, which DHS sampled as its own stratum.
- The dropped children are not spread evenly across regions (`hv024`): West Nile 435, Tooro 104, Ankole 79, Acholi 48, Lango 35, Bunyoro 26, and none elsewhere. West Nile loses 435 children, all from refugee-settlement clusters, so its regional prevalence describes host communities only. The two unverified clusters are in Lango and Acholi.
- The DHS weights were designed for the full sample. Any weighted figure from this dataset describes the non-refugee population of the 316 located clusters. Whether regional prevalence is computed on the subset directly, or as a subpopulation within the full design, is a step 4 method choice.

**Decision (housing): each material grouped to finished vs not finished; "other" set to missing.** Taken by the user on 2026-12-07, from three options Claude set out:
- A: per material, finished vs not finished (chosen);
- B: one "modern house" variable (finished floor, wall and roof together), as in Tusting et al. (2017);
- C: keep all DHS categories.

Reason: the original codes have 12 (floor), 18 (wall) and 14 (roof) categories, several nearly empty. In the household file, wood-plank floors have 3 households and a cardboard roof 1. Grouping by the DHS's own classes avoids unstable estimates and keeps the three materials separate. DHS classes each code by its first digit: 1x natural, 2x rudimentary, 3x finished. Natural and rudimentary are combined because rudimentary floors (4 children) and natural walls (133 children) are too few to stand alone. "Other" (96) is set to missing rather than assigned a class. Among the 7,053 children:

| Variable | From | Natural | Rudimentary | Finished | Other → missing | Coded 0 / 1 |
| --- | --- | --- | --- | --- | --- | --- |
| `floor_finished` | `hv213` | 5,169 | 4 | 1,880 | 0 | 5,173 / 1,880 |
| `wall_finished` | `hv214` | 133 | 4,743 | 2,173 | 4 | 4,876 / 2,173 |
| `roof_finished` | `hv215` | 2,625 | 7 | 4,421 | 0 | 2,632 / 4,421 |

What it costs:
- The distinction between natural and rudimentary is lost, e.g. mud walls vs unburnt brick walls. Roof "not finished" is almost all thatch.
- 4 children lose their wall value.
- The DHS wealth index `hv270` is built partly from these same housing materials, so wealth and housing overlap in any model that includes both. How that is handled is a step 4 decision.

Analysis dataset (`Code/outputs/data/analysis.parquet`): 7,053 children, 4,574 households, 316 clusters, 34 columns (31 before the housing variables were added). `has_location` is no longer needed and is not carried. Outcome `hml32`: negative 6,269, positive 784. Missing values: `hv253` 41 (IRS "don't know") and `wall_finished` 4 (wall "other"). `ALT_DEM`, the coordinates and all nine environmental columns are complete.

**Missing data: left missing, nothing imputed.** Taken by the user. The 41 missing `hv253` values are the children whose household did not know whether it was sprayed. The 4 missing `wall_finished` values are walls of an unclassified material. How the model handles them is a modelling choice, left to step 4: drop the 41, keep a separate "don't know" category, or use an estimator that accepts missing values.

**Scan for missing-value codes (2026-12-07).** Run under the contract rule added on `main` (commit `f014007`), retrospectively, on all 34 columns of the analysis dataset (`Code/01c_scan_missing_codes.py`; output in `Code/outputs/01_describe/missing_code_scan.txt`). It checked three things:
- sentinel values (−9, −99, −999, −9999, 9999, 99999);
- codes in the DHS-labelled variables whose label reads as a non-answer ("don't know", "missing", "other", "not applicable", "inconsistent"), and codes with no label at all;
- values outside the documented or physical range of the unlabelled variables: age 0–59 months, coordinates inside Uganda's bounding box, altitude 0–5,200 m, vegetation indices −1 to 1, soil moisture 0–0.9 m³/m³, non-negative rainfall, and plausible land surface temperatures.

Result: one finding, already handled. `hv214` holds code 96 ("other") for 4 children; these are the 4 already set to missing in `wall_finished`, and the raw `hv214` is kept only as its source. Nothing else was found. The sentinels handled earlier are confirmed absent from the dataset: `hv253` = 8, altitude 9999, and the (0, 0) coordinates. The data cover one survey, so the count "by year" in the rule does not apply. No value was changed by the scan.

Scope history, all decided by the user. Versions 1 and 2 are superseded.

1. *Superseded (2026-11-12):* children without a location dropped, giving 7,053 children × 31 columns (with `ALT_GPS`, without `hv022`).
2. *Superseded (2026-11-12, reversing 1):* all 7,780 kept with a `has_location` flag. Refugee children were to enter regional prevalence but not the factor analysis. Reason given then: regional prevalence and its weights cover them, and dropping them leaves West Nile describing only its host communities. Dataset: 7,780 × 32.
3. *Current (2026-12-07, reversing 2):* dropped from the whole analysis, so that every result uses one sample. Before → after: 7,780 × 32 → 7,053 × 31; outcome positives 883 → 784.

### Decisions

Taken: survey round (2018–19 only); spatial unit (region; no district file); outcome (`hml32`); net variable (`hml19`); age variable (`hml16a`; `hv105` dropped); survey design variables (`hv005`, `hv022`; `hv001` as PSU); IRS "don't know" set to missing; GPS placeholders set to missing; altitude (`ALT_DEM` only); environmental data (all nine columns of the nine-column export); children without a location dropped from the whole analysis (727); housing grouped to finished vs not finished per material, "other" set to missing; missing values left missing; old two-column export to trash; region shapefile publisher accepted as unknown; stray `UGGE7IFL.shp` copy kept. Superseded: "the environmental export of record is the two-column `Uganda_Malaria_Env_Full-new.csv`" (that file was overwritten); "all 7,780 children kept with `has_location`" (reversed on 2026-12-07).

Outstanding housekeeping (no bearing on the data used): the old two-column export is still to be moved to trash. The Obsidian CLI is not enabled in this vault, so the file was not moved by script, and no script reads it.

## Research Question

*Written in step 2, on 2026-11-12, before anything was tested. No statistic, plot or relationship between variables was computed in arriving at it.*

### Discussion

**Where it came from.** The project brief set three objectives: build a machine learning model to identify malaria risk factors, forecast malaria outbreaks across Uganda, and analyse spatio-temporal transmission patterns. Asked for a research question, the user described the plan in their own words:

> I have a dataset (Malaria dataset) that has variables that were collected that some how are associated with malaria. So i want to use ML techniques (I want to compare like 3 ML models: Logistic Regression as a baseline, Random forest, and XGBoost) identify which on is the best performing model, then identify what features are most influenctial, then select like the top 4 features from the best performing model, and use them as a basis to do the malaria disease modeling models and compute compartmental models, then visualize what regions in Uganda had a high prevalence or risk.

Three simpler candidate questions were proposed first: factors linked to malaria, regional prevalence, and "what if" transmission scenarios. The user's plan covers all three, and the framing below followed the plan's order. The plan was later narrowed to two sub-questions, the factors and regional prevalence, as recorded below.

**What was considered and ruled out, or narrowed:**

- **Disease modelling reinstated as sub-question 3, with two levers (2026-12-10, after steps 3 and 4 were complete).** Decision by the user. It reverses the drop recorded in the next bullet, and it was taken after the results of sub-questions 1 and 2 were known, which a reader should weigh.
  - *What the user asked for first, and why.* The user asked to use the four factors most strongly associated with infection in sub-question 1 (by joint Wald χ²: age, household wealth, indoor residual spraying, roof material). The reason given was to base the model on the factors the data pointed to most strongly.
  - *Why the model uses two of them.* Indoor residual spraying (IRS) and roof material are the two of the four that a malaria programme or housing policy can change, so only they can serve as "what if" levers.
    - IRS: WHO makes a strong recommendation, on very low certainty evidence, that "IRS should be deployed for the prevention and control of malaria in children and adults living in areas with ongoing malaria transmission". It is one of the two vector-control interventions WHO recommends "for large-scale deployment", the other being treated nets (World Health Organization, 2026, pp. 7, 36, 63). Uganda's national plan lists IRS among its vector-control interventions (Ministry of Health Uganda, 2023, p. 45). In Uganda, stopping IRS was followed by a five-fold rise in malaria incidence within 10 months, and restarting it by a five-fold fall within 8 months (Namuganga et al., 2021).
    - Housing: WHO's policy brief on housing and vector control states that "poor quality housing and neglected peri-domestic environments are risk factors for the transmission of malaria". It names screening windows, doors and eaves and fitting ceilings among housing interventions it calls "essential for reducing morbidity" (World Health Organization, 2017). Uganda's plan states that "improved housing characteristics, such as finished roofs and walls, reduces the risk of malaria transmission" (Ministry of Health Uganda, 2023, p. 14) and commits to "explore… housing modification" (p. 45). Modern housing was associated with lower odds of infection in DHS/MIS surveys from 21 African countries (Tusting et al., 2017).
  - *Why age and wealth are held fixed, not used as levers.* Age cannot be changed by any intervention, so it cannot carry a scenario. Wealth is not something a malaria programme changes in the short term. Tusting et al. (2013) found higher odds of malaria in the poorest children and present socioeconomic development as a long-term complement to existing malaria control, not a replacement. Both are held at each region's observed distribution.
  - *Clinical relevance (added at the user's request, 2026-12-10).* Of the roughly 610,000 malaria deaths in 2024, WHO estimates that "95%… were in the WHO African Region, with most occurring among children under 5" (World Health Organization, 2025). The outcome here is infection in exactly that age group. Both levers are interventions a programme can deliver to households with young children: spraying through Uganda's IRS programme, housing through the housing modification the national plan commits to exploring.
  - *What this changes from step 2.* The step 2 rule (superseded below) took the top 4 and kept only those with a modelling route in the literature. The user's rule keeps the top 4 that are modifiable. This is a different rule, chosen after the ranking was known. Under either rule, treated-net use (ranked 5th) does not enter, although it has the most established route into transmission models (Le Menach et al., 2007).
  - *The model at framing level.* A Ross–Macdonald human–mosquito model (Smith et al., 2012), one per region, with children split into groups by IRS and roof material, each group's exposure scaled from its adjusted association in sub-question 1, and calibrated to the region's observed prevalence (sub-question 2). Transmission models of this family have been used to evaluate IRS (Griffin et al., 2010). Parameter values, their sources and ranges, and how the odds ratios become exposure differences are step 4 decisions. The four safeguards recommended on 2026-12-07 carry over.
  - *How this enters the report.* At the user's request, the report will say why two of the four factors were used. It does this as the reason for a method choice in `Methods`, consistent with the contract, while the full account above stays here. The user agreed this on 2026-12-10.
- **Compartmental model (former sub-question 3): dropped, then reinstated (above).** Decision by the user, 2026-12-07. Claude had recommended accepting the model's reliance on published mosquito and transmission parameters, with four safeguards; the user found the recommendations good but dropped the sub-question. The safeguards were: a small Ross–Macdonald model; parameter ranges, not single values; one parameter per region fitted to observed prevalence; results described as scenarios. The project now has no transmission model and no "what if" scenarios. The bullets below on the human–mosquito model, odds ratios feeding it, and the rule for entering it are superseded with it and kept as the record. The top-4 selection existed to feed that model, so sub-question 1 now reports every factor's ranking and odds ratio, with no cut-off.
- **Forecasting outbreaks: ruled out.** The data is one survey, with fieldwork in December 2018 and January 2019, so it holds no change over time to forecast from. The compartmental model was first adopted for "what if" scenarios in its place, and has since been dropped (above).
- **"Influential" means most strongly associated, not causal.** A factor ranks highly when its adjusted association with infection is strong, not when it causes infection. For example, net use may rank highly partly because nets are distributed where malaria is already common. The questions use "associated with".
- **Logistic regression only.** Decision by the user. It supersedes the plan, recorded first, to compare logistic regression, random forest and XGBoost and rank factors with the best of them; that plan is kept below, marked superseded. One model now both ranks the factors and gives their odds ratios, so the ranking and the effect sizes cannot disagree.
  - Cost: logistic regression finds a non-linear pattern only if it is written into the model by hand. An example would be malaria peaking at moderate rainfall. There is no comparison with tree-based methods.
  - The measure used to rank factors is a step 4 decision, fixed before fitting. Candidates include the size of the odds ratio on a common scale, and how much the model's fit worsens when a factor is removed.
- **Features excluded from the logistic regression:** `hml35` (the RDT result, a second test of the same infection, which would leak the answer); identifiers and survey design (`hv001`, `hv002`, `hvidx`, `hv005`, `hv008`, `hv022`); region `hv024`; and coordinates `LATNUM`, `LONGNUM`. Region and coordinates are excluded so that the later regional comparison does not rest on a model that has learnt "which region" directly. Urban/rural `hv025` is kept, as an established risk factor whose inclusion is not circular in the same way.
- *Superseded with the compartmental model:* **A people-only SEIR model: ruled out in favour of a human–mosquito model.** A people-only model treats malaria as passing directly between people, so nets, housing and climate could only act through one transmission rate. The chosen model has human compartments (susceptible, exposed, infectious, recovered) and mosquito compartments (susceptible, exposed, infectious). Each factor then has a natural place: nets and housing change biting, rainfall changes mosquito numbers, and temperature changes mosquito survival and parasite development. This is the Ross–Macdonald family of models; Olasupo et al. (2026, preprint) is a recent example calibrated to DHS/MIS prevalence.
- *Superseded with the compartmental model:* **Odds ratios, not importance scores, feed the compartmental model.** A feature importance score is not an effect size. The size of each selected factor's association is its adjusted odds ratio from the logistic regression; adjusted means estimated with the other features in the model. How odds ratios become compartmental-model parameters is a step 4 method decision. The working plan is to adjust the relevant rate (biting, mosquito density) in each region until the model reproduces the observed odds ratio, with base parameters taken from the literature.
- *Superseded with the compartmental model:* **Rule for which factors enter the compartmental model (agreed before any result).** Of the top 4 features in the logistic regression's ranking, a feature enters only if:
  1. the literature gives it a route into a transmission parameter; and
  2. its adjusted odds ratio is statistically significant, with a 95% confidence interval excluding 1 and standard errors that allow for clustering by survey cluster.

  Features failing either test are dropped, not replaced by lower-ranked ones, so fewer than 4 may enter.
  - Established routes: net use (Le Menach et al., 2007), rainfall and temperature (Parham & Michael, 2010), and housing through mosquito house entry. Tusting et al. (2015, 2017) state the house-entry mechanism and give survey-based effect sizes. No checked source was found for a transmission model with a house-entry parameter.
  - No route found in the sources read: age (acts through immunity, needs an age-structured model), sex, wealth index (acts through housing, nets and treatment), altitude (acts through temperature), NDVI, EVI and soil moisture. Indoor residual spraying plausibly acts on indoor mosquito survival, but no modelling source has yet been opened for it.
- **The map:** the observed weighted prevalence by region (sub-question 2). Superseded: prevalence shown beside the compartmental model's regional result as "risk". With the model dropped, the main question now asks about prevalence only, not "prevalence and risk".

**Prior work found.** The searches found no study that ranks risk factors with machine learning and then carries them into a compartmental model. Ashaolu et al. (2025) compared logistic regression (as baseline), decision tree, random forest and gradient boosting for malaria in 693 children under five in Nigerian displacement camps. They ranked predictors by importance, with no transmission model. Onimisi (2025, preprint) combined DHS/MIS data with rainfall and vegetation indices for machine learning in Nigeria, also with no transmission model. Olasupo et al. (2026, preprint) calibrated a human–mosquito compartmental model to DHS/MIS prevalence, entering bed-net use as a reduction in biting and mosquito survival, with no machine learning. A limited search cannot show that the combination has never been done.

**What the data can support:**

- **Both sub-questions** use the same 7,053 children: those in the 316 clusters with a location. The 727 without one were dropped from the whole analysis ("for clean work", user, 2026-12-07); 674 of them are in refugee settlements. The results therefore describe the non-refugee population of Uganda.
- **Sub-question 1.** Every feature is complete except `hv253` (41 missing). The outcome `hml32` is a microscopy measurement. Children in one cluster share their environmental values and are not independent. The confidence intervals therefore have to allow for clustering, or they will be too narrow.
- **Sub-question 2** uses the weight `hv005`, strata `hv022` and clusters `hv001`. The survey was designed to give regional estimates; about 20 clusters per region limits how precisely each region is estimated. West Nile lost 435 children from refugee-settlement clusters, so its figure describes host communities only.
- **Sub-question 3** draws its transmission parameters from the literature, not from this data. The data supplies each region's prevalence, its share of children in sprayed homes and under finished roofs (weighted), and the adjusted odds ratios for IRS and roof. The odds ratios are associations; treating them as differences in exposure assumes they reflect a causal effect, which the methods will state. The children are under five, while transmission involves the whole population, so the model's adults rest on assumptions, not on this survey.
- *Superseded:* before the scope change, sub-question 2 would have used all 7,780 children, and the factors in sub-question 1 only the 7,053.

### Question

Which factors are most strongly associated with malaria infection in children under five in Uganda, which regions have the highest malaria prevalence, and how might prevalence change if more homes were sprayed or had finished roofs?

*Superseded wordings, in order:*
- *"Which factors are most strongly associated… and which regions have the highest malaria prevalence?" (2026-12-07 to 2026-12-10, while there was no transmission model);*
- *"Which child, household and environmental factors best predict malaria infection…" (before the switch to logistic regression only);*
- *"Which child, household and environmental factors are most strongly associated…" (shortened to "factors" at the user's request);*
- *"…which regions carry the highest prevalence and risk, and how might that risk change if those factors changed?" (before the compartmental model was dropped).*

*The factors considered are unchanged and listed under sub-question 1.*

### Sub-questions

1. **Which factors are most strongly associated with malaria infection, and how large is each association?**
   - Model: logistic regression.
   - Outcome: `hml32` (microscopy, 0/1).
   - Features: `hml16a` (age), `hv104` (sex), `hml19` (slept under a treated net), `hv253` (IRS), `hv270` (wealth quintile), `floor_finished`, `wall_finished`, `roof_finished` (finished vs not, grouped from `hv213`, `hv214`, `hv215`), `hv025` (urban/rural), `ALT_DEM` (altitude), `precip_lag1`, `precip_lag2`, `temp_day_lag1`, `temp_day_lag2`, `temp_night_lag1`, `temp_night_lag2`, `ndvi_lag1`, `evi_lag1`, `soil_moisture`.
   - Sample: the 7,053 children in the analysis dataset.
   - Answer: each feature's adjusted odds ratio with a 95% confidence interval allowing for clustering, and the features ranked by a measure fixed in step 4 before fitting. Either some factors have intervals excluding 1, or none do.
2. **How does malaria prevalence among children under five differ across Uganda's regions?**
   - Variables: `hml32`, `hv024`, with `hv005`, `hv022`, `hv001` for the survey design.
   - Sample: the same 7,053 children.
   - Answer: the weighted prevalence of each of the 15 regions, with a 95% confidence interval, mapped. Either some regions differ beyond their intervals, or none do.
3. **In a model of transmission between people and mosquitoes, calibrated to each region's prevalence, how would malaria prevalence among children under five change if more homes were sprayed with insecticide (IRS) or had finished roofs?**
   - Model: Ross–Macdonald human–mosquito model per region, with children in groups by IRS and roof material.
   - Inputs:
     - from this data: regional prevalence (sub-question 2); each region's weighted share of children in sprayed homes (`hv253`) and under finished roofs (`roof_finished`); the adjusted odds ratios for IRS and roof (sub-question 1);
     - from the literature: transmission parameters with ranges.
   - Levers: IRS coverage and the share of finished roofs. Age and wealth are held at each region's observed distribution.
   - Sample: the same 7,053 children, by region.
   - Answer: modelled prevalence by region under each scenario, with a range across the parameter values. Either the change differs between regions by more than that range, or it does not. If the levers cannot be linked to the model in a defensible way, that is the answer and is reported as such.
   - *Revised 2026-12-13, decision by the user on Claude's recommendation.* The transmission model was built and run (two versions, under `Analysis`). Calibrated to prevalence alone, it put R just above 1 (even biting), or well below published entomological estimates (uneven biting), and sent prevalence to zero under most spraying scenarios. These are consequences of an assumption the data cannot check. The report therefore answers sub-question 3 without mosquito feedback: the adjusted odds ratios applied to each region's new mix of children (part B). The report's wording is now "How would malaria prevalence among children under five in each region change if more homes were sprayed with insecticide or had finished roofs?", and its `Introduction` no longer describes a transmission model. Hypothesis 3 still reads "modelled prevalence"; the model is now part B. The transmission model, its R₀ and its curves stay here as the record.
   - *Revised again 2026-12-13, at the user's request: the transmission model is back in the report beside part B (decision and reasons under `Analysis`).* The report's wording is now "If more homes were sprayed with insecticide or had finished roofs, how would malaria prevalence among children under five change in each region, how quickly, and would transmission fall below the level at which it sustains itself?" The two added clauses carry the user's questions about time to curb and R above or below 1. The `Introduction` again describes the transmission model.

*Superseded (2026-12-07), reversed 2026-12-10: a third sub-question, "In a human–mosquito compartmental model calibrated to each region's prevalence, how would malaria change under 'what if' changes to the selected factors?", dropped by the user. Sub-question 1 then also took the top 4 factors to feed that model.*

*Superseded: the first framing had four sub-questions. Sub-question 1 asked which of logistic regression (baseline), random forest and XGBoost best predicts infection on children from clusters not used in training, with logistic regression taken as best if the three could not be told apart. Sub-question 2 asked which features are most influential in the best model, with odds ratios from logistic regression. The user replaced both with the single logistic regression sub-question above.*

### Hypotheses

One null/alternative pair per sub-question, adopted by the user on 2026-12-07 before anything was tested. They were drafted by Claude for the summary PDF.

1. H<sub>0</sub>: None of the factors is associated with malaria infection in children under five (every adjusted odds ratio equals 1).
   H<sub>1</sub>: At least one factor is associated with malaria infection in children under five (at least one adjusted odds ratio differs from 1).
2. H<sub>0</sub>: Malaria prevalence among children under five is the same in every region of Uganda.
   H<sub>1</sub>: Malaria prevalence among children under five differs between at least two regions of Uganda.
3. H<sub>0</sub>: Raising IRS coverage or the share of finished roofs changes modelled prevalence by the same amount in every region.
   H<sub>1</sub>: It changes modelled prevalence by different amounts in different regions.

Hypotheses 1 and 2 are statistical and were tested on the survey data in step 4. Hypothesis 3 was added on 2026-12-10 with the reinstated sub-question, after the results of 1 and 2 were known. It is about a deterministic model, so it is not tested with a p-value; whether regional differences hold is judged across plausible parameter values (method in step 4).

*Superseded (2026-12-07), with sub-question 3: a third pair. H<sub>0</sub>: changing the selected factors in the transmission model changes modelled prevalence by the same amount in every region. H<sub>1</sub>: it changes it by different amounts in different regions.*

## Analysis

### Evidence behind each decision (audit under the contract rule of 2026-12-10)

The user added a contract rule (commit `6049efa`, promoted to `main` as `ff10ba8`): every decision comes with its "why", grounded in research, policy or guidelines, or clinical and public-health relevance. A reason resting only on data, statistical convention or convenience is labelled as such. The rule applies retrospectively, so each earlier decision is listed here with its basis. "Gap" marks a reason that should have a source but has none yet.

| Decision | Why | Basis | Source |
| --- | --- | --- | --- |
| Use the 2018–19 survey only | The data already obtained; every supplied file is from this round | Convenience | — |
| Outcome: microscopy (`hml32`), not RDT | HRP2-based rapid tests cannot tell new infections from recently and effectively treated ones, because the antigen persists in the blood for 1–5 weeks after treatment | Guideline, survey report | World Health Organization (2026), p. 168; the survey's RDT was HRP2-based (Uganda National Malaria Control Division et al., 2020, p. 29) |
| Region as the spatial unit | The survey's sampling strata are the regions (`hv022`), so the design supports regional estimates | Survey design | Uganda National Malaria Control Division et al. (2020), p. 23: "representative at the national and regional levels"; p. 109: estimates for "each of the 15 regions" |
| Drop the 727 children without a location | No coordinates, so no environmental values; one sample for every analysis | Data | — |
| Age in months (`hml16a`), in 12-month bands | `hv105` contradicts it for 155 children; bands avoid assuming a straight-line effect | Data, statistical convention | — |
| Wealth as quintiles | The survey's own grouping: household scores from principal component analysis of assets and housing characteristics, divided into five equal parts. This also shows the wealth index contains housing, the overlap noted in step 4. | Survey report | Uganda National Malaria Control Division et al. (2020), p. 35 |
| Housing as finished vs not finished | The survey's material classes, as used to define modern housing in survey analyses | Research | Tusting et al. (2017) |
| IRS "don't know" as its own category | It is not an answer about spraying | Statistical convention | — |
| RDT result excluded as a predictor | A second test of the same infection would leak the outcome | Statistical | — |
| EVI and the two-months-before temperatures dropped | Near-duplicates (ρ 0.91–0.96; VIF 9–14) | Statistical | — |
| Rainfall and temperature as candidate factors | They drive mosquito populations and parasite development | Research | Parham & Michael (2010) |
| NDVI, soil moisture and altitude as candidate factors | Not stated at the time | — | Gap |
| Logistic regression only | The user's choice: one model both ranks the factors and gives their odds ratios | User decision | Ashaolu et al. (2025) used it as the baseline in a comparable study |
| Cluster-robust standard errors | Children in one cluster share their surroundings, so they are not independent | Statistical convention | — |
| Unweighted main model, weighted check | The target is an association; the weights would widen every interval | Statistical | Gap: no source opened on weighting survey regressions |
| Linearity rule (spline p < 0.01 → quartiles) | Fixed before fitting so the shape could not be chosen after seeing it | Statistical convention | — |
| Domain estimation, logit-scale intervals | Standard survey practice for a subgroup; keeps low-prevalence intervals above zero | Statistical convention | Gap: no survey-statistics text opened |
| IRS and roof as the model's levers | Recommended or planned interventions that a programme can change; relevant to the age group carrying most malaria deaths | Guideline, policy, research, clinical relevance | World Health Organization (2017, 2025, 2026); Ministry of Health Uganda (2023); Namuganga et al. (2021); Tusting et al. (2017) |
| Ross–Macdonald human–mosquito model | The standard theory of mosquito-borne transmission, used to evaluate IRS | Research | Smith et al. (2012); Griffin et al. (2010) |

Gaps to close: a source for NDVI, soil moisture and altitude; one for weighting survey regressions; one for domain estimation. Closed on 2026-12-10 with the survey report: region design, wealth quintiles, and the RDT type behind the microscopy choice.

### Sub-question 1: factors associated with malaria infection

**Step 3, Figures 2 and 3 in the report (numbered 1 and 2 until the model diagram was inserted as Figure 1 on 2026-12-13).** Agreed with the user before they were drawn. Both are unweighted and use the 7,053 children of the analysis dataset; the numbers plotted are in `Code/outputs/tables/`.
- Figure 2 (`fig2_positivity_by_factor.csv`): share positive by category of each child and household factor. Overall 784 of 7,053 positive (11.1%).
- Figure 3 (`fig3_binned_positivity.csv`): share positive by cluster against each environmental factor, with the binned line.
  - The unit is the cluster-month: 318 cells from 316 clusters, since two clusters were interviewed in both December and January.
  - An assertion confirms that the environmental values do not vary within a cell.
  - Children per cell: 1–50, median 22. Cells with no positive child: 164. Highest cell positivity: 66.7%.
  - The binned line puts each tenth of the cells in order along the factor, then divides the tenth's positives by its children.

Colours are fixed by factor group in every figure: child factors take the first palette colour, household factors the second, environmental factors the third. A light and a dark version of each figure are in `Code/outputs/figures/` and `Code/outputs/figures/dark/`. The documents embed the light version.

**Full descriptive numbers behind Figures 2 and 3.** The report gives only the main patterns; every group and every binned value is kept here, from `fig2_positivity_by_factor.csv` and `fig3_binned_positivity.csv`. All values are unweighted % positive.

| Factor (Figure 2) | Groups: % positive (children) |
| --- | --- |
| Age, months | 0–11: 4.4 (1,408); 12–23: 8.1 (1,352); 24–35: 13.2 (1,396); 36–47: 13.9 (1,451); 48–59: 15.7 (1,446) |
| Sex | Male: 10.9 (3,603); Female: 11.4 (3,450) |
| Slept under a treated net | No: 14.9 (2,769); Yes: 8.7 (4,284) |
| Dwelling sprayed (IRS) | No: 12.3 (5,998); Yes: 4.4 (1,014); 41 "don't know" excluded |
| Wealth quintile | Poorest: 20.1 (2,213); Poorer: 10.6 (1,575); Middle: 9.0 (1,219); Richer: 5.0 (1,063); Richest: 1.0 (983) |
| Residence | Urban: 4.3 (1,482); Rural: 12.9 (5,571) |
| Floor | Not finished: 13.7 (5,173); Finished: 4.0 (1,880) |
| Wall | Not finished: 13.5 (4,876); Finished: 5.7 (2,173); 4 "other" excluded |
| Roof | Not finished: 20.4 (2,632); Finished: 5.6 (4,421) |

| Factor (Figure 3) | % positive in each tenth of cluster-months, lowest to highest value of the factor |
| --- | --- |
| Rainfall, month before | 23.6, 14.8, 9.6, 4.8, 7.6, 13.3, 12.7, 7.9, 9.4, 0.7 |
| Rainfall, two months before | 24.8, 3.5, 7.0, 7.4, 13.0, 8.7, 6.9, 7.7, 12.8, 16.2 |
| Soil moisture | 19.3, 14.1, 8.1, 11.6, 14.2, 18.4, 7.6, 2.3, 1.8, 7.4 |
| Day temperature, month before | 2.9, 3.4, 7.4, 13.6, 18.9, 15.2, 11.5, 6.8, 8.9, 21.1 |
| Day temperature, two months before | 2.6, 7.1, 9.1, 15.9, 14.2, 14.2, 15.7, 8.7, 11.8, 11.4 |
| Night temperature, month before | 1.6, 3.8, 11.5, 15.2, 17.8, 15.8, 12.3, 9.5, 10.2, 11.7 |
| Night temperature, two months before | 0.3, 4.1, 11.3, 18.7, 17.2, 12.5, 14.1, 13.0, 6.8, 10.4 |
| NDVI | 9.3, 20.0, 5.3, 8.9, 13.3, 13.9, 14.4, 8.8, 9.8, 7.2 |
| EVI | 11.9, 14.8, 10.4, 10.3, 14.5, 14.8, 8.0, 12.1, 5.2, 8.7 |
| Altitude | 17.6, 14.1, 14.4, 11.1, 9.3, 10.6, 12.4, 7.9, 7.4, 3.9 |

**Figure A1. How strongly the candidate factors move together.** Agreed with the user as an appendix-only figure. It feeds the step 4 decision on factors that overlap, and is not a result.

![Figure A1](Code/outputs/figures/figA1_predictor_correlation.png)

<small><b>Figure A1.</b> Spearman rank correlation between each pair of the 19 candidate factors, over the 7,053 children, each pair using the children with both values. Orange cells are positive correlations, blue negative, and the shade deepens with strength. The diagonal is each factor with itself. Sex is coded 1 = female and residence 1 = rural. The outcome is not included. Unweighted.</small>

How to read it: each cell is the rank correlation of the factor in its row with the factor in its column, from −1 (as one rises the other falls, in perfect step) through 0 (no monotonic relation) to +1 (they rise together in perfect step). The matrix is symmetric. Pairs with an absolute correlation of 0.7 or more, from `Code/outputs/tables/figA1_predictor_correlation.csv`:

| Pair | Spearman ρ |
| --- | --- |
| NDVI – EVI | +0.96 |
| Day temperature, month before – two months before | +0.92 |
| Night temperature, month before – two months before | +0.91 |
| Day temperature, month before – EVI | −0.76 |
| Day temperature, month before – NDVI | −0.73 |
| Wealth quintile – finished roof | +0.73 |
| Day – night temperature, month before | +0.72 |
| Wealth quintile – finished floor | +0.71 |
| Day temperature, two months before – night temperature, month before | +0.70 |
| Finished floor – finished wall | +0.70 |

Age, sex and treated-net use correlate with every other factor at 0.09 or less in absolute value. These pairs bear on step 4: two factors that move almost in step cannot both be given a stable adjusted odds ratio. Which to keep, combine or drop is a method decision for that step.

**Step 4, the logistic regression (`Code/12_sq1_logistic.py`; all outputs in `Code/outputs/tables/sq1_*`).**

*Method, agreed with the user before fitting.*
- The user reviewed a first proposal and added refinements: quasi-complete as well as complete separation; linearity assessed on the log-odds scale; VIF bands read as guides; events per parameter counted over all estimated parameters.
- Model: ordinary maximum-likelihood logistic regression of `hml32` with cluster-robust standard errors on the 316 primary sampling units (`hv001`). A survey-weighted pseudo-likelihood model is run as a check.
- Sample: 7,049 children, the 7,053 minus the 4 with wall "other". IRS "don't know" is a third category.
- Factors:
  - categorical: age (12-month bands); sex, treated net, residence and finished floor / wall / roof (yes/no); IRS (no / yes / don't know); wealth quintile;
  - environmental, per 1 SD: rainfall in each of the two months before; soil moisture; day and night surface temperature in the month before; NDVI; altitude.
- Dropped as near-duplicates before fitting: temperatures two months before (ρ = 0.92 day, 0.91 night, with the month before) and EVI (ρ = 0.96 with NDVI). With all 10 environmental factors the VIFs were 9.4–13.5; with the reduced set the highest was 5.1.
- Rule fixed in advance: a continuous factor whose restricted cubic spline (4 knots at the 5th, 35th, 65th and 95th percentiles) departs from a straight line on the log-odds scale with cluster-robust Wald p < 0.01 enters as quartiles.
- Factors are ranked by their joint cluster-robust Wald χ². Hypothesis 1 is the joint Wald test that all coefficients are zero.

*Separation.*
- No category level has zero positives or zero negatives, so there is no complete or quasi-complete separation by level (`sq1_separation.csv`).
- Sparsest levels: IRS "don't know", 3 positive of 41; richest quintile, 10 of 983; IRS yes, 45 of 1,014.
- The fit converged without warnings. Largest |coefficient| 2.45, largest standard error 0.71; no sign of quasi-complete separation in the estimates.

*Linearity in the logit* (`sq1_linearity.csv`; spline test with 2 df, Box–Tidwell x·ln x alongside):

| Factor | Spline χ² | p | Box–Tidwell p | Enters as |
| --- | --- | --- | --- | --- |
| Rainfall, month before | 28.82 | < 0.0001 | < 0.0001 | quartiles |
| Rainfall, two months before | 12.55 | 0.0019 | 0.0138 | quartiles |
| Soil moisture | 2.50 | 0.287 | 0.129 | per SD |
| Day surface temperature, month before | 6.42 | 0.040 | 0.101 | per SD |
| Night surface temperature, month before | 7.58 | 0.023 | 0.0062 | per SD |
| NDVI | 0.05 | 0.975 | 0.694 | per SD |
| Altitude | 6.43 | 0.040 | 0.0070 | per SD |

Under the rule, both rainfall factors enter as quartiles. Night temperature and altitude are below 0.01 by Box–Tidwell but not by the spline test, which is the one the rule names, so they stay linear. Day temperature, night temperature and altitude all have spline p between 0.01 and 0.05: some curvature, short of the threshold.

*Collinearity and size of the final model.*
- Final model: 27 parameters (23 planned, plus 4, since each rainfall factor now has 3 quartile terms instead of 1).
- Events per parameter: 784 / 27 = 29.0.
- VIF maximum 5.36 (night temperature); every other term below 5 (`sq1_vif.csv`).
- Night temperature stability: aOR 0.98 (95% CI 0.67–1.43) with day temperature in the model, 1.06 (0.73–1.53) without it.

*Main model* (`sq1_coefficients.csv`): n = 7,049, 784 positive, 316 clusters; McFadden pseudo-R² 0.182. Adjusted odds ratios, 95% CI, p:

| Term | aOR | 95% CI | p |
| --- | --- | --- | --- |
| Age 12–23 months | 2.13 | 1.49–3.05 | < 0.001 |
| Age 24–35 months | 3.92 | 2.86–5.39 | < 0.001 |
| Age 36–47 months | 3.86 | 2.86–5.21 | < 0.001 |
| Age 48–59 months | 4.79 | 3.45–6.64 | < 0.001 |
| Female | 1.09 | 0.94–1.26 | 0.272 |
| Slept under a treated net | 0.67 | 0.55–0.81 | < 0.001 |
| IRS: yes | 0.23 | 0.13–0.39 | < 0.001 |
| IRS: don't know | 0.79 | 0.20–3.17 | 0.739 |
| Wealth: poorer | 0.81 | 0.64–1.04 | 0.095 |
| Wealth: middle | 0.80 | 0.56–1.16 | 0.244 |
| Wealth: richer | 0.35 | 0.21–0.57 | < 0.001 |
| Wealth: richest | 0.09 | 0.04–0.20 | < 0.001 |
| Rural | 1.50 | 0.79–2.86 | 0.213 |
| Finished floor | 0.97 | 0.68–1.38 | 0.872 |
| Finished wall | 1.90 | 1.23–2.95 | 0.004 |
| Finished roof | 0.34 | 0.22–0.52 | < 0.001 |
| Soil moisture (per SD) | 0.93 | 0.75–1.14 | 0.475 |
| Day surface temperature (per SD) | 1.43 | 1.06–1.93 | 0.020 |
| Night surface temperature (per SD) | 0.98 | 0.67–1.43 | 0.917 |
| NDVI (per SD) | 1.41 | 1.04–1.89 | 0.025 |
| Altitude (per SD) | 0.76 | 0.54–1.08 | 0.125 |
| Rainfall, month before: Q2 / Q3 / Q4 | 0.67 / 0.93 / 1.25 | 0.42–1.06 / 0.54–1.60 / 0.68–2.30 | 0.088 / 0.804 / 0.473 |
| Rainfall, two months before: Q2 / Q3 / Q4 | 0.84 / 0.63 / 1.07 | 0.49–1.44 / 0.35–1.12 / 0.64–1.79 | 0.526 / 0.112 / 0.807 |

References: age 0–11 months, male, no net, no IRS, poorest, urban, not finished, lowest rainfall quartile.

*Hypothesis 1:* joint Wald χ² = 481.6, df = 27, p = 9.5 × 10⁻⁸⁵ (`sq1_hypothesis1.csv`).

*Ranking by joint Wald χ²* (`sq1_factor_ranking.csv`; χ², df, p):
1. Age 121.4 (4, < 0.001)
2. Wealth 51.5 (4, < 0.001)
3. IRS 29.6 (2, < 0.001)
4. Roof 25.8 (1, < 0.001)
5. Treated net 17.2 (1, < 0.001)
6. Wall 8.4 (1, 0.004)
7. Rainfall month before 5.9 (3, 0.119)
8. Day temperature 5.4 (1, 0.020)
9. Rainfall two months before 5.3 (3, 0.152)
10. NDVI 5.0 (1, 0.025)
11. Altitude 2.3 (1, 0.125)
12. Residence 1.5 (1, 0.213)
13. Sex 1.2 (1, 0.272)
14. Soil moisture 0.5 (1, 0.475)
15. Floor 0.03 (1, 0.872)
16. Night temperature 0.01 (1, 0.917)

χ² grows with degrees of freedom, so factors with more levels (age, wealth) are ranked with their df shown.

*Cluster-robust vs conventional standard errors* (`sq1_se_comparison.csv`): ratio median 1.44, range 0.92–2.23. Ignoring clustering would understate most standard errors.

*Survey-weighted check* (`sq1_weighted_vs_unweighted.csv`; weights `hv005`/10⁶ normalised to mean 1; strata not used):
- Terms changing direction (crossing aOR = 1), all with p > 0.05 in both models: wealth middle, night temperature, rainfall month before Q3, rainfall two months before Q2.
- Terms changing side of p = 0.05: wealth richer, finished wall, NDVI.

*Not interpreted here.* The finished-wall odds ratio is above 1 after adjustment, the opposite direction to its unadjusted share in Figure 2. Wall, floor, roof and wealth are correlated (ρ 0.50–0.73, Figure A1), so this estimate is net of the others; its meaning is for step 5.

*Written into the report (agreed with the user).*
- `Methods` and `Results` paragraphs under "Sub-question 1".
- Figure 4: a forest plot of all 27 adjusted odds ratios, drawn by `Code/13_fig4_sq1_forest.py` from `sq1_coefficients.csv` without refitting.
- One sentence in `Results` names the three estimates whose intervals include 1 with survey weights:
  - richer quintile 0.65 (0.33–1.26);
  - finished wall 1.70 (0.96–3.01);
  - NDVI 1.19 (0.89–1.59).
- The figure went in before the two regional figures, so those were renumbered from 3 and 4 to 4 and 5: scripts, image files and every current reference.

Correction made before anything entered the report: the first version of the table above had five values rounded by hand from three-decimal output. They now follow two-decimal formatting of `sq1_coefficients.csv`: wealth poorer 0.82 → 0.81; finished wall 1.91 → 1.90; finished roof lower limit 0.23 → 0.22; NDVI upper limit 1.90 → 1.89; rainfall month before Q3 lower limit 0.55 → 0.54.

### Sub-question 2: malaria prevalence by region

**Step 3, Figures 5 and 6 in the report (numbered 3 and 4 until the step 4 forest plot was inserted before them, then 4 and 5 until the model diagram was inserted as Figure 1).** Agreed with the user before they were drawn; the optional map of cluster points was dropped by the user.
- The numbers come from `Code/09_regional_prevalence.py`, written to `Code/outputs/tables/regional_prevalence.csv`.
- Each region's prevalence is Σ(weight × positive) / Σ(weight), with weight = `hv005` / 1,000,000, over the 7,053 children in located clusters.
- Computing it on this subset gives the same point estimate as treating the subset as a subpopulation of the full design; the two differ only in the standard error. That choice is left to step 4, so no interval is drawn.
- National weighted prevalence: 9.08% (unweighted 11.12%). Regional range: 0.20% (Kampala) to 34.44% (Karamoja).

| Region | Children | Clusters | Positive | Unweighted % | Weighted % |
| --- | --- | --- | --- | --- | --- |
| Karamoja | 511 | 18 | 164 | 32.09 | 34.44 |
| West Nile | 500 | 20 | 113 | 22.60 | 22.00 |
| Busoga | 439 | 17 | 94 | 21.41 | 21.21 |
| Lango | 497 | 24 | 79 | 15.90 | 12.33 |
| Acholi | 644 | 26 | 89 | 13.82 | 12.30 |
| Bunyoro | 639 | 25 | 66 | 10.33 | 9.18 |
| North Buganda | 413 | 21 | 47 | 11.38 | 8.80 |
| Teso | 516 | 19 | 46 | 8.91 | 8.23 |
| Bugisu | 400 | 19 | 22 | 5.50 | 4.84 |
| Tooro | 573 | 26 | 34 | 5.93 | 4.73 |
| Bukedi | 424 | 19 | 14 | 3.30 | 3.32 |
| Ankole | 326 | 18 | 9 | 2.76 | 2.58 |
| South Buganda | 520 | 27 | 5 | 0.96 | 0.56 |
| Kigezi | 380 | 18 | 1 | 0.26 | 0.27 |
| Kampala | 271 | 19 | 1 | 0.37 | 0.20 |

Map construction (`Code/10_fig5_region_map.py`):
- Shapefile names were matched to the DHS names, with "South Central" → South Buganda and "North Central" → North Buganda. The duplicate Bukedi polygon was dropped. The script fails if any region is unmatched, and all 15 matched.
- Labels sit at each region's pole of inaccessibility (shapely `polylabel`). The first version used `representative_point()`, which put the North Buganda and Kigezi labels on region edges.
- Kampala is labelled outside with a leader line.
- The outcome (prevalence) has its own colour, plum, used in both Figures 5 and 6 and kept distinct from the three factor-group colours.
- Kigezi, Kampala and South Buganda each rest on 1 to 5 positive children. Their percentages are correspondingly sensitive to single cases, which matters when intervals are added in step 4.

**Step 4, confidence intervals and the test of hypothesis 2 (`Code/14_sq2_regional_ci.py`; outputs `Code/outputs/tables/sq2_*`).**

*Method, agreed with the user before running.*
- Domain estimation: the variance uses the full design (7,780 children, 16 strata `hv022`, 340 PSUs `hv001`, weight `hv005`/10⁶), with the 7,053 located children as the domain.
- Ratio estimator per region; Taylor linearisation with the with-replacement approximation.
- 95% CI on the logit scale with a t quantile on the design degrees of freedom (340 − 16 = 324).
- Hypothesis 2: design-based adjusted Wald F test of equal prevalence across the 15 regions.
- No pairwise comparisons.
- Second route: a survey-weighted logistic regression of infection on region over the domain, with cluster-robust SEs.

*Design checks* (`sq2_design_check.csv`): 17–27 PSUs per stratum; no stratum with a single PSU. The domain covers 316 PSUs and 784 positives.

*Consistency*:
- The point estimates equal the step 3 weighted prevalences (largest difference 1.4 × 10⁻¹⁴ points).
- The weighted logistic regression reproduces every regional prevalence to 4 × 10⁻¹³ points, a second route to the same estimates.

*Regional prevalence, survey-design 95% CI* (`sq2_regional_ci.csv`; deff = design variance ÷ simple-random-sample variance):

| Region | Children | Clusters | Positive | % | 95% CI | deff |
| --- | --- | --- | --- | --- | --- | --- |
| Karamoja | 511 | 18 | 164 | 34.4 | 25.8–44.3 | 5.11 |
| West Nile | 500 | 20 | 113 | 22.0 | 17.3–27.5 | 1.96 |
| Busoga | 439 | 17 | 94 | 21.2 | 13.3–32.1 | 6.02 |
| Lango | 497 | 24 | 79 | 12.3 | 6.8–21.4 | 6.03 |
| Acholi | 644 | 26 | 89 | 12.3 | 8.6–17.3 | 2.84 |
| Bunyoro | 639 | 25 | 66 | 9.2 | 5.7–14.5 | 3.64 |
| North Buganda | 413 | 21 | 47 | 8.8 | 4.0–18.2 | 5.98 |
| Teso | 516 | 19 | 46 | 8.2 | 4.2–15.6 | 5.30 |
| Bugisu | 400 | 19 | 22 | 4.8 | 1.8–12.3 | 4.91 |
| Tooro | 573 | 26 | 34 | 4.7 | 2.6–8.5 | 2.57 |
| Bukedi | 424 | 19 | 14 | 3.3 | 1.2–8.7 | 3.63 |
| Ankole | 326 | 18 | 9 | 2.6 | 0.62–10.2 | 4.46 |
| South Buganda | 520 | 27 | 5 | 0.6 | 0.21–1.5 | 0.72 |
| Kigezi | 380 | 18 | 1 | 0.3 | 0.04–1.9 | 1.02 |
| Kampala | 271 | 19 | 1 | 0.2 | 0.03–1.5 | 0.56 |
| All regions (domain) | 7,053 | 316 | 784 | 9.1 | 7.4–11.0 | |

Design effects of 2–6 in most regions show how strongly positive cases cluster within survey clusters. Intervals that ignored the design would be roughly √deff times too narrow. The three regions with 1–5 positives have design effects near or below 1; their intervals rest on very few cases.

*Hypothesis 2* (`sq2_hypothesis2.csv`):
- Design-based Wald χ² = 226.1 on 14 df; adjusted F = 15.50 on (14, 311) df; p = 2.0 × 10⁻²⁸.
- Second route (weighted logistic regression, joint Wald on the 14 region terms): χ² = 177.9 on 14 df, p = 1.7 × 10⁻³⁰.
- The two statistics differ because the second route does not use the strata. Both reject equal prevalence.

*Check on the weighted standard errors.*
- `statsmodels` warns that clustered covariance is "not fully supported with var_weights". This construction is used here and in the sub-question 1 weighted check.
- The cluster sandwich was therefore computed by hand for the sub-question 1 weighted model: bread = inverse weighted Hessian; meat = cluster sums of weighted scores, with the G/(G−1)·(n−1)/(n−k) correction.
- It matches `statsmodels` exactly: coefficients to 8 × 10⁻¹⁵, standard-error ratio 1.0000 for every term. The warning does not affect these results.

*Figure 6.*
- Redrawn by `11_fig6_region_ranked.py` with the 95% intervals as bars, reading `sq2_regional_ci.csv` and `sq2_hypothesis2.csv` instead of recomputing.
- Interval limits below 1% are printed to two decimals, so that 0.03% does not show as "0.0". Point estimates stay at one decimal, matching Figure 5 and the text.

### Sub-question 3: what if more homes were sprayed or had finished roofs

**Step 3, the levers chart (Figure 7 in the report, numbered 6 until the model diagram was inserted as Figure 1) and the four-group chart (Figure 7 at the time, moved to this appendix as Figure A2 on 2026-12-13).** Proposed and agreed with the user before they were drawn.
- A scatter of regional prevalence against regional coverage was considered and not proposed. With 15 points, it invites reading a region-level pattern as if it applied to individual children (the ecological fallacy). Figure 7 shows the same numbers without implying that.
- Coverage is measured over children, not households. Why: the model's population and the outcome's are children under five, so the levers are measured over the same children. This rests on the design of the analysis, not on an external source.

*Regional lever coverage* (`Code/outputs/tables/sq3_region_levers.csv`, written once by `15_fig7_sq3_levers_by_region.py` and to be read by the model):
- Weighted % of children in a home sprayed in the past 12 months, over children with a known answer (7,012).
- Weighted % of children under a finished roof.

| Region | % sprayed | % finished roof |
| --- | --- | --- |
| Kampala | 4.8 | 99.9 |
| South Buganda | 3.3 | 98.7 |
| North Buganda | 0.0 | 93.1 |
| Busoga | 10.6 | 84.4 |
| Bukedi | 66.4 | 71.7 |
| Bugisu | 6.9 | 82.2 |
| Teso | 44.4 | 23.4 |
| Karamoja | 1.6 | 6.4 |
| Lango | 60.7 | 32.4 |
| Acholi | 18.4 | 14.9 |
| West Nile | 1.4 | 17.2 |
| Bunyoro | 0.2 | 82.8 |
| Tooro | 2.5 | 96.5 |
| Ankole | 0.3 | 95.8 |
| Kigezi | 1.8 | 99.7 |
| All regions | 12.2 | 73.7 |

North Buganda has no sprayed child in the sample (0 of 406), and Bunyoro and Ankole 2 and 1. In those regions the model's "sprayed" group has almost no observed children; its exposure has to come from the national adjusted odds ratio, not from that region. This is for step 4.

*The four groups* (`Code/outputs/tables/sq3_irs_roof_groups.csv`; unweighted; 7,012 children, 781 positive):

| Group | Children | Positive | % | Clusters |
| --- | --- | --- | --- | --- |
| Not sprayed, roof not finished | 2,077 | 505 | 24.3 | 158 |
| Not sprayed, finished roof | 3,921 | 231 | 5.9 | 266 |
| Sprayed, roof not finished | 547 | 30 | 5.5 | 74 |
| Sprayed, finished roof | 467 | 15 | 3.2 | 85 |

The smallest group, sprayed with a finished roof, has 467 children and 15 positives. Each group is unadjusted; the adjusted odds ratios for IRS (0.23) and finished roof (0.34) are the ones the model will use.

![Figure A2](Code/outputs/figures/figA2_sq3_irs_roof_groups.png)

<small><b>Figure A2.</b> Percentage of children testing positive by microscopy in each combination of dwelling spraying (past 12 months) and roof material, with the number of children in each group. Unweighted; 7,012 children whose household knew whether it had been sprayed, 781 of them positive. Grey line: all 7,012 children, 11.1%. Each group is compared with no other factor held fixed; the adjusted associations are in Figure 4 of the report. `Code/15b_figA2_sq3_irs_roof_groups.py`.</small>

**Agreed with the user for step 4 (2026-12-10).** Two model outputs are added to the sub-question 3 plan, with the method to be proposed and agreed before anything is run:
- compartmental curves: the share of children (and mosquitoes) in each state over time, from each region's calibrated starting equilibrium to its new level under each scenario, for a few contrasting regions;
- the basic reproduction number R₀ for each region at its observed levels, and the controlled reproduction number under each scenario, each with a range across plausible parameter values.

Why R₀ is included: its threshold at 1 says whether an intervention could interrupt transmission, not only lower prevalence. The source is to be read in full before it is cited (Smith et al., 2012, so far read as abstract only).

Two cautions recorded now, to be carried into `Methods`. First, R₀ here is calibrated from one survey with published mosquito parameters, not measured. Second, the curves have no seasonality, because the data are one December–January snapshot: they show the path between two steady states, not a monthly forecast.

**Step 4 method, agreed with the user (2026-12-11).** Proposed by Claude, with sources read first; the user agreed the model and Claude's recommendations, then chose the scenario levels.

*Sources read for the model.*

| Source | How read | What it supplies |
| --- | --- | --- |
| Smith et al. (2012) | Full text (Europe PMC XML); equations read from the formula images of Boxes 7 and 8 | The two-equation model of Smith and McKenzie (Box 7): dx/dt = m·a·b·z·(1 − x) − r·x; dz/dt = a·c·x·(e^(−g·v) − z) − g·z. R₀ = m·a²·b·c·e^(−g·v) / (g·r) (Box 8, written there as λS²P·bc/r). Notation (Box 2). Malaria is not endemic if R₀ < 1, or, after control, if R꜀ < 1 (Figure 2 legend). |
| Smith & McKenzie (2004) | Full text (Europe PMC XML) | Worked values: a = 0.3, b = 0.5, c = 0.5, g = 0.1 (about 10-day mosquito life), r = 0.01 (100-day infection). |
| Mandal et al. (2011) | Full text, Table 4 | Ranges: a 0.01–0.5 per day; b 0.2–0.5; c 0.5; m 0.5–40; r 0.005–0.05 per day; mosquito death rate 0.05–0.5 per day; mosquito latent period 5–15 days. |
| Bretscher et al. (2011) | Full PDF, supplied by the user | Mean duration of untreated *P. falciparum* infection, Navrongo cohort (216 people): 54.9 days (gamma), 139.9 (Weibull, best fit), 205.3 (lognormal), 219.7 (exponential, worst fit); malariatherapy about 200 days (citing Sama et al. 2006a). The authors warn that models assuming exponential infection survival "may be biased". |
| Brady et al. (2016) | Full text (Europe PMC XML) | Vectorial capacity V = m·a²·pⁿ / (−ln p) (Box 1); the elasticity of V to biting is 2 (Table 1). Why reducing bites acts on both sides of the cycle. |
| Uganda Ministry of Health (2023) | PDF text | "At least 90% of the population at risk are protected through appropriate vector control" (Strategy 1.1, p. 38). Spraying to extend to West Nile, Acholi, Lango, Teso, Bukedi and Busoga, not Karamoja (pp. 32, 63). Shift toward *An. arabiensis* where spraying has been done (p. 27). No target for roofs. |
| WHO (2024), IRS operational manual | Landing page only (screenshot from the user); the PDF returns 403 to scripted requests | Not used. Its section 1.1.7, "Coverage targets", is not read. An "80% or more" figure attributed to WHO by a secondary source is not used. |

Smith et al. (2014, *Trans R Soc Trop Med Hyg*) was found but its full text did not download; it is not used.

*The model.* Each region holds four groups of children (sprayed or not × finished roof or not), with weights wᵢ equal to the region's weighted share of children in each group, over children with a known spraying answer. Each group's exposure to bites, εᵢ, relative to an unsprayed child under an unfinished roof, is ε_IRS if sprayed times ε_roof if under a finished roof.
- Children: dxᵢ/dt = εᵢ·m·a·b·z·(1 − xᵢ) − r·xᵢ.
- Mosquitoes: dz/dt = a·c·(Σ wᵢ·εᵢ·xᵢ)·(e^(−g·v) − z) − g·z.
- With every εᵢ = 1 this is the Smith and McKenzie model above.

*Why the adjusted odds ratios are the exposure factors.* At equilibrium xᵢ / (1 − xᵢ) = εᵢ·m·a·b·z / r, so the odds ratio between two groups in the same region equals the ratio of their exposures. ε_IRS = 0.23 and ε_roof = 0.34, the adjusted odds ratios of sub-question 1, therefore enter directly, with no conversion from odds ratio to risk ratio. This is Claude's derivation from the model's equations, not a cited result. Regions with almost no sprayed children (North Buganda, Bunyoro, Ankole) use the same national value, which is the only estimate available.

*Both sides of the cycle (agreed).* Lower exposure means fewer bites on the protected child, and so both less infection in the child and fewer mosquitoes infected from that child (the εᵢ in the mosquito equation). Why: in Ross–Macdonald models biting enters twice, as a² (Smith et al., 2012), and the elasticity of vectorial capacity to biting is 2 (Brady et al., 2016). The odds ratio measures only the child's side, so the model is also run with εᵢ removed from the mosquito equation ("child side only") and reported as the lower bound.

*Calibration.* For each region, the mosquito density m is chosen so that the model's equilibrium reproduces the weighted regional prevalence of sub-question 2. Once calibrated, the equilibrium depends only on a·c/g and the two exposure factors: b, r, m and v are absorbed. They set only the speed of the curves.

*Reproduction numbers.* With both sides, R = m·a²·b·c·e^(−g·v)/(g·r) × Σ wᵢ·εᵢ²; with the child side only, × Σ wᵢ·εᵢ. Reported per region:
- R꜀ at current coverage. This is the reproduction number with today's spraying and roofs and with everything else in place (nets, treatment). It is what the plan above called "R₀ at observed levels".
- R꜀ under each scenario.
- R₀ with no spraying and no finished roofs (every εᵢ = 1). This is an extrapolation outside the observed coverage.

*Scenarios (agreed).*
1. Spraying: every region raised to 90% of children in sprayed homes. Why: Uganda's plan targets 90% of the population at risk protected by vector control (p. 38). That target covers vector control in general, not spraying alone; this is stated wherever the scenario is described. Regions already above 90% are unchanged (none are).
2. Roofs: regions below the national share of children under a finished roof (73.7%, read from `sq3_region_levers.csv`, not typed in) are raised to it; regions above are unchanged. Why: no policy sets a roof target, so this is an illustrative catch-up anchored in the survey's own national level. It is labelled illustrative.
3. Combined: both at once.

Children newly sprayed, or newly under a finished roof, are drawn at random from those without, independently of the other lever. So each scenario keeps the other lever's distribution as it is, and the order in which the two are applied makes no difference.

*Parameters.*

| Parameter | Central | Range | Source |
| --- | --- | --- | --- |
| a, human bites per mosquito per day | 0.3 | 0.01–0.5 | Smith & McKenzie (2004); range Mandal et al. (2011) |
| b, chance an infectious bite infects a child | 0.5 | 0.2–0.5 | same |
| c, chance a mosquito is infected biting an infected child | 0.5 | fixed (no range given) | same |
| g, mosquito death rate per day | 0.1 | 0.05–0.5 | same |
| v, days for the parasite to develop in the mosquito | 10 | 5–15 | Mandal et al. (2011) range; 10 is the midpoint, labelled as such |
| r, recovery rate per day | 0.01 (100 days) | 0.0045–0.018 (220 to 55 days) | central Smith & McKenzie (2004); range Bretscher et al. (2011), untreated infections |
| m, mosquitoes per person | calibrated | — | sub-question 2 prevalence |
| ε_IRS, ε_roof | 0.23, 0.34 | their 95% CIs | sub-question 1 |

*Ranges.* 2,000 draws with a fixed seed. a and g are drawn uniformly over their ranges (the sources give ranges, not distributions, so uniform is a choice, not a finding). Each log odds ratio is drawn from a normal with its cluster-robust standard error. The two are drawn independently, because the covariance between them was not exported from the sub-question 1 fit; this is an approximation. Each regional prevalence is drawn on the logit scale from its sub-question 2 interval. The range reported is the 2.5th to 97.5th percentile of the draws: a range across plausible values, not a confidence interval.

*Curves.* Children infected and mosquitoes infectious over three years, from the calibrated equilibrium, with each scenario switched on at time 0, at central parameters. Regions chosen by a rule fixed before running: the highest prevalence, the highest current spraying coverage, and the median prevalence.

*Assumptions, to carry into `Methods`.*
- Children under five stand in for the whole human reservoir; there is no prevalence for older ages in the data.
- The parameters are generic, from reviews and a Ghanaian cohort, not Ugandan. The plan's note of a shift toward the outdoor-biting *An. arabiensis* where spraying has been done (p. 27) is not represented.
- No superinfection, acquired immunity, seasonality or imported infection. If R꜀ falls below 1 the model sends prevalence to zero; that is a property of the model, not a prediction of elimination.
- Constant recovery (exponential infection survival), which Bretscher et al. (2011) found fitted their data worst.
- Spraying acts only through bites on the sprayed household's children. Its effect in killing mosquitoes (a community effect) is not added, beyond what the odds ratio already contains.

**First run (2026-12-11): the method does not hold up; on hold pending the user's decision.** `Code/17_sq3_transmission_model.py` ran and passed all its checks:
- calibration reproduces each regional prevalence (largest error 2 × 10⁻¹² points);
- the homogeneous case gives R = (1 + K·x)/(1 − x) exactly;
- the model's within-region odds ratios equal ε_IRS and ε_roof;
- a 20-year simulation reaches the computed equilibrium.

The problem is in what the model implies, not in the code. Without superinfection, immunity or uneven biting, a region's prevalence fixes its reproduction number close to 1. At central parameters, R꜀ at current coverage is 1.00 (Kampala, Kigezi) to 2.35 (Karamoja). Any intervention that cuts bites by more than that margin sends the model's prevalence to zero. Under 90% spraying, every region's central value is 0, with central R꜀ 0.15–0.51. The upper end of the range across draws is also 0 in every region, both sides included. With the child side only, the upper end is 2.85% (Karamoja) and 3.08% (Lango). These are properties of the model's structure. They are not reported as findings. Outputs kept in `Code/outputs/tables/sq3_model_*`.

**Superinfection checked and rejected (2026-12-11).** The user chose superinfection (Macdonald–Dietz, Smith et al. 2012 Box 6), on Claude's advice that it would raise the calibrated R.
- Read from the formula images: recovery under superinfection is ρ(h, r) = h / (e^(h/r) − 1). Equilibrium prevalence is then 1 − e^(−h/r).
- Calibrated to the same prevalence, this gives a lower R, not a higher one: 1.86 against 2.31 at 34.44%, and 1.48 against 1.67 at 21.21% (K = 1.5). Slower clearance means less transmission is needed to sustain the same prevalence.
- The advice was wrong. It was corrected before anything was run with it.

**What the literature says about calibrating R from prevalence.** Smith et al. (2007), full text read:
- They estimated R₀ for 121 African populations from the entomological inoculation rate together with prevalence. The estimates "range from near one to more than 3,000"; median 115, interquartile range 30–815.
- They cite an earlier estimate of 2,000–5,000 for Lira, Uganda.
- Uneven biting raises R₀ by the factor 1 + α, where α is the squared coefficient of variation of biting rates (the "index of biting disparity").
- Their α and b/r estimates come from Smith et al. (2005, *Nature*). That paper did not download (Europe PMC returns an error); it is to be requested from the user.

Our survey has no entomological measure, so prevalence alone has to fix R. That is why a model with even biting puts R near 1.

**Revised method, option C, agreed with the user (2026-12-13).** This supersedes the first run.

*Smith et al. (2005): abstract only.* Read from the user's screenshot of the Nature page; the full text is paywalled and the author manuscript did not download. The abstract states:
- "20% of people receive 80% of all infections";
- "individual infections last about six months on average, per infectious bite";
- "children who clear infections are not immune to new infections".

*Biting disparity α = 4.08.* This is Claude's derivation, not a number printed in the source. Under a gamma distribution of biting weights with mean 1 and variance α (the distribution Smith et al. 2007 say the 2005 analysis used), the top 20% of people receive 80% of infections when α = 4.08 (shape 0.245). R₀ is then larger by 1 + α ≈ 5.1 (Smith et al., 2007). For comparison, the top 20% receive 52% when α = 1 and 65% when α = 2.

*Part B, no mosquito feedback (the answer the data support).* In each region, group odds are εᵢ × O, with εᵢ the adjusted odds ratios, and O chosen so that the groups average to the observed regional prevalence. A scenario re-weights the groups to the new mix of children. The force of infection is held as it is. No mosquito parameter enters. Uncertainty comes from the odds ratio and prevalence intervals. This replaces "child side only" as the lower bound.

*Part A, transmission with uneven biting.*
1. Each child has a biting weight s drawn from the gamma distribution above, independent of spraying and roof. A child's force of infection is εᵢ·s·H, where H = m·a·b·z.
2. Superinfection (Macdonald–Dietz): recovery ρ(h, r) = h/(e^(h/r) − 1). Why include it, when on its own it lowered R: the 20/80 estimate was made with "the Γ distribution and the equations for superinfection" (Smith et al., 2007, describing the 2005 analysis), so using α without it would mix two models.
   - Group prevalence: 1 − (1 + α·εᵢ·u)^(−1/α), with u = H/r.
   - Mosquito infection weights each child by εᵢ·s, so protection still acts on both sides.
   - R = m·a²·b·c·e^(−g·v)/(g·r) × (1 + α) × Σ wᵢ·εᵢ².
3. With uneven biting, a group's odds ratio no longer equals its exposure ratio, so ε_IRS and ε_roof are calibrated. They are chosen so that a logistic regression of the model's expected positives, with the sub-question 1 counts of children per region and group, region fixed effects and the two levers, returns the adjusted odds ratios 0.23 and 0.34. This is a calibration choice; it mirrors what the sub-question 1 regression would estimate if the model were true.
4. Sensitivity: Part A also at α = 1 and α = 2, central parameters, appendix only.

Scenarios, ranges and curve regions are unchanged. The six-months-per-bite figure is b/r. It is not used, because the calibration absorbs b; r keeps the Bretscher range and sets the speed of the curves.

**Run of option C (2026-12-13)** (`Code/18_sq3_scenarios.py`; outputs `Code/outputs/tables/sq3_scen_*`). Checks, all passed:
- both parts reproduce each regional prevalence (largest error 3 × 10⁻¹³ points);
- α derived as 4.0845 (shape 0.2448);
- part A's calibrated exposure factors are ε_IRS = 0.169 and ε_roof = 0.254. From these, the regression on the model's expected positives returns exactly the target log odds ratios (−1.4889, −1.0773);
- at R = 0.999 the equilibrium prevalence is 0, and at R = 1.001 it is 0.008% (Karamoja);
- the 500-bin simulation reaches the analytic equilibrium after 30 years (Karamoja: 34.443% current, 0.000% combined).

Central values, % of children infected; the range is the 2.5th to 97.5th percentile of 2,000 draws.

| Region | Observed | B: spraying 90% | B: roofs | B: combined (range) | A: spraying 90% | A: roofs | A: combined (range) | A: R꜀ now (range) | A: R₀ no levers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kampala | 0.20 | 0.06 | 0.20 | 0.06 (0.01–0.52) | 0.00 | 0.20 | 0.00 (0.00–0.00) | 1.01 (1.00–1.10) | 16.2 |
| South Buganda | 0.56 | 0.17 | 0.56 | 0.17 (0.06–0.51) | 0.00 | 0.56 | 0.00 (0.00–0.00) | 1.05 (1.01–1.13) | 15.0 |
| North Buganda | 8.80 | 2.82 | 8.80 | 2.82 (1.15–6.60) | 0.00 | 8.80 | 0.00 (0.00–0.00) | 2.35 (1.40–4.69) | 18.1 |
| Busoga | 21.21 | 8.12 | 21.21 | 8.12 (4.51–15.04) | 0.18 | 21.21 | 0.18 (0.00–4.62) | 7.68 (3.16–18.30) | 38.2 |
| Bukedi | 3.32 | 2.15 | 3.24 | 2.09 (0.75–5.75) | 0.00 | 2.94 | 0.00 (0.00–0.89) | 1.88 (1.24–3.87) | 17.7 |
| Bugisu | 4.84 | 1.59 | 4.84 | 1.59 (0.58–4.51) | 0.00 | 4.84 | 0.00 (0.00–0.00) | 1.85 (1.22–3.45) | 8.2 |
| Teso | 8.23 | 4.03 | 5.18 | 2.50 (1.12–5.31) | 0.00 | 0.54 | 0.00 (0.00–0.00) | 2.77 (1.51–5.02) | 6.2 |
| Karamoja | 34.44 | 13.26 | 21.16 | 7.58 (4.48–13.13) | 4.63 | 16.57 | 0.00 (0.00–1.06) | 15.99 (5.11–27.41) | 17.3 |
| Lango | 12.33 | 7.57 | 8.36 | 5.06 (2.50–10.22) | 1.97 | 4.22 | 0.00 (0.00–1.11) | 4.92 (2.13–11.11) | 15.6 |
| Acholi | 12.30 | 4.72 | 7.33 | 2.74 (1.59–4.80) | 0.00 | 1.54 | 0.00 (0.00–0.00) | 3.50 (1.86–4.74) | 5.0 |
| West Nile | 22.00 | 7.76 | 13.81 | 4.67 (2.94–7.60) | 0.00 | 8.13 | 0.00 (0.00–0.00) | 6.89 (3.08–9.84) | 8.4 |
| Bunyoro | 9.18 | 2.97 | 9.18 | 2.97 (1.57–5.40) | 0.00 | 9.18 | 0.00 (0.00–0.00) | 2.75 (1.68–4.35) | 12.2 |
| Tooro | 4.73 | 1.50 | 4.73 | 1.50 (0.75–3.18) | 0.00 | 4.73 | 0.00 (0.00–0.00) | 1.57 (1.22–2.23) | 16.3 |
| Ankole | 2.58 | 0.80 | 2.58 | 0.80 (0.19–3.46) | 0.00 | 2.58 | 0.00 (0.00–0.00) | 1.31 (1.06–2.29) | 12.6 |
| Kigezi | 0.27 | 0.08 | 0.27 | 0.08 (0.01–0.62) | 0.00 | 0.27 | 0.00 (0.00–0.00) | 1.02 (1.00–1.13) | 15.4 |
| All regions | 9.08 | 3.50 | 7.54 | 2.82 (2.04–4.39) | 0.26 | 6.30 | 0.02 (0.00–0.49) | — | — |

Observations, before any decision about reporting:
- Part A at central values: under spraying at 90%, 12 of 15 regions go to 0; Karamoja (4.63%), Lango (1.97%) and Busoga (0.18%) do not. Under the combined scenario every region goes to 0, and the upper end of the range is at most 4.62% (Busoga).
- Part A at α = 1 and α = 2 (`sq3_scen_sensitivity.csv`): spraying at 90% gives 0 in every region. With α = 1 the calibrated exposure factors equal the odds ratios exactly, because a gamma with shape 1 under superinfection gives logistic group odds.
- Part A's R꜀ at current coverage runs from 1.01 (Kampala) to 15.99 (Karamoja). R₀ with no levers runs from 4.97 (Acholi) to 38.18 (Busoga). Smith et al. (2007) put R₀ for 121 African populations, from entomological and prevalence data, at a median of 115 (interquartile range 30–815). Part A's values are below that, because it is calibrated from prevalence alone.

**Reporting decision (2026-12-13), by the user on Claude's recommendation: part B only in `Report.md`.** Why: part A's scenario numbers are set by calibrating R from prevalence alone, which the survey cannot check, and at every α tried they send most regions to zero under spraying. Shown beside part B in `Results`, they would read as a second estimate of the same quantity. Part A, its R꜀ and R₀ values, its curves (`sq3_scen_curves.csv`) and the α sensitivity stay in this appendix. The "why two of four" goes into `Methods` → Sub-question 3, as agreed in step 2. Methods states part B's two limits beside the model: exposure to infectious mosquitoes is held fixed, and the odds ratios are associations taken as effects. Second route: the combined scenario was recomputed with separate scalar code (2 × 2 share tables, `brentq` per region). Karamoja 7.5836% and all regions 2.8192% match the script to four decimals.

**Hypothesis 3, answered (2026-12-15)** on part B, by the criterion fixed in step 2: does the change differ between regions by more than its range? Ranges of change are the 2.5th–97.5th percentiles of the 2,000 draws (`sq3_scen_results.csv`). There is no p-value, because the scenarios are calculations, not samples. Pairs of regions (of 105) whose ranges do not overlap: 52 with spraying at 90%, 62 with roofs at 73.7%, 55 with both. In every scenario the largest change is Karamoja's, and its range overlaps only West Nile's (and, with spraying, Busoga's). With both levers, Karamoja falls by 26.86 points (19.91–34.13) and Kampala by 0.14 (0.02–1.08). H₀ is rejected in the sense set in step 2. Part A is not used for this, because its spraying scenarios send most regions to zero and so make the change equal to the starting prevalence.

**Stop-spraying check against an observed resurgence (2026-12-15)** (`Code/24_sq3_stop_spraying.py`; outputs `Code/outputs/tables/sq3_stop_*`).

*Source, read in full* (Europe PMC full text, PMC8113470): Namuganga et al. (2021).
- Objective 1 used three Malaria Reference Centres where IRS (bendiocarb, rounds about every 6 months) stopped in 2014 after about 5 years: Aboke HCIV (Kole), Aduku HCIV (Kwania), Anyeke HCIV (Oyam). All three are in Lango.
- Outcome: monthly laboratory-confirmed malaria cases among all outpatients, corrected for testing rate.
- Baseline: the year before the final round.
- Cases kept falling for about 4–5 months after the final round (first-month adjusted IRR 0.19, 95% CI 0.09–0.42), then rose. Over months 10–31 the adjusted IRR was 5.24 (95% CI 3.67–7.50). Test positivity rose from 23.7–25.9% to 52.3–78.0%.

*Method.* Spraying is removed at month 0 in the calibrated model (all sprayed children become unsprayed, keeping their roof and infection status). The comparison quantity is the rate of new infections among uninfected children (λS), averaged over months 10–31, divided by its value before the change. It was chosen before the run to match the paper's window. Central parameters, with the first 100 of the 2,000 draws of `19_sq3_transmission_seis.py` for ranges. Bukedi and Teso are run the same way as projections, with no observation to compare against.

| Region | Sprayed now | R꜀ before → after | New infections, months 10–31 ÷ before | Prevalence: start → 10 months → 31 months |
| --- | --- | --- | --- | --- |
| Lango | 60.7% | 5.18 (2.02–13.60) → 11.57 (4.33–31.08) | 1.61 (1.16–2.39) | 12.3% → 27.2% (19.1–44.5) → 27.5% |
| Bukedi | 66.4% | 1.97 (1.25–4.14) → 6.11 (3.26–13.12) | 3.72 (2.14–8.96) | 3.3% → 16.8% (10.0–30.0) → 17.8% |
| Teso | 44.4% | 2.89 (1.55–4.58) → 5.10 (2.65–8.09) | 1.73 (1.45–2.66) | 8.2% → 16.6% (10.3–26.7) → 17.1% |

Shape of the model's curves:
- New infections jump at month 0, to 3.0 times their earlier level in Lango, 2.75 in Bukedi and 2.0 in Teso, because the formerly sprayed children are fully exposed at once.
- They then fall back as more children are already infected, since the model counts only infections in uninfected children.
- Prevalence settles within about 10–16 months.

Observations, before any decision about reporting:
- The model's ratio for Lango (1.61, 1.16–2.39) lies below the observed 5.24 (3.67–7.50); the ranges do not overlap.
- Differences between the two quantities that could account for some of this:
  - clinic cases at all ages against new infections in children under five;
  - a baseline after about five years of spraying, at a coverage the paper does not state in the text read, against 60.7% of children in sprayed homes in 2018–19;
  - insecticide acting for months after the last round against protection removed at once;
  - seasonal adjustment in the paper, and no seasons in the model;
  - spraying acting in the model only through bites on sprayed households, with no community effect on mosquito survival;
  - only infections in uninfected children counted, where clinical episodes can also come from new infections in children already infected.
- None of these was tested.

**Reporting decision revised (2026-12-13, later the same day), by the user.** The user asked for the disease modelling they had in mind:
- equations showing how the whole spread moves, in humans and mosquitoes;
- spraying and roofs as a combined force on R₀;
- how R changes with one lever or both;
- how long transmission takes to be curbed;
- what R > 1 and R < 1 mean;
- compartmental curves, at least for the combined scenario.

They added their earlier notebook, `Attachments/Ekiru_Ernest_Ochepa_Uganda_Final_Project.ipynb`, cells 99–110, as the model of the flow wanted, and said this flow is what they want for the project generally.

*Review of the notebook's SEIR section (by Claude, agreed by the user).*
- Kept: equations explained as inflow minus outflow; a curve per compartment, annotated; R₀ printed and explained; baseline against intervention, put in programme terms.
- Changed, with reasons:
  - human-only SEIR → humans and mosquitoes (Smith et al., 2012);
  - permanent immunity → S → E → I → S, because "children who clear infections are not immune to new infections" (Smith et al., 2005, abstract);
  - an outbreak from 122 cases in 7,780 → each region starting at its observed prevalence, so the curves show a move to a new level, not an epidemic peak;
  - β from XGBoost feature importances, which measure predictive usefulness, not effect size or direction → the calibrated exposure factors from the adjusted odds ratios;
  - recovery 1/20 days → 55–220 days of infection (Bretscher et al., 2011);
  - R₀ = β/γ (human side only) → the two-leg Ross–Macdonald R₀;
  - an arbitrary 40% cut → cuts computed from coverage;
  - sample counts → proportions per region.

*Decisions (the user agreed Claude's recommendations).*
1. Model: children S → E → I → S in the four spraying × roof groups, with gamma-distributed biting (α = 4.08) as in part A; mosquitoes S → E → I, with births equal to deaths. Levers act on both sides through the exposure factors (ε_IRS = 0.169, ε_roof = 0.254, as calibrated in part A). Each region is calibrated to its observed prevalence and started at that equilibrium.
2. Part B stays in the report beside it, as the answer that rests on the data alone.
3. "Curbed" is measured two ways: the time for prevalence to halve, and the time to fall below 1%. These are conventions, not taken from a source, and are labelled as such.
4. Curves for all 15 regions.
5. Combined scenario: spraying 90% with roofs at the national share (73.7%), plus the coverage-threshold chart (R꜀ = 1) over every combination.

*Human latent period (E → I), the one new parameter.* Our outcome is infection detected by microscopy, so E → I is the prepatent period: bite to positive thick smear. Roestenberg et al. (2012), full text read, report median prepatent periods of 9.0, 10.0, 11.2 and 11.0 days in four controlled-infection cohorts, ranges 7.0–14.5, defined as "time from exposure to positive thick smear". Central value 10 days, range 7–14.5. Caveat: the volunteers were malaria-naive adults, not Ugandan children. Other sources tried did not state it: the CDC life-cycle page gives no prepatent figure, and the PMC comparative table (PMC2912605) was blocked by a bot check.

*On the caution (calibrated R below entomological estimates), Claude's recommendation, awaiting the user's agreement.*
- Report the lever factor (1 − 0.971·S)(1 − 0.935·F) as its own result, because it rests on the odds ratios, not on the level of R₀.
- Draw the R꜀ = 1 coverage line both at each region's calibrated R₀ and at the published entomological values, median 115 and interquartile range 30–815 (Smith et al., 2007).
- Keep the curves and time to curb on the calibrated model, with ranges from the draws.
- State in `Methods` that the speeds are likely too fast if the true R₀ is higher.

Agreed by the user (2026-12-13).

**Compartmental model run (2026-12-13)** (`Code/19_sq3_transmission_seis.py`; outputs `Code/outputs/tables/sq3_seis_*`). Checks, all passed:
- calibration reproduces each regional prevalence (largest error 4 × 10⁻¹⁴ points);
- the regression on the model's expected positives returns the target log odds ratios exactly;
- quadrature: the 40-node gamma moments are exact (E[s²] = 1 + α), and R₀ differs from 120 nodes by at most 1.1 × 10⁻⁵ (relative);
- baseline curves stay at the observed prevalence in every region;
- 60-year simulations reach the analytic equilibria (Karamoja: 4.6460% with spraying, 16.5184% with roofs).

Calibrated exposure factors: ε_IRS = 0.1655 and ε_roof = 0.2506. With independent coverage S (spraying) and F (roofs), R꜀/R₀ = (1 − 0.9726·S)(1 − 0.9372·F).

Reproduction numbers, central (2.5th–97.5th percentile of 2,000 draws):

| Region | Observed % | R₀ no levers | R꜀ now | R꜀ spraying 90% | R꜀ roofs 73.7% | R꜀ combined | Combined ÷ now |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kampala | 0.20 | 16.74 (6.08–49.79) | 1.02 (1.00–1.10) | 0.13 (0.11–0.19) | 1.02 (1.00–1.10) | 0.13 (0.11–0.19) | 0.13 (0.11–0.19) |
| South Buganda | 0.56 | 15.51 (5.94–39.21) | 1.05 (1.02–1.14) | 0.14 (0.12–0.21) | 1.05 (1.02–1.14) | 0.14 (0.12–0.21) | 0.13 (0.11–0.20) |
| North Buganda | 8.80 | 19.20 (7.40–49.22) | 2.46 (1.47–4.86) | 0.31 (0.18–0.65) | 2.46 (1.47–4.86) | 0.31 (0.18–0.65) | 0.12 (0.11–0.18) |
| Busoga | 21.21 | 40.79 (13.25–105.58) | 8.14 (3.35–19.44) | 1.12 (0.47–2.71) | 8.14 (3.35–19.44) | 1.12 (0.47–2.71) | 0.14 (0.12–0.20) |
| Bukedi | 3.32 | 18.58 (10.02–41.88) | 1.97 (1.29–4.25) | 0.70 (0.46–1.46) | 1.85 (1.23–3.97) | 0.66 (0.44–1.38) | 0.34 (0.29–0.44) |
| Bugisu | 4.84 | 8.52 (4.59–17.30) | 1.92 (1.27–3.69) | 0.25 (0.16–0.54) | 1.92 (1.27–3.69) | 0.25 (0.16–0.54) | 0.13 (0.11–0.19) |
| Teso | 8.23 | 6.54 (3.48–11.94) | 2.89 (1.56–5.30) | 0.63 (0.34–1.11) | 1.15 (0.61–2.11) | 0.25 (0.13–0.46) | 0.09 (0.07–0.13) |
| Karamoja | 34.44 | 18.25 (5.97–32.36) | 16.86 (5.51–30.05) | 2.14 (0.69–3.93) | 5.55 (1.83–10.28) | 0.70 (0.22–1.36) | 0.04 (0.03–0.07) |
| Lango | 12.33 | 16.45 (6.93–37.74) | 5.18 (2.26–11.67) | 1.56 (0.71–3.39) | 2.25 (1.00–5.02) | 0.68 (0.31–1.46) | 0.13 (0.11–0.19) |
| Acholi | 12.30 | 5.20 (2.82–7.27) | 3.66 (2.00–5.14) | 0.56 (0.29–0.80) | 1.31 (0.70–1.87) | 0.20 (0.10–0.30) | 0.05 (0.04–0.09) |
| West Nile | 22.00 | 8.78 (3.87–12.76) | 7.24 (3.20–10.54) | 0.92 (0.39–1.44) | 2.67 (1.20–4.01) | 0.34 (0.14–0.55) | 0.05 (0.04–0.08) |
| Bunyoro | 9.18 | 12.82 (6.00–23.61) | 2.87 (1.74–4.71) | 0.36 (0.21–0.64) | 2.87 (1.74–4.71) | 0.36 (0.21–0.64) | 0.12 (0.11–0.18) |
| Tooro | 4.73 | 17.19 (6.87–37.56) | 1.62 (1.25–2.25) | 0.21 (0.15–0.34) | 1.62 (1.25–2.25) | 0.21 (0.15–0.34) | 0.13 (0.11–0.19) |
| Ankole | 2.58 | 13.20 (5.58–33.85) | 1.34 (1.07–2.49) | 0.17 (0.12–0.33) | 1.34 (1.07–2.49) | 0.17 (0.12–0.33) | 0.13 (0.11–0.18) |
| Kigezi | 0.27 | 15.91 (5.87–44.70) | 1.02 (1.00–1.15) | 0.13 (0.11–0.19) | 1.02 (1.00–1.15) | 0.13 (0.11–0.19) | 0.13 (0.11–0.19) |

Equilibrium prevalence (%), central (range):

| Region | Spraying 90% | Roofs 73.7% | Combined |
| --- | --- | --- | --- |
| Kampala | 0.00 (0.00–0.00) | 0.20 (0.03–1.37) | 0.00 (0.00–0.00) |
| South Buganda | 0.00 (0.00–0.00) | 0.56 (0.20–1.50) | 0.00 (0.00–0.00) |
| North Buganda | 0.00 (0.00–0.00) | 8.80 (4.02–18.16) | 0.00 (0.00–0.00) |
| Busoga | 0.28 (0.00–4.49) | 21.21 (13.30–32.70) | 0.28 (0.00–4.49) |
| Bukedi | 0.00 (0.00–1.23) | 2.95 (0.98–8.21) | 0.00 (0.00–0.97) |
| Bugisu | 0.00 (0.00–0.00) | 4.84 (1.89–13.04) | 0.00 (0.00–0.00) |
| Teso | 0.00 (0.00–0.43) | 0.67 (0.00–4.58) | 0.00 (0.00–0.00) |
| Karamoja | 4.65 (0.00–12.16) | 16.52 (5.12–25.91) | 0.00 (0.00–1.01) |
| Lango | 2.02 (0.00–7.18) | 4.24 (0.00–10.48) | 0.00 (0.00–0.96) |
| Acholi | 0.00 (0.00–0.00) | 1.66 (0.00–4.27) | 0.00 (0.00–0.00) |
| West Nile | 0.00 (0.00–1.84) | 8.15 (1.49–12.66) | 0.00 (0.00–0.00) |
| Bunyoro | 0.00 (0.00–0.00) | 9.18 (5.74–14.35) | 0.00 (0.00–0.00) |
| Tooro | 0.00 (0.00–0.00) | 4.73 (2.57–8.51) | 0.00 (0.00–0.00) |
| Ankole | 0.00 (0.00–0.00) | 2.58 (0.60–9.89) | 0.00 (0.00–0.00) |
| Kigezi | 0.00 (0.00–0.00) | 0.27 (0.04–1.96) | 0.00 (0.00–0.00) |

Spraying coverage at which R꜀ = 1, with roofs raised to 73.7% where below it. The first column uses the calibrated R₀; the others use the published entomological R₀ values of Smith et al. (2007), applied to the region's current mix of children:

| Region | Calibrated R₀ | R₀ = 30 (lower quartile) | R₀ = 115 (median) | R₀ = 815 (upper quartile) |
| --- | --- | --- | --- | --- |
| Kampala | 6.3% | 49.0% | 88.8% | not reachable |
| South Buganda | 8.2% | 54.0% | 90.2% | not reachable |
| North Buganda | 60.9% | 76.0% | 95.8% | not reachable |
| Busoga | 91.3% | 87.3% | 98.6% | not reachable |
| Bukedi | 83.3% | 90.8% | 99.9% | not reachable |
| Bugisu | 52.9% | 88.5% | 99.0% | not reachable |
| Teso | 51.9% | 91.7% | 99.9% | not reachable |
| Karamoja | 84.6% | 91.7% | 99.9% | not reachable |
| Lango | 84.0% | 92.4% | 99.9% | not reachable |
| Acholi | 38.3% | 91.7% | 99.9% | not reachable |
| West Nile | 64.9% | 91.7% | 99.9% | not reachable |
| Bunyoro | 67.1% | 87.6% | 98.8% | not reachable |
| Tooro | 41.0% | 67.4% | 93.6% | not reachable |
| Ankole | 26.5% | 69.2% | 94.1% | not reachable |
| Kigezi | 4.0% | 50.4% | 89.1% | not reachable |

With every child sprayed and under a finished roof, R꜀ = R₀ × 0.00172. That is below 1 for R₀ up to 582, so at R₀ = 815 it is not reachable with these two levers alone.

Time to curb, combined scenario: days for prevalence to halve, and to fall below 1%. Central parameters; range over 100 draws simulated for 5 years. "Not reached" counts draws in which prevalence was still above 1% after 5 years.

| Region | Halve: central | Halve: range | Below 1%: central | Below 1%: range | Below 1%: not reached in 5 years |
| --- | --- | --- | --- | --- | --- |
| Kampala | 90 | 55–168 | already below | 0–40 | 0 of 100 |
| South Buganda | 90 | 55–168 | already below | 0–65 | 0 of 100 |
| North Buganda | 90 | 55–165 | 265 | 137–644 | 1 of 100 |
| Busoga | 95 | 55–173 | 595 | 245–1196 | 21 of 100 |
| Bukedi | 125 | 70–225 | 210 | 20–682 | 3 of 100 |
| Bugisu | 90 | 55–168 | 195 | 80–448 | 0 of 100 |
| Teso | 90 | 55–163 | 245 | 120–525 | 0 of 100 |
| Karamoja | 85 | 50–158 | 455 | 217–922 | 4 of 100 |
| Lango | 95 | 55–183 | 355 | 160–1144 | 6 of 100 |
| Acholi | 85 | 50–160 | 280 | 152–540 | 0 of 100 |
| West Nile | 85 | 50–158 | 350 | 185–660 | 0 of 100 |
| Bunyoro | 90 | 55–165 | 270 | 152–535 | 0 of 100 |
| Tooro | 90 | 55–168 | 190 | 97–390 | 0 of 100 |
| Ankole | 90 | 55–165 | 120 | 0–389 | 0 of 100 |
| Kigezi | 90 | 55–168 | already below | 0–83 | 0 of 100 |

Observations, before any decision about reporting:
- The time to halve is close to the same in every region (central 85–125 days). Once transmission is cut, prevalence falls at the rate infections clear, so the infection duration (55–220 days, Bretscher et al., 2011) sets the speed more than the region does.
- Kampala's R₀ with no levers (16.7) is far above its R꜀ now (1.02), because 99.9% of its children are under finished roofs. The model attributes Kampala's low prevalence mainly to roofs. Its R₀ is a counterfactual well outside the observed data.
- At baseline the model puts 27.8% of Karamoja's mosquitoes in the infectious compartment. Only the children's side is calibrated to data; the mosquito levels follow from the literature parameters (a, c, g, v), and the survey has no mosquito measure to check them against.
- Spraying at 90% drives R꜀ below 1 at central values in every region except Karamoja (2.14), Lango (1.56) and Busoga (1.12). Roofs at 73.7% alone leave R꜀ above 1 at central values in every region. Combined, R꜀ is below 1 at central values everywhere except Busoga (1.12).

**How the model departs from the SIR model of the Kujenga course** (the course page *How to use this material*, in `Attachments/`, lists four SIR assumptions; `Methods` points here).

| | Course SIR model | Our model | Why |
| --- | --- | --- | --- |
| Hosts | People only, S → I → R | Children S → E → I → S and mosquitoes S → E → I | Malaria passes only through mosquitoes; the Ross–Macdonald structure (Smith et al., 2012). |
| Immunity | Recovered people are immune for good | None: children who clear an infection return to S | "Children who clear infections are not immune to new infections" (Smith et al., 2005). |
| Latent stage | None (SEIR is the course's optional chapter) | Children: prepatent period, 10 days. Mosquitoes: 10 days | Microscopy detects infection only after the prepatent period (Roestenberg et al., 2012); the parasite develops in the mosquito before it can be passed on (Mandal et al., 2011). |
| Mixing | Homogeneous: everyone equally likely to meet everyone | Four exposure groups by spraying and roof, and a gamma-distributed biting weight per child (α = 4.1) | Spraying and roofs change exposure (sub-question 1); 20% of people receive 80% of infections (Smith et al., 2005). |
| Rates | Infection and recovery constant | Force of infection changes with infectious mosquitoes; recovery slows with repeated infection | Superinfection (Macdonald–Dietz; Smith et al., 2012, Box 6). |
| Population | Closed: no births, deaths or migration | Children closed; mosquitoes born and dying at the same rate | Mosquitoes live about 10 days (Smith & McKenzie, 2004), so their turnover cannot be left out. |
| Starting point | An outbreak, 0.01% infected | Each region at its observed prevalence | Malaria here is endemic; the question is how it moves from today's level. |
| Threshold | Outbreak if R₀ = β/γ > 1 | Transmission sustained if R꜀ > 1, with R counting both legs, child to mosquito and back | Smith et al. (2012). |

![Figure A3](Code/outputs/figures/figA3_sq3_all_regions.png)

<small><b>Figure A3.</b> Children infected over 36 months in every region under spraying at 90% (dashed), finished roofs raised to 73.7% where below it (dotted) and both together (solid), against today's level (grey). Each panel has its own vertical scale. Where a lever changes nothing in a region, its line lies under another. Central parameter values; `Code/20b_figA3_sq3_all_regions.py`.</small>

![Figure A4](Code/outputs/figures/figA4_sq3_phase_plane.png)

<small><b>Figure A4.</b> Phase plane for Karamoja: children infected against mosquitoes infectious, under spraying at 90%, finished roofs raised to 73.7%, and both. In each panel the grey pair of curves is the current nullclines, where the share of children infected (solid) or of mosquitoes infectious (dashed) stops changing, crossing at today's level (open circle). The coloured pair is the same under the scenario named above the panel. The black line is the path the model takes over 15 years, ending at the filled circle: 4.6% of children with spraying, 16.5% with roofs, and zero with both, where the coloured nullclines cross only at the origin. The mosquitoes' nullcline is drawn for the steady-state spread of infection across children, so the path crosses it only approximately. Central parameter values; `Code/19b_sq3_nullclines.py`, `Code/22_figA4_sq3_phase_plane.py`.</small>

## Analysis Log

*A numbered row per step taken, added as the work happens. What was done, what it changed, and where the output is. Superseded decisions stay, marked as such — a reader cannot judge a choice without seeing the alternatives.*

| # | What was done | Output |
| --- | --- | --- |
| 1 | Step 1, describing pass. Built the environment from `uv.lock` and added `geopandas` 1.2.0 (with `pyogrio`, `shapely`, `pyproj`) to read the shapefiles. Checksummed every file in `Attachments/` and described all of them without drawing conclusions. Found that the DHS files are the 2018–19 Uganda MIS rather than the UDHS. The DHS Program site blocks scripted access, so its dataset page and survey report could not be checked. Nothing excluded yet. | `Code/01_describe_sources.py`; `Code/outputs/01_describe/` |
| 2 | Step 1 scope decision on survey round: the user chose the 2018–19 UMIS only, over the 2024–25 round and over pooling rounds. No file is affected, since all supplied data is from 2018–19. Recorded in `Data Summary` → Provenance. | `Appendix.md` |
| 3 | The user supplied the Earth Engine code as pasted text (`Attachments/Earth_Engine_Script_code.txt`). Read it and identified the commented-out version as the one that produced `Uganda_Malaria_Env_Full.csv`. That gives the products (CHIRPS daily; MODIS MOD11A1 daytime LST), units (mm/day; °C), the two-month window and point extraction, and the reason for the 727 missing values. Replaced the "unknown" entries in `Data Summary`. No data changed. | `Appendix.md` |
| 4 | The user decided the spatial unit is region (no district shapefile) and gave the shapefile's download date. The user reported that the environmental CSV is the renamed `-new` export. That conflicts with its columns, so it was raised with them rather than recorded. The user proposed the PR and HR variable lists and the PR→HR→GE merge. Before building, raised with the user: the swapped labels on `hml32`/`hml35` and `hml19`/`hml20`, which test is the outcome, and the handling of IRS "don't know" and the (0, 0) coordinates. | `Appendix.md` |
| 5 | The user confirmed `hml32` (microscopy) as the outcome and `hml19` as the net variable. They attached `Uganda_Malaria_Env_Full-new.csv`, which is identical in content to the older CSV (a re-saved copy) and becomes the export of record. Its columns show it came from the commented-out extraction code. Built merge 1, PR tested children → HR: 45,767 → 7,780 rows (37,980 not tested, 7 with unusable microscopy), all matched to a household, no missing values. Found 155 children whose `hv105` = 5 disagrees with their age in months. Accepted as-is, and recorded. | `Code/02_merge_pr_hr.py`; `Code/outputs/data/01_pr_hr.*` |
| 6 | The user decided to drop `hv105` and to set IRS "don't know" to missing; rebuilt merge 1. Before → after: 18 → 17 columns; `hv253` = 8 for 41 children → missing (no missing values → 41). Row count unchanged at 7,780. Built merge 2, adding GPS (`LATNUM`, `LONGNUM`, `ALT_GPS`, `ALT_DEM`, `SOURCE`) on `hv001` = `DHSCLUST`: all matched, 7,780 rows × 22 columns. Set (0, 0) coordinates to missing for 24 clusters (727 children), and 9999 altitudes for 49 (`ALT_GPS`) and 4 (`ALT_DEM`) clusters. Merge 3 (environmental CSV) on hold at the user's request. | `Code/02_merge_pr_hr.py`, `Code/03_merge_gps.py`; `Code/outputs/data/01_pr_hr.*`, `02_pr_hr_ge.*` |
| 7 | The user replaced `Uganda_Malaria_Env_Full-new.csv` with the nine-column export from the active GEE script (checksum `fad1d8f3…` → `1e9900d8…`). The two-column `-new` file no longer exists, and its "export of record" status is marked superseded. Described the new file: 7,780 rows, same children as the upload. Monthly rainfall totals, day/night LST, NDVI, EVI and SMAP soil moisture, with 2 km buffer means and single-month lags. All 9 columns are missing for exactly the 727 children in the 24 clusters at (0, 0). A rainfall construction check against the old file gives a median ratio of 1.000. Flagged that `precip_lag2` has a different meaning and unit in the two files. | `Code/01b_describe_env_new.py`; `Code/outputs/01_describe/describe_env_new.txt` |
| 8 | The user decided on: all nine environmental columns; dropping children without a location; the old export to trash; keeping the stray `.shp` copy; region shapefile publisher unknown. Built merge 3 (environmental columns, all matched, 7,780 × 31) and dropped the 727 children without coordinates or environmental values: 674 refugee-settlement, 53 unverified-location. Before → after: 7,780 → 7,053 children, 4,991 → 4,574 households, 340 → 316 clusters; outcome positives 883 → 784. Reduced the old export's description in `Data Summary` to a note. The move to trash was blocked: the Obsidian CLI is not enabled, and the file was not moved by shell. Made `01_describe_sources.py` and `01b_describe_env_new.py` skip the old file once it is gone. Re-ran merges 1–3 in order. | `Code/04_merge_env.py`; `Code/outputs/data/analysis.*` |
| 9 | Explained to the user what the 727 dropped children were and how survey weights bear on each stage of their plan. Checked that `hv021` (PSU) equals `hv001` for every person, and the cluster weight range (0.08–15.50). The user then decided to: reverse the drop and keep all 7,780 children with a `has_location` flag; add the stratum `hv022`; use `ALT_DEM` for altitude and not carry `ALT_GPS`; leave missing values missing. Rebuilt merges 1–3. Before → after: analysis dataset 7,053 × 31 → 7,780 × 32 (4,574 → 4,991 households, 316 → 340 clusters, outcome positives 784 → 883). Merge 1 went 17 → 18 columns and merge 2 22 → 23. With `has_location` = 1, the only missing values are `hv253` (41). The earlier drop is kept in `Data Summary`, marked superseded. | `Code/02_merge_pr_hr.py`, `Code/04_merge_env.py`; `Code/outputs/data/analysis.*` |
| 10 | Step 1 closed by the user. With the variable set settled, removed from `Data Summary` the descriptions of PR and HR variables not in the analysis dataset, leaving a one-line list of their names. The descriptions of the selected variables were rewritten to match the analysis dataset. Never discussed and left as they are: no further variables from the brief were added. | `Appendix.md` |
| 11 | Step 2. Framed the research question from the user's plan: model comparison → feature ranking with adjusted odds ratios → regional prevalence → human–mosquito compartmental model with "what if" scenarios. Agreed with the user:<br>• forecasting dropped for scenarios;<br>• "influential" read as predictive;<br>• features exclude `hml35`, IDs, design variables, region and coordinates, and keep `hv025`;<br>• a human–mosquito model, not people-only;<br>• odds ratios from logistic regression as effect sizes;<br>• a factor enters the compartmental model only with a literature route and a significant odds ratio, with fewer than 4 allowed;<br>• the map shows observed prevalence beside the model result.<br>Added by Claude and flagged for confirmation: if the three models cannot be told apart, logistic regression is taken as best.<br>Literature, searched through Europe PMC because PubMed Central and Springer blocked scripted access:<br>• read in full text, in part: Ashaolu et al. (2025), Tusting et al. (2015);<br>• read as abstract only: Tusting et al. (2017), Le Menach et al. (2007), Parham & Michael (2010);<br>• read mostly in full by a fetch agent: Olasupo et al. (2026, preprint), Onimisi (2025, preprint).<br>Not opened and not cited: Jatta et al. on house design and mosquito entry; the Zambian thatch/metal-roof study; Mordecai et al. (2013).<br>All reference links checked to resolve. The research questions were written into the `Introduction` of `Report.md`, with the background placeholder first. Nothing was tested. | `Appendix.md` → Research Question, References; `Report.md` → Introduction |
| 12 | At the user's request, produced a one-page project summary PDF in the format they specified. Contents: title, name, introduction, research question, objectives, hypotheses, data summary table. Title chosen by the user: "Predicting Malaria in Children Under Five in Uganda and Simulating Regional Transmission". It is a working title only; `Report.md` keeps its placeholder until step 6. The four hypotheses were drafted by Claude for the summary and have not been agreed into `Research Question`. The objectives restate the agreed sub-questions, replacing the brief's "forecast malaria outbreaks". Added `reportlab` 5.1.0. Nothing was computed from the data. | `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf` |
| 13 | The user clarified that the intended design is logistic regression only, not a comparison of three models. Superseded in `Research Question`: sub-question 1 (logistic regression vs random forest vs XGBoost, with Claude's tie-break rule) and sub-question 2 (ranking within the best model). Both are replaced by one sub-question: which factors are most strongly associated with infection in a logistic regression, and how large each association is. The ranking measure is to be fixed in step 4 before fitting. Sub-questions renumbered 4 → 3. The main question now reads "most strongly associated with" in place of "best predict"; the old wording is kept, marked superseded. In `Report.md`, the `Introduction` was rewritten for one model and the list renumbered, with no note of the change. The summary PDF was regenerated with three specific objectives and three hypotheses. The working title still begins "Predicting". | `Appendix.md` → Research Question; `Report.md` → Introduction; `Code/outputs/summary/Project_Summary.pdf` |
| 14 | Summary PDF edited at the user's request. Specific objective 1 now reads "To identify factors most strongly associated with malaria infection…", without "child, household and environmental". The three hypotheses are now null/alternative pairs: (1) every adjusted odds ratio equals 1 vs at least one differs; (2) prevalence is equal in every region vs differs between at least two; (3) the modelled change under the scenarios is the same in every region vs differs. The pairs were drafted by Claude and are not yet in `Research Question`. | `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf` |
| 15 | At the user's request, "child, household and environmental factors" shortened to "factors" in the research question, hypothesis 1 and the introduction. The introduction's first sentence now reads "…a child's risk is linked to many factors". Applied to the summary PDF, and, so that the documents agree, to the main question and sub-question 1 in `Research Question` and sub-question 1 in the `Report.md` `Introduction`. The old wording is kept in `Research Question`, marked superseded. The factors considered are unchanged. Left as they are: the `Report.md` `Introduction` paragraph listing the child, household and surroundings characteristics, which describes the data rather than using the phrase; and the PDF's data-group labels (Child, Household, Environmental). A text check of the PDF confirms the phrase is gone. | `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf`; `Appendix.md`; `Report.md` |
| 16 | The user returned briefly to step 1 for a summary of what it covered; nothing in step 1 was changed. Back in step 2, the user adopted the three null/alternative hypothesis pairs into `Research Question`, worded as in the summary PDF. A note was added that hypothesis 3 concerns a deterministic model and is judged across parameter values, not tested with a p-value. | `Appendix.md` → Research Question → Hypotheses |
| 17 | Three changes by the user on 2026-12-07.<br>(1) Sub-question 3 dropped: the human–mosquito compartmental model and its "what if" scenarios. The user found Claude's four safeguards for relying on published parameters good, but chose to drop the sub-question. Superseded with it, and kept in `Research Question`: the model's design bullets, the entry rule, hypothesis 3, and the top-4 cut-off in sub-question 1. Main question before → after: "…which regions carry the highest prevalence and risk, and how might that risk change if those factors changed?" → "…and which regions have the highest malaria prevalence?".<br>(2) Step 1 scope changed: all 727 children without a location (674 refugee-settlement, 53 in unverified clusters 172 and 208) dropped from the whole analysis, "for clean work". This reverses the 2026-11-12 decision to keep them with a `has_location` flag; the history is kept in `Data Summary`. Rebuilt merges 1–3. Analysis dataset before → after: 7,780 × 32 → 7,053 × 31 (4,991 → 4,574 households, 340 → 316 clusters, 16 → 15 strata). Outcome positives 883 → 784. Remaining missing: `hv253` 41. Sub-question 2 now uses the same 7,053 children, so West Nile's prevalence covers host communities only.<br>(3) Summary PDF retitled "Risk Factors and Regional Prevalence of Malaria in Children Under Five in Uganda" (chosen by the user). Regenerated with two objectives and two hypotheses; still one page.<br>In `Report.md`, the `Introduction` lost its transmission-model text and third question, with no note of the change. | `Code/04_merge_env.py`; `Code/outputs/data/analysis.*`; `Appendix.md` → Data Summary, Research Question; `Report.md` → Introduction; `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf` |
| 18 | Housing categories, a step 1 cleaning decision raised during step 2. Claude set out three options and recommended A; the user chose A, with "other" set to missing. Added `floor_finished`, `wall_finished`, `roof_finished` (1 = finished, DHS 3x; 0 = natural or rudimentary, 1x–2x; missing = 96), keeping the original codes. Counts among the 7,053 children (0 / 1): floor 5,173 / 1,880; wall 4,876 / 2,173 with 4 missing; roof 2,632 / 4,421. Sub-question 1's feature list now uses the three grouped variables. Before → after: 31 → 34 columns; missing values `hv253` 41 → `hv253` 41 plus `wall_finished` 4. Flagged for step 4: the wealth index is built partly from these same housing materials. | `Code/04_merge_env.py`; `Code/outputs/data/analysis.*`; `Appendix.md` → Data Summary, Research Question |
| 19 | Step 2 closed by the user on 2026-12-07. At close: one main question, two sub-questions (factors by logistic regression; regional prevalence), two hypothesis pairs, the feature list, and the sample of 7,053 children. Left for step 4: how factors are ranked, how the overlap between wealth and housing is handled, and how regional prevalence uses the survey design. Nothing was tested during step 2. Separately, git was treating PDFs as text, which could corrupt them on checkout under `core.autocrlf`; a `.gitattributes` marking binary types was added as a template change and promoted to `main`. | `Appendix.md`; `.gitattributes` |
| 20 | Pushed `main` (`cd05c5b`, with the `.gitattributes` fix) and `uganda-malaria` to GitHub after the user chose the account. At the user's request, merged `main` into `uganda-malaria` (`f5fbe63`). This brought in a README course pointer and the contract rule "scan for missing-value codes before summarising". The user's uncommitted table alignment in `instructions.md` was set aside for the merge and restored. Applied the new rule retrospectively: scanned all 34 columns. One finding, already handled (`hv214` = 96 for 4 children, set to missing in `wall_finished`); no other sentinel or out-of-range value. Nothing changed. | `Code/01c_scan_missing_codes.py`; `Code/outputs/01_describe/missing_code_scan.txt` |
| 21 | Step 3 begun. Claude proposed charts for both sub-questions. For sub-question 1 the user agreed: Figure 1 (share positive by category of each child and household factor) and Figure 2 (cluster positivity against each environmental factor, with a binned line), both in `Results`; and Figure A1 (Spearman correlations among the 19 factors), in the appendix only. All three built in light and dark versions and checked by eye. Fixes made on inspection: label halos in Figure 1, where labels crossed the reference line; "−0.00" printed as "0.00" in Figure A1. The heatmap was relabelled Figure A1, not Figure 3, so that it does not take a number in the report's sequence. Nothing was tested; no model was fitted. | `Code/06_fig1_positivity_by_factor.py`, `07_fig2_positivity_by_environment.py`, `08_figA1_predictor_correlation.py`; `Code/outputs/figures/`, `Code/outputs/tables/`; `Report.md` → Results; `Appendix.md` → Analysis |
| 22 | Step 3, sub-question 2. The user asked for the map and the ranked chart (proposed as "Figures 4 and 5", renumbered 3 and 4 in the report because the heatmap went to the appendix as A1), and dropped the optional cluster map. Computed weighted regional prevalence: national 9.08%, regions 0.20% (Kampala) to 34.44% (Karamoja). Built Figure 3 (choropleth) and Figure 4 (ranked dots) in light and dark versions and checked them by eye. On inspection, map labels were moved to each region's pole of inaccessibility, after two had landed on region edges. No interval is drawn; the method is for step 4. The user will review all four report figures together. | `Code/09_regional_prevalence.py`, `10_fig3_region_map.py`, `11_fig4_region_ranked.py`; `Code/outputs/tables/regional_prevalence.csv`; `Report.md` → Results; `Appendix.md` → Analysis |
| 23 | The user restructured the sub-question 1 results under `#### Child and Household factors`: a lead-in, Figure 1 with a long reading-guide caption, and four descriptive paragraphs. Claude checked it. Every number matched `fig1_positivity_by_factor.csv`. Three errors were found and fixed at the user's request: "bricks" as finished (only burnt bricks with cement are); the 4 walls described as "not recorded" (recorded as "other"); "the logistic regression in the next section" (it will be reported in this section). Also applied at the user's request:<br>• grading wording neutralised ("showed the biggest differences", "fell sharply", "only");<br>• the reading guide moved from the Figure 1 caption into the lead-in, and the caption shortened to what is shown, with microscopy, unweighted, 784 positives and the DHS definition of "finished" restored;<br>• a blank line between image and caption;<br>• headings put in sentence case;<br>• a matching descriptive paragraph added after Figure 2, its numbers taken from `fig2_binned_positivity.csv`.<br>Not touched, and raised with the user: a broken phrase in the user's net sentence ("had a lower ely to test positive"). The descriptive paragraphs sit in step 3, earlier than the contract places result prose; this was raised and the user chose to keep them. | `Report.md` → Results |
| 24 | Asked whether to describe each plot fully or give only the takeaway, Claude recommended a middle course: a short reading guide where needed, then the two or three main patterns with numbers, worded descriptively, not causally. The user agreed. Condensed sub-question 1's results text:<br>• Figure 1: from a long guide plus four paragraphs to a short guide, one paragraph of main patterns and one of caveats. The 41/4 exclusions moved into the caption.<br>• Figure 2: from a long guide plus a panel-by-panel paragraph to a short guide and three patterns (altitude, temperature, no steady direction for rainfall or vegetation).<br>• The full group-by-group and tenth-by-tenth numbers moved to `Analysis` → Sub-question 1, so nothing was lost.<br>• The user's unfinished net sentence ("had a lower ely to test positive") was replaced in the rewrite.<br>• One claim was narrowed while rewriting: "largest differences … by housing materials" became "by roof material". Floor (9.7 points) and wall (7.8) differ less than age (11.3). | `Report.md` → Results; `Appendix.md` → Analysis |
| 25 | On Claude's recommendation, with the user's agreement:<br>• `Results` sub-headings renamed "Sub-question 1: factors associated with malaria infection" and "Sub-question 2: malaria prevalence by region", so that step 4's `Methods` can mirror them;<br>• a main-pattern paragraph added after Figure 4: highest Karamoja 34.4%, West Nile 22.0%, Busoga 21.2%; lowest Kampala 0.2%, Kigezi 0.3%, South Buganda 0.6%, resting on 1, 1 and 5 positive children; higher in the north-east, north-west and east, lower in the centre and south-west. Numbers from `regional_prevalence.csv`.<br>No further chart: the confidence intervals on Figure 4 and any chart of adjusted odds ratios belong to step 4. No document referred to the old heading names. | `Report.md` → Results |
| 26 | Step 3 closed by the user on 2026-12-10. At close, `Results` holds:<br>• sub-question 1: Figures 1 and 2, each with a reading guide, caption and main patterns, plus Appendix Figure A1 and the full descriptive tables;<br>• sub-question 2: Figures 3 and 4, with a reading guide, captions and main patterns.<br>Compared with the sample report's figures and captions: one change adopted (sub-question numbers in the headings); not copied: headline-style figure titles that state findings. Deferred to step 4: confidence intervals on Figure 4 and a chart of adjusted odds ratios. Nothing was tested. | `Report.md` → Results; `Appendix.md` → Analysis |
| 27 | Step 4 begun, sub-question 1. Claude proposed the method; the user reviewed it, added refinements (quasi-complete separation, linearity on the log-odds scale, VIF bands, events per parameter over all parameters) and agreed it. Choices: unweighted logistic regression with cluster-robust standard errors as the main model, a survey-weighted model as a check; Figure 5 (forest plot) in `Results` with the full table in the appendix; assumption checks in the appendix and interpretation left to step 5. Fitted on 7,049 children (784 positive, 316 clusters).<br>• By the pre-agreed rule, both rainfall factors entered as quartiles (spline p < 0.0001 and 0.0019), giving 27 parameters (29 events per parameter).<br>• No separation; highest VIF 5.36.<br>• Hypothesis 1: χ² = 481.6, df 27, p = 9.5 × 10⁻⁸⁵.<br>• Ranking led by age, wealth, IRS, roof, treated net.<br>• Weighted check: three terms change side of p = 0.05 (wealth richer, finished wall, NDVI).<br>Roof odds ratio re-derived from its coefficient (0.34). Nothing written into `Report.md` yet; results reported to the user first. | `Code/12_sq1_logistic.py`; `Code/outputs/tables/sq1_*`; `Appendix.md` → Analysis |
| 28 | The user agreed the write-up of sub-question 1, including one `Results` sentence on the weighted check.<br>• Wrote the `Methods` (two paragraphs) and `Results` (one paragraph, a reading guide and Figure 3) for sub-question 1.<br>• Built Figure 3, the forest plot, from the exported coefficients.<br>• Renumbered the regional figures 3 → 4 and 4 → 5 (scripts `10_fig4_region_map.py`, `11_fig5_region_ranked.py`; images regenerated; old images removed), so that figures are numbered in order of appearance.<br>• Corrected five hand-rounded values in the appendix table (listed under `Analysis`); three of them had also been quoted to the user in conversation (wall 1.91, roof 0.23–0.52, NDVI 1.04–1.90). | `Code/13_fig3_sq1_forest.py`; `Report.md` → Methods, Results; `Appendix.md` → Analysis |
| 29 | The user accepted the sub-question 1 write-up and Figure 3 as they are, with no table of odds ratios in the report, and asked for a `Data` sub-section. Following the shape of the sample report's `Methods`, added `### Data` at the top of `Methods` (two paragraphs). It covers: the survey; the microscopy outcome; 7,780 → 7,053 children and who the 727 excluded are; the results describing the non-refugee population; the satellite sources with the 2 km averaging; the survey's displacement of cluster locations (up to 2 km urban, 5 km rural, 10 km for 1% of rural, from `UGGE7IFL/GPS_Displacement_README.txt`); and no imputation, with the IRS "don't know" category and the 4 "other" walls.<br>Two claims were kept out because nothing opened supports them: "nationally representative", which would need the survey report (not opened; the DHS site blocks scripted access); and the survey's official fieldwork dates, replaced by "the interviews in the data took place in December 2018 and January 2019". The paragraph cites no source yet; references for the survey and the satellite products are for step 6. | `Report.md` → Methods |
| 30 | Step 4, sub-question 2. Claude proposed the method (domain estimation over the full design, linearised variances, logit-scale CIs, design-based F test, weighted-regression second route, no pairwise comparisons) and the user agreed it.<br>• Regional 95% CIs computed.<br>• Hypothesis 2: F = 15.50 on (14, 311), p = 2.0 × 10⁻²⁸.<br>• Second route: χ² = 177.9, p = 1.7 × 10⁻³⁰; regional estimates reproduced.<br>• A `statsmodels` warning about clustered covariance with `var_weights` was checked against a hand-computed sandwich; it matches exactly, so the sub-question 1 weighted check also stands.<br>• Figure 5 redrawn with the intervals.<br>• `Methods` → Sub-question 2 written (one paragraph). `Results` → Sub-question 2: the reading guide drops "neither figure shows how uncertain…"; the Figure 5 caption describes the intervals; the main-pattern paragraph gains each named region's 95% CI, the national figure 9.1% (7.4–11.0) and the hypothesis 2 test.<br>• One rounding slip was caught before reporting: the national lower limit is 7.445, written first as 7.5, corrected to 7.4. | `Code/14_sq2_regional_ci.py`, `Code/11_fig5_region_ranked.py`; `Code/outputs/tables/sq2_*`; `Report.md` → Methods, Results; `Appendix.md` → Analysis |
| 31 | Step 4 closed by the user on 2026-12-10. Design effects and the second-route test are kept in the appendix only, as checks that change no reported number. The three regions resting on 1–5 positives get no further `Results` text; their precision is a step 5 `Limitations` point. At close, both sub-questions have an agreed method, estimates with 95% intervals and n, a hypothesis test, a second route to the main numbers, and parallel `Methods` and `Results`. The user then asked to reinstate disease modelling using the top four predictors (age, wealth, IRS, roof). This would reopen step 2 for a sub-question 3 and change the step 2 entry rule after the results are known. Committed first as a clean saved state; the reinstatement is not yet agreed. | `Appendix.md` |
| 32 | Step 2 reopened to reinstate disease modelling. The user chose the two modifiable levers, IRS and roof material, over all four top predictors. The user asked that every decision be answered with its "why" from literature or policy, and that the write-up say the top four were wanted first and why two were used.<br>Sources found and checked:<br>• WHO guidelines for malaria, version of 10 September 2026: PDF downloaded and the IRS recommendation text extracted (pp. 7, 36, 63);<br>• WHO housing policy brief (2017): publication page read;<br>• Uganda Malaria Reduction and Elimination Strategic Plan 2021–2025, mid-term revision of 26 December 2023: PDF text extracted, IRS on p. 45, housing on pp. 14 and 45;<br>• Namuganga et al. (2021), Smith et al. (2012), Griffin et al. (2010): abstracts via Europe PMC;<br>• Tusting et al. (2013): abstract only; it is not cited for how wealth acts, since the abstract does not say.<br>All links checked to resolve.<br>Written:<br>• `Research Question`: a reinstatement bullet with the why and sources; a new main question; sub-question 3; hypothesis 3, marked as added after results.<br>• `Report.md` → `Introduction`: a framing paragraph and sub-question 3.<br>Raised with the user: the contract forbids defending roads not taken in the report, so the "why two of four" goes in as the reason for a method choice in `Methods`. Also suggested making the "why from literature" rule a FRAMEWORK change. Nothing was modelled. | `Appendix.md` → Research Question, References; `Report.md` → Introduction |
| 33 | The user agreed:<br>• the "why two of four" goes into `Methods` as the reason for the choice;<br>• the evidence rule becomes a contract rule, with clinical relevance added as a ground;<br>• the question wording is right and nothing is missing from the framing;<br>• the summary PDF is updated.<br>Contract: rule added to `instructions.md`. Your uncommitted table alignment stayed out of the commit, which staged only the new hunk. Committed as `6049efa`, cherry-picked to `main` as `ff10ba8`; both branches pushed and confirmed on GitHub.<br>Applied retrospectively:<br>• clinical relevance added to the two-lever decision: of 610,000 malaria deaths in 2024, 95% were in the WHO African Region, most among children under five (WHO news release, 4 December 2025, read). A "75%" figure from a search summary was not used, since no opened source contained it;<br>• an audit table of earlier decisions added under `Analysis`. The microscopy outcome is now sourced (WHO guidelines 2026, p. 168, HRP2 persistence); four gaps are listed.<br>Summary PDF regenerated with sub-question 3, a third objective and hypothesis 3; still one page; title unchanged. Step 2 closed. | `instructions.md` (contract commit); `Appendix.md`; `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf` |
| 34 | The user downloaded the survey report (DHS MIS34). Moved from Downloads to `Attachments/literature/UMIS_2018-19_report_MIS34.pdf`, git-ignored, SHA-256 `7e7cea59…`. Text extracted and the cited passages read: recommended citation (p. 4); representative at national and regional levels (p. 23); fieldwork months by region (p. 138); RDT type SD BIOLINE Malaria Ag P.f. (HRP-II) (p. 29); wealth index from principal component analysis of assets and housing characteristics (p. 35).<br>• Three audit gaps closed: region design, wealth quintiles, RDT type.<br>• `Data Summary` provenance and RDT note updated.<br>• The report's `Methods` → `Data` now gives the why for the survey's regional design and for microscopy over the RDT, with two citations and the report's first `References` entries.<br>The DHS link could not be checked by script: the DHS site refuses scripted requests, and a further attempt was blocked by the permission system and not pursued. It is marked as unchecked, for the user to confirm. Step 3 for sub-question 3 begun. | `Attachments/literature/` (not committed); `Appendix.md`; `Report.md` → Methods, References |
| 35 | Step 3, sub-question 3. Claude proposed Figures 6 and 7, with the why for each and for measuring coverage over children; the user agreed. Built both (light and dark) and checked them by eye.<br>• `Results` gained a sub-question 3 section: reading guides, captions and main-pattern paragraphs. Every number comes from `sq3_region_levers.csv` and `sq3_irs_roof_groups.csv`.<br>• Coverage across regions: spraying 12.2%, finished roofs 73.7%. Unweighted positivity in the four groups ranges from 24.3% (neither lever) to 3.2% (both).<br>• Flagged for step 4: North Buganda has no sprayed child in the sample, and Bunyoro and Ankole 2 and 1. | `Code/15_fig6_sq3_levers_by_region.py`, `Code/15b_fig7_sq3_irs_roof_groups.py`; `Code/outputs/tables/sq3_*`; `Code/outputs/figures/fig6_*`, `fig7_*`; `Report.md` → Results; `Appendix.md` → Analysis |
| 36 | The user kept Figures 6 and 7, declined a separate map of the levers, and confirmed the DHS report link opens; the reference now says so. The user asked about compartmental curves and R₀. Claude explained they are model outputs for step 4, with two cautions: R₀ is calibrated rather than measured, and the curves have no seasonality. The user agreed to add both to the sub-question 3 plan for step 4. Compared with the sample's figures and captions: same shape, no change needed. Step 3 for sub-question 3 closed. | `Appendix.md` → Analysis, References |
| 37 | Step 4, sub-question 3. Claude read the model sources (Smith et al. 2012, full text, with its equations read from the formula images; Smith & McKenzie 2004; Mandal et al. 2011; Brady et al. 2016) and searched the Uganda plan for coverage targets. The WHO IRS manual PDF returns 403 to scripted requests; the user sent screenshots of its landing page and of the Global vector control response page, which contain no coverage figure. The user downloaded Bretscher et al. (2011), moved to `Attachments/literature/Bretscher_2011.pdf` (git-ignored) and read in full; it gives the recovery rate range. The user agreed the method:<br>• four groups per region, with the adjusted odds ratios as exposure factors;<br>• protection on both sides of the cycle, with child side only as the lower bound;<br>• the same spraying level in every region, 90%, from the plan;<br>• roofs raised to the national 73.7% where below it;<br>• a combined scenario.<br>Recorded under `Analysis` with sources, parameters and assumptions. The model ran and passed its checks. Under every scenario that includes spraying it sends prevalence to zero in nearly every region and draw, because calibrating a model without superinfection, immunity or uneven biting to these prevalences puts R꜀ close to 1. Under the contract, Claude stopped and reported this rather than switching method. Nothing written to `Report.md`. Also corrected: the file column of rows 30 and 35 had been appended to row 36 in an earlier edit; restored. | `Code/17_sq3_transmission_model.py`; `Code/outputs/tables/sq3_model_*`; `Attachments/literature/` (not committed); `Appendix.md` → Analysis, Analysis Log |
| 38 | The user chose option 1, superinfection (Macdonald–Dietz). Before running it, Claude read the model from Smith et al. (2012, Box 6) and checked its effect on calibration. It lowers the calibrated R, so Claude's advice that it would raise R was wrong; not run. Claude read Smith et al. (2007) in full: R₀ estimated from entomological inoculation rate and prevalence ranges from near 1 to more than 3,000 across 121 African populations (median 115), and uneven biting raises R₀ by 1 + α. The source of α, Smith et al. (2005, *Nature*), did not download. Reported to the user with revised options; nothing modelled. | `Appendix.md` → Analysis |
| 39 | The user agreed option C: part B with no mosquito feedback as the answer the data support; part A, transmission with uneven biting (α = 4.08, derived from the abstract of Smith et al. 2005, read from the user's screenshot) and superinfection, with exposure factors calibrated to the adjusted odds ratios; part B replaces child side only as the lower bound. Recorded under `Analysis`, with six model sources added to `References` (DOIs checked to resolve). `17_sq3_transmission_model.py` marked superseded. Ran `18_sq3_scenarios.py`: all checks passed. Part B gives graded reductions; part A sends most regions to zero under spraying, as the first run did, at all three α. Reported to the user before anything enters `Report.md`. | `Code/17_sq3_transmission_model.py`, `Code/18_sq3_scenarios.py`; `Code/outputs/tables/sq3_scen_*`; `Appendix.md` → Analysis, Analysis Log, References |
| 40 | The user chose to report part B only. `Report.md`: the `Introduction`'s third framing paragraph and sub-question 3 reworded to drop the transmission model; `Methods` → Sub-question 3 written (the why for two of the four factors, with sources; the method; the scenarios with their why; the ranges; two limits); `Results` → Sub-question 3 gains one paragraph of scenario results, and two sentences that referred to "the model" now say "the scenarios"; three references added (Ministry of Health Uganda 2023, Tusting et al. 2013, WHO 2025), all copied from the verified entries here. Every number comes from `sq3_scen_results.csv`. The draft said "ten regions" for the roof scenario; checked against the output, it is nine (Bukedi, at 71.7%, is below 73.7% and changes), so nine is written. Not yet updated, raised with the user: the summary PDF (`05_project_summary_pdf.py`) still describes a human–mosquito model in objective 3. | `Report.md` → Introduction, Methods, Results, References; `Appendix.md` → Research Question, Analysis |
| 41 | The user asked to bring back disease modelling in the form of their notebook (cells 99–110), reversing part of row 40's decision. Claude reviewed the notebook's SEIR section, proposed a host–vector S → E → I → S / S → E → I model calibrated per region, and listed eight changes with reasons. The user agreed all five decisions. Human prepatent period sourced from Roestenberg et al. (2012), full text read; CDC page and PMC table tried without result. Claude's recommendation on handling the low calibrated R is recorded and awaits the user. `Report.md` not yet changed; the sub-question 3 framing will be restored once the method is final. | `Attachments/Ekiru_Ernest_Ochepa_Uganda_Final_Project.ipynb` (read); `Appendix.md` → Analysis, References |
| 42 | The user agreed the recommendation on the low calibrated R. Built and ran `19_sq3_transmission_seis.py`: children S → E → I → S, mosquitoes S → E → I, gamma biting, superinfection recovery, exposure factors calibrated to the adjusted odds ratios; 2,000 draws; curves for all 15 regions and four scenarios over 15 years; thresholds at the calibrated and published R₀; timings over 100 draws simulated for 5 years (shortened from 200 draws over 15 years because each simulation takes about 2 seconds; draws not curbed in 5 years are counted, not dropped). All checks passed. Results recorded under `Analysis`; reported to the user before anything enters `Report.md`. | `Code/19_sq3_transmission_seis.py`; `Code/outputs/tables/sq3_seis_*`; `Appendix.md` → Analysis |
| 43 | At the user's request, built Figures 8, 9 and 10 for the compartmental model, and Appendix Figure A2 (all 15 regions), in light and dark. Each reads only exported tables; the phase-plane nullclines come from `19b_sq3_nullclines.py`, which recalibrates at central values and asserts that it reproduces the model run's R꜀ for every region and scenario. Fixes on inspection: "R₀" rendered as a missing glyph in Arial and was set as math text; Figure 9's right-panel legend covered two points and was moved. Figures 8–10 placed in `Results` with captions, after the part B paragraph; no results prose or `Methods` yet, and the `Introduction` still describes sub-question 3 without the transmission model, pending the user's review. The user raised concern that the report may be getting long. | `Code/19b_sq3_nullclines.py`, `20_fig8_sq3_compartments.py`, `20b_figA2_sq3_all_regions.py`, `21_fig9_sq3_reproduction.py`, `22_fig10_sq3_phase_plane.py`; `Code/outputs/figures/`; `Report.md` → Results; `Appendix.md` → Analysis |
| 44 | At the user's request, to keep the report short, moved the four-group chart (Figure 7) and the Karamoja phase plane (Figure 10) to this appendix. Renumbered so figures run in order of appearance: report Figures 8 → 7 and 9 → 8; appendix Figures A2 (four groups, placed under the step 3 workings), A3 (all regions, was A2) and A4 (phase plane). Scripts and images renamed to match (`15b_figA2_…` via `git mv`, `20_fig7_…`, `20b_figA3_…`, `21_fig8_…`, `22_figA4_…`); images regenerated; old images removed. In `Report.md`, the four-group numbers now follow one sentence pointing to Figure A2, and Figure 7's caption points to Figure A3. Historical log rows keep the numbers they had. | `Code/`; `Code/outputs/figures/`; `Report.md` → Results; `Appendix.md` → Analysis, Code Summary |
| 45 | Wrote sub-question 3 for the transmission model, with the user's agreement to proceed. `Report.md`:<br>• `Introduction`: the third framing paragraph describes both approaches, and sub-question 3 now adds "how quickly" and whether transmission falls below the level at which it sustains itself;<br>• `Methods` → Sub-question 3: three paragraphs after part B, with the compartments, the two sets of equations as flows, the force of infection and recovery explained in words, R꜀ and its threshold, the lever factor (1 − 0.973 S)(1 − 0.937 F), uneven biting, calibration, parameters with sources, the two timing thresholds labelled as our choice, ranges, and the limits beside the model (R set by prevalence alone, against a published median R₀ of 115);<br>• `Results`: a reading guide for Figures 7 and 8 and two paragraphs (R꜀ now and under each scenario; speed of decline and spraying needed), every number from `sq3_seis_results.csv`, `sq3_seis_threshold.csv` and `sq3_seis_timing.csv`;<br>• `References`: seven sources added from the verified entries here.<br>Appendix: the course SIR assumptions compared with the model's. Two figures Claude gave the user earlier in conversation were wrong: full coverage of both levers cuts R to 0.17% of R₀ (said as 0.4%); and "50–225 days" is the spread of per-region percentile ranges, now worded so. | `Report.md` → Introduction, Methods, Results, References; `Appendix.md` → Research Question, Analysis |
| 46 | At the user's request, a compartment diagram placed in `Methods` → Sub-question 3 before the equations ("a visual mostly, then the equations below it"). First draft redrawn after inspection: the two links crossed and ran behind the levers box, and a label overlapped an arrowhead. The mosquito row now runs right to left, so both links are vertical and do not cross. Subscripts that Arial lacks are set as math text. Because `Methods` precedes `Results`, the diagram is Figure 1 and report Figures 1–8 became 2–9. Done in one scripted pass with a fixed mapping: scripts renamed (`git mv` where tracked), names and docstrings updated, every report reference and image path updated, current appendix references updated (log rows untouched), the three historical step 3 headings corrected by hand, images and the two figure tables regenerated under the new names, old files removed. Appendix figures A1–A4 unchanged. | `Code/` (scripts 06, 07, 10, 11, 13, 15, 20, 21, 23); `Code/outputs/figures/`, `Code/outputs/tables/`; `Report.md`; `Appendix.md` |
| 47 | Committed the sub-question 3 work at the user's request. Staged by name: `Report.md`, `Appendix.md`, the analysis scripts (renames included) and their figures and tables. Left out: `instructions.md` (the user's uncommitted edit), `.obsidian/` settings, the user's renamed summary PDF copy, and, by the user's decision, the two new attachments. The notebook `Ekiru_Ernest_Ochepa_Uganda_Final_Project.ipynb` was saved with outputs that print rows of the DHS child data, which the DHS Program does not allow to be redistributed. The Kujenga course page is the course's own material. Both stay on disk, untracked. An empty stdout file from the model run was deleted. | git |
| 48 | The user found that two of our commits were on `main` (`cd05c5b`, `.gitattributes`; `ff10ba8`, the "answer the why" contract rule), promoted there under the contract's section "Promoting template changes to `main`". The user said `main` is not ours to change and asked for both to be reverted. Reverted with two new commits, no history rewritten (`538774f`, `f7ab6a7`), made in a temporary worktree so the user's uncommitted edits were untouched, and pushed: GitHub `main` is now file-for-file identical to the maintainer's `c5fbb41`. Both changes remain on `uganda-malaria`. Raised with the user: the contract still instructs promotion to `main`, and merging `main` into this branch later would bring the reverts in and remove both changes here. | git |
| 49 | The user asked to settle the two points raised after the revert, taken as a FRAMEWORK change. In `instructions.md`, the section "Promoting template changes to `main`" is replaced by "Template changes stay on the project branch": never commit or push to `main`; template changes go on the project branch only, in their own commits, and are raised with the maintainer through the user if useful; `main` is not merged into the project branch, because the 2026-12-13 reverts would remove the "why" rule and `.gitattributes` here. The "Changing This Contract" bullet no longer speaks of promotion. Committed alone as `18e4b7c` on `uganda-malaria`, staging only this change, so the user's uncommitted table alignment stays out. Applied retrospectively: nothing else in the analysis depended on promotion. | `instructions.md` (contract commit) |
| 50 | Answered hypothesis 3 with the user's agreement. `Methods` → Sub-question 3, part B: one sentence on how regional differences are judged (non-overlapping ranges; no p-value). `Results`: one sentence: in every scenario some regions' changes differ by more than their range; with both levers 55 of 105 pairs do not overlap; Karamoja (26.9 points, 19.9–34.1) overlaps only West Nile; Kampala 0.1 points (0.02–1.1). First draft said the change "differed between regions by more than its range in every scenario", which could be read as every pair; reworded before reporting. Counts for all three scenarios under `Analysis`. | `Report.md` → Methods, Results; `Appendix.md` → Analysis |
| 51 | Stop-spraying check, agreed earlier. Read Namuganga et al. (2021) in full: the stopping sites are in Kole, Kwania and Oyam (Lango), so the comparison is with Lango only, on the paper's own window (months 10–31; IRR 5.24, 3.67–7.50). Built `24_sq3_stop_spraying.py`: spraying removed at month 0; ratio of new infections among uninfected children, months 10–31, to the level before; 100 draws. Lango 1.61 (1.16–2.39), lower than observed with non-overlapping ranges; Bukedi 3.72 and Teso 1.73 as projections. `Report.md`: a `Methods` paragraph on the comparison and its looseness, one `Results` paragraph, and Namuganga et al. (2021) added to `References`. | `Code/24_sq3_stop_spraying.py`; `Code/outputs/tables/sq3_stop_*`; `Report.md` → Methods, Results, References; `Appendix.md` → Analysis |
| 52 | The user chose to leave sub-question 3's `Methods` as it is (the parameter paragraph stays) and asked for the summary PDF to be updated. Specific objective 3 now reads: "To estimate how prevalence in each region would change, how quickly, and whether the reproduction number would fall below 1 if more homes were sprayed or had finished roofs." Two longer versions naming the method pushed the last table row onto a second page, so the method was left to the overall objective ("simulate"). Still one page; title, question, other objectives and hypotheses unchanged. The user's renamed copy `Project_Summary-Ernest_Ekiru_Ochepa.pdf` was not touched. | `Code/05_project_summary_pdf.py`; `Code/outputs/summary/Project_Summary.pdf` |
| 53 | Step 4 closed by the user on 2026-12-15, after the comparison with the sample's `Methods` and `Results`. That comparison found the same shape (equations with terms explained, the model's defect beside it in `Methods`, estimates with ranges), plus two differences: the sample's result paragraphs open with the finding in plain words, and sub-question 3 here is much longer than any sample section. At close, all three sub-questions have:<br>• an agreed method, with the reason for each choice;<br>• estimates with intervals or ranges;<br>• parallel `Methods` and `Results`;<br>• a second route for the key numbers;<br>• hypotheses 1–3 answered.<br>Left undone at close, by the user's decision to close:<br>• the uneven-biting sensitivity (α = 1, 2) was run for part A (`18`) but not for the final compartmental model (`19`), so how its results depend on α is untested (a gap, possibly for `Limitations`);<br>• plain-language leads on the sub-question 3 result paragraphs were not added.<br>Commit and push pending the user's go-ahead. | `Appendix.md` |
| 54 | The user committed the latest work as `3b6fdfd` and asked Claude to check it before pushing. It had swept in the notebook with DHS row previews, the Kujenga course page with about 40 asset files, and `.obsidian/` settings, all of which had been kept out of Git by the user's decision of 2026-12-13. It also mixed the user's `instructions.md` alignment with analysis content. Not pushed. At the user's request, undone with `git reset --soft` (all files kept on disk) and re-committed in two parts: the `instructions.md` alignment alone (`5b607d9`), then the analysis files. The notebook, course page, `.obsidian/` and the user's renamed summary PDF copy stay untracked. | git |
| 55 | Step 5 begun. Claude proposed a five-theme `Discussion` (housing and spraying; poverty and where malaria is; what the transmission model adds in practical terms; how far to trust the model; environment) and five `Limitations` not already in `Methods`. The user agreed both, asked for programme implications but not recommendations, and asked for the notebook to be ignored by Git (`.gitignore`, committed alone as `7247c48`). Written:<br>• `Discussion`: five paragraphs. Every number is from `Results`. Sources were already read: Uganda plan p. 63, quoted after checking the full passage; Namuganga et al. (2021); Smith et al. (2007); Tusting et al. (2017), abstract only, for what its abstract states, and added to the report's `References`.<br>• `Limitations`: five paragraphs, with no count stated and no caveat repeated from `Methods` (refugees and the model's own limits are referred back).<br>Noted in the text: the two checks on the model point in opposite directions (low calibrated R against an understated resurgence). Two slips were caught on checking: "about three months" became "three to four months" (85–125 days), and "41 households" became "the households of 41 children". | `Report.md` → Discussion, Limitations, References; `.gitignore` |
| 56 | Step 5 closed by the user on 2026-12-15. The open points were left as written: paragraph 4 keeps its coverage ranges; the Karamoja passage stays; `.gitignore` covers the notebook only. Compared with the sample's `Discussion`: same shape (main finding first, interpretation against the literature, a closing statement of what can and cannot be said). Ours carries more numbers, and has a `Limitations` section the sample predates. The user will commit and push. |  |
| 57 | Step 6 begun. The user asked for a draft background with references that exist. Sources verified against their text before writing:<br>• WHO (2025) news release;<br>• Uganda plan pp. 26, 32, 45, 63;<br>• Tusting et al. (2015), abstract: 47% lower odds in modern houses, aOR 0.53 (0.42–0.67), very low to low quality evidence;<br>• Tusting et al. (2017), abstract: 21 countries, children 0–5, lower odds after adjusting for nets, spraying and wealth, residual confounding by wealth possible;<br>• Tusting et al. (2013), abstract: poorest against least poor, aOR 2.06 (1.42–2.97);<br>• WHO (2026);<br>• Namuganga et al. (2021), full text;<br>• Smith et al. (2007), full text.<br>Each claim is cited only for what the read text states. The draft background (two paragraphs) replaces the placeholder and states none of this report's findings. Tusting et al. (2015) was added to the report's `References`. All 15 reference links were checked: 14 resolved first time. The Tusting et al. (2013) link was broken in both documents, because the parentheses in its DOI ended the Markdown link early; it was encoded (`%28`, `%29`), now resolves, and was fixed in both. Abstract and title to follow once the background is settled. | `Report.md` → Introduction, References; `Appendix.md` → References |
| 58 | At the user's request, the background now opens with what malaria is and what causes it, in one new paragraph before the burden paragraph. Sources:<br>• WHO malaria fact sheet (page dated 9 December 2026). Every sentence used was checked word for word against the downloaded page: the definition, Plasmodium spread by infected female Anopheles mosquitoes, not person to person, preventable and curable, five species with P. falciparum deadliest and most prevalent in Africa, symptoms 10–15 days after the bite, untreated P. falciparum able to kill within 24 hours.<br>• The UMIS 2018–19 report, p. 78: 97% of children under five who tested positive had P. falciparum.<br>Both WHO 2026 works are now lettered in `Report.md`: the fact sheet 2026a, the malaria guidelines 2026b (title order), with the three existing guideline citations updated. `Appendix.md` cites only the guidelines, so its unlettered "2026" stays unambiguous there. | `Report.md` → Introduction, References |
| 59 | The user asked for more references behind the definition of malaria, and asked why citations are plain text. Added two peer-reviewed overviews, each cited only for what its abstract states (Europe PMC abstracts read; both paywalled): Phillips et al. (2017, *Nature Reviews Disease Primers* 3:17050), "caused in humans by five species … of *Plasmodium* parasites (mainly *P. falciparum* and *P. vivax*) … transmitted by the bite of *Anopheles* spp. mosquitoes"; and White et al. (2014, *The Lancet* 383:723–735), "a parasite infection of red blood cells". Both links checked to resolve; White's DOI encoded (`%28`, `%29`) because of its parentheses. The CDC malaria page refused scripted access (403) and was not used. Every in-text citation in `Report.md` (43) now links to the source's DOI or URL, taken from the reference list: Markdown links in prose, and HTML `<a href>` inside the one figure caption that cites, since Obsidian does not read Markdown inside HTML. These links also survive export to Word or PDF. All 18 references are cited, and no unlinked author–year citation remains. `Appendix.md` citations are unchanged. | `Report.md` → Introduction, References, citations throughout |
| 60 | The user wanted each citation to jump to its entry in `References`, not straight to the source. Each of the 18 reference entries now ends with an Obsidian block ID (`^ref-…`, hidden in reading view) and keeps its link to the source. The 42 citations in prose are block links (`[[#^ref-…|Author, year]]`), so the path is citation → reference → source. Every link was checked to have its target. The one citation inside a figure caption (Figure 9, Smith et al. 2007) keeps its direct link to the source, because captions are HTML and Obsidian does not resolve block links there. For step 8: block links and IDs are Obsidian-only. The export must turn `[[#^ref-…|text]]` back into plain author–date text, or into anchors the target format supports, and strip the ` ^ref-…` IDs; otherwise they appear as literal text. | `Report.md` → citations, References |
| 61 | The user settled the background. Wrote the `Abstract`: one paragraph, findings first, sizes in words (about a quarter and a third of the odds), no figure references, no method detail. Prior work is named with block-link citations (WHO 2025; Tusting et al. 2017; Namuganga et al. 2021), each stated as what it found. The calibration limit and the Lango check sit with the transmission result they qualify. Two errors were caught on checking it against `Results` and fixed before reporting: "highest in the north-east, north-west and east, where spraying and finished roofs were least common" was wrong for the east (Bukedi and Teso have the most spraying), and now names Karamoja and West Nile; "is not known" claimed a literature gap that was never checked, and now reads "is what we set out to estimate". | `Report.md` → Abstract |
| 62 | The user chose title option 3: "Risk factors and regional prevalence of malaria in children under five in Uganda, with scenarios for indoor spraying and housing". It is now the report's title; the summary PDF keeps its own title unless the user asks. The user asked for the abstract to be sectioned like their dissertation (`Attachments/Dissertation_Report-Ekiru_Ernest_Ochepa.pdf`, p. x: Introduction, Methods, Findings, Conclusion). It is now split under those four sub-headings (level 4, so they sit inside `Abstract`). The wording is unchanged except `Methods`, which gains one sentence naming the logistic regression, the survey-weighted prevalence and the comparison with the recorded resurgence. This departs from the contract's one-paragraph abstract, at the user's direction; raised with the user. Sizes stay in words; the dissertation quotes estimates, and the user was asked whether to do the same. | `Report.md` → title, Abstract |
| 63 | The user disliked how the questions appeared in the `Introduction` (a bare numbered list) and chose the layout of their one-page summary PDF. The list is replaced by a `### Objectives` sub-heading: one overall objective (the summary PDF's wording) and three numbered specific objectives. Each specific objective keeps the content of the sub-question agreed in step 2, as revised for sub-question 3 on 2026-12-13 (in each region, how quickly, whether transmission falls below self-sustaining). Only the form changed, from questions to objectives. The `Methods` and `Results` headings still say "Sub-question 1–3"; raised with the user. | `Report.md` → Introduction |
| 64 | Step 6 closed by the user on 2026-12-17 ("all is well done"). At close: the background is three paragraphs (what malaria is; burden and Uganda's plan; what is known about housing, spraying and transmission), every claim checked against an opened source and every citation linked to its reference; the abstract is sectioned as in the user's dissertation, with sizes in words; the title is option 3; the questions appear as an overall objective and three specific objectives. Left as they were, by the user's close: the `Methods` and `Results` headings still say "Sub-question 1–3" while the `Introduction` says "objectives" (for the step 7 read-through); the summary PDF keeps its own title; no estimates in the abstract. Compared with the sample: its background is one or two paragraphs and its abstract one unsectioned paragraph; ours is longer and sectioned, by the user's choice. |  |

## Code Summary

| File | What it does | Reads | Writes |
| --- | --- | --- | --- |
| `Code/01_describe_sources.py` | Step 1 description of every source file: shape, keys, labels, coding, completeness, linkage between files, coordinate checks, and which rows the two derived CSVs contain. Computes no relationship between variables. Run with `cd Code && uv run python 01_describe_sources.py`. No parameters or seeds. | `Attachments/UGPR7IFL.DTA`, `UGHR7IFL.DTA`, `UGGE7IFL/UGGE7IFL.shp`, `Region/UDHS_Regions_2019.shp`, `malaria_points_for_gee.csv`, `Uganda_Malaria_Env_Full.csv` | `Code/outputs/01_describe/describe.txt`, `PR_variables.csv` and `HR_variables.csv` (every variable with its label and non-missing count), `GE_clusters.csv` (GPS attribute table) |
| `Code/01c_scan_missing_codes.py` | Contract check: scans every column of the analysis dataset for sentinel values, DHS codes labelled as non-answers or with no label, and values outside documented or physical ranges. Reports only; changes nothing. Run with `cd Code && uv run python 01c_scan_missing_codes.py`, after `04_merge_env.py`. No parameters or seeds. | `Code/outputs/data/analysis.parquet`; `Attachments/UGPR7IFL.DTA`, `UGHR7IFL.DTA` (value labels) | `Code/outputs/01_describe/missing_code_scan.txt` |
| `Code/01b_describe_env_new.py` | Step 1 description of the nine-column Earth Engine export: structure, keys and coordinates against the uploaded points, ranges, which rows are missing, constancy within cluster-month, and a check that its monthly rainfall totals match the old file's two-month daily mean × 61 days. Run with `cd Code && uv run python 01b_describe_env_new.py`. No parameters or seeds. | `Attachments/Uganda_Malaria_Env_Full-new.csv`, `Uganda_Malaria_Env_Full.csv`, `malaria_points_for_gee.csv`, `UGGE7IFL/UGGE7IFL.shp` | `Code/outputs/01_describe/describe_env_new.txt` |
| `Code/02_merge_pr_hr.py` | Merge 1 of the analysis dataset. Keeps PR children with `hml32` ∈ {0, 1}, selects the agreed PR and HR columns, and left-joins HR on `hv001`, `hv002` (validated many-to-one, asserts every child matches). Keeps DHS numeric codes, except `hv253` = 8 → missing. Run with `cd Code && uv run python 02_merge_pr_hr.py`. No parameters or seeds. | `Attachments/UGPR7IFL.DTA`, `UGHR7IFL.DTA` | `Code/outputs/data/01_pr_hr.parquet` (used by the next merge), `01_pr_hr.csv` (same, for inspection), `01_pr_hr_log.txt` (row counts) |
| `Code/03_merge_gps.py` | Merge 2. Left-joins the GPS cluster table on `hv001` = `DHSCLUST` (validated many-to-one, asserts every child matches). Adds `LATNUM`, `LONGNUM`, `ALT_GPS`, `ALT_DEM`, `SOURCE`. Sets (0, 0) coordinates and 9999 altitudes to missing at cluster level before joining. Run with `cd Code && uv run python 03_merge_gps.py`, after `02_merge_pr_hr.py`. No parameters or seeds. | `Code/outputs/data/01_pr_hr.parquet`, `Attachments/UGGE7IFL/UGGE7IFL.shp` | `Code/outputs/data/02_pr_hr_ge.parquet`, `02_pr_hr_ge.csv`, `02_pr_hr_ge_log.txt` |
| `Code/04_merge_env.py` | Merge 3. Left-joins all nine environmental columns on `hv001`, `hv002`, `hvidx` (validated one-to-one, asserts every child matches). Drops `ALT_GPS`. Asserts that the children without coordinates are exactly those without environmental values, then drops them (727), leaving 7,053. Logs what was dropped by source, residence and region. Adds `floor_finished`, `wall_finished`, `roof_finished` from the first digit of `hv213`, `hv214`, `hv215` (3x → 1, 1x–2x → 0, 96 → missing), asserting no codes outside 10–39 and 96, and logs the counts by DHS class. Logs the missing values that remain. Run with `cd Code && uv run python 04_merge_env.py`, after `03_merge_gps.py`. No parameters or seeds. | `Code/outputs/data/02_pr_hr_ge.parquet`, `Attachments/Uganda_Malaria_Env_Full-new.csv` | `Code/outputs/data/analysis.parquet` (the analysis dataset), `analysis.csv`, `analysis_log.txt` |
| `Code/06_fig2_positivity_by_factor.py` | Figure 2: share of children positive by category of each child and household factor (age in 12-month bands for display). Unweighted; a child missing a factor is left out of that panel only. Run with `cd Code && uv run python 06_fig2_positivity_by_factor.py`, after `04_merge_env.py`. | `Code/outputs/data/analysis.parquet` | `Code/outputs/figures/fig2_positivity_by_factor.png` (and `dark/`), `Code/outputs/tables/fig2_positivity_by_factor.csv` |
| `Code/07_fig3_positivity_by_environment.py` | Figure 3: per cluster-month, share positive against each of the 10 environmental factors; point size = children tested; line = pooled share positive per tenth of the cells (`N_BINS = 10`). Asserts that environmental values are constant within a cell. | `Code/outputs/data/analysis.parquet` | `Code/outputs/figures/fig3_positivity_by_environment.png` (and `dark/`), `Code/outputs/tables/fig3_binned_positivity.csv` |
| `Code/08_figA1_predictor_correlation.py` | Figure A1 (appendix): Spearman rank correlation among the 19 candidate factors, pairwise complete; prints pairs with \|ρ\| ≥ 0.5. | `Code/outputs/data/analysis.parquet` | `Code/outputs/figures/figA1_predictor_correlation.png` (and `dark/`), `Code/outputs/tables/figA1_predictor_correlation.csv` |
| `Code/12_sq1_logistic.py` | Sub-question 1 logistic regression and its checks: separation table, linearity (restricted cubic spline with 4 knots and Box–Tidwell, each factor in turn; rule p < 0.01 → quartiles), VIF, events per parameter, main model with cluster-robust SEs (clusters `hv001`), hypothesis 1 joint Wald test, per-factor joint Wald ranking, cluster-robust vs conventional SEs, night temperature without day temperature, and the survey-weighted check. Deterministic; no seed. Run after `04_merge_env.py`. | `Code/outputs/data/analysis.parquet` | `Code/outputs/tables/sq1_separation.csv`, `sq1_linearity.csv`, `sq1_vif.csv`, `sq1_coefficients.csv`, `sq1_hypothesis1.csv`, `sq1_factor_ranking.csv`, `sq1_se_comparison.csv`, `sq1_weighted_vs_unweighted.csv`, `sq1_log.txt` |
| `Code/13_fig4_sq1_forest.py` | Figure 4: forest plot of the 27 adjusted odds ratios with 95% CIs, log scale, coloured by factor group, with each aOR (CI) printed on the right. Reads the exported coefficients; does not refit. Run after `12_sq1_logistic.py`. | `Code/outputs/tables/sq1_coefficients.csv`, `sq1_hypothesis1.csv` | `Code/outputs/figures/fig4_sq1_forest.png` (and `dark/`) |
| `Code/09_regional_prevalence.py` | Weighted malaria prevalence by region (weight `hv005` / 1,000,000), with children, clusters, positives and the unweighted share; the numbers behind Figures 5 and 6. No interval. Run after `04_merge_env.py`. | `Code/outputs/data/analysis.parquet` | `Code/outputs/tables/regional_prevalence.csv`, `regional_prevalence_log.txt` |
| `Code/10_fig5_region_map.py` | Figure 5: choropleth of weighted prevalence. Matches shapefile names to DHS regions, drops the duplicate Bukedi polygon, fails on any unmatched region, and labels each region at its pole of inaccessibility. Run after `09_regional_prevalence.py`. | `Code/outputs/tables/regional_prevalence.csv`; `Attachments/Region/UDHS_Regions_2019.shp` | `Code/outputs/figures/fig5_region_map.png` (and `dark/`) |
| `Code/11_fig6_region_ranked.py` | Figure 6: regions ranked by weighted prevalence with survey-design 95% CIs, labelled with estimate, interval, children and clusters, and the national prevalence as a reference line. Reads exported estimates; recomputes nothing. Run after `14_sq2_regional_ci.py`. | `Code/outputs/tables/sq2_regional_ci.csv`, `sq2_hypothesis2.csv` | `Code/outputs/figures/fig6_region_ranked.png` (and `dark/`) |
| `Code/14_sq2_regional_ci.py` | Sub-question 2: domain estimation of weighted regional prevalence over the full design (strata `hv022`, PSUs `hv001`), Taylor-linearised variances, logit-scale 95% CIs on 324 design df, design effects, the adjusted Wald F test of equal prevalence (hypothesis 2), and the second route by weighted logistic regression. Deterministic. Run after `03_merge_gps.py` and `09_regional_prevalence.py`. | `Code/outputs/data/02_pr_hr_ge.parquet`; `Code/outputs/tables/regional_prevalence.csv` | `Code/outputs/tables/sq2_regional_ci.csv`, `sq2_hypothesis2.csv`, `sq2_design_check.csv`, `sq2_log.txt` |
| `Code/15_fig7_sq3_levers_by_region.py` | Figure 7: per region, prevalence with 95% CI (read from `sq2_regional_ci.csv`) beside the weighted % of children in sprayed homes (known answers only) and under finished roofs. Also writes the regional coverage table the sub-question 3 model reads. Run after `14_sq2_regional_ci.py`. | `Code/outputs/data/analysis.parquet`; `Code/outputs/tables/sq2_regional_ci.csv` | `Code/outputs/tables/sq3_region_levers.csv`; `Code/outputs/figures/fig7_sq3_levers_by_region.png` (and `dark/`) |
| `Code/15b_figA2_sq3_irs_roof_groups.py` | Appendix Figure A2 (Figure 7 in the report until 2026-12-13): unweighted % positive in the four spraying × roof groups, with n; asserts that the groups add up to the children with a known spraying answer. Run after `04_merge_env.py`. | `Code/outputs/data/analysis.parquet` | `Code/outputs/tables/sq3_irs_roof_groups.csv`; `Code/outputs/figures/figA2_sq3_irs_roof_groups.png` (and `dark/`) |
| `Code/17_sq3_transmission_model.py` | Superseded first run of sub-question 3: Ross–Macdonald model with even biting, four spraying × roof groups, adjusted odds ratios as exposure factors, calibrated to regional prevalence; both-sides and child-side versions; 2,000 draws (seed 20261211); curves. Kept as the record; not used in the report. Run after `15_fig7_sq3_levers_by_region.py`. | `Code/outputs/data/analysis.parquet`; `Code/outputs/tables/sq1_coefficients.csv`, `sq2_regional_ci.csv`, `sq3_region_levers.csv` | `Code/outputs/tables/sq3_model_results.csv`, `sq3_model_shares.csv`, `sq3_model_curves.csv`, `sq3_model_log.txt` |
| `Code/18_sq3_scenarios.py` | Sub-question 3, option C. Part B (reported): within each region, group odds = adjusted odds ratios × a reference odds set to reproduce the regional prevalence; scenarios re-weight the groups (spraying 90%; roofs raised to the national share; combined). Part A (appendix only): transmission with gamma-distributed biting (α derived from Smith et al. 2005's 20/80), superinfection, exposure factors calibrated so a region-fixed-effects logistic regression on the model's expected positives returns the adjusted odds ratios. 2,000 draws (seed 20261213); α sensitivity at 1 and 2; curves for Karamoja, Bukedi and Teso (500 biting bins). Checks written to the log. Takes several minutes. Run after `15_fig7_sq3_levers_by_region.py`. | as `17` | `Code/outputs/tables/sq3_scen_results.csv`, `sq3_scen_eps.csv`, `sq3_scen_sensitivity.csv`, `sq3_scen_curves.csv`, `sq3_scen_log.txt` |
| `Code/19_sq3_transmission_seis.py` | Sub-question 3, compartmental model agreed 2026-12-13. Children S → E → I → S in four spraying × roof groups, with gamma-distributed biting (α from Smith et al. 2005's 20/80; 40-node generalised Gauss–Laguerre quadrature) and Macdonald–Dietz recovery; mosquitoes S → E → I. Exposure factors calibrated so a region-fixed-effects regression on the model's expected positives returns the adjusted odds ratios; each region calibrated to its prevalence. Outputs: reproduction numbers and equilibria under each scenario (2,000 draws), coverage at which R꜀ = 1 at calibrated and published R₀, compartment curves (15 years, central), and time to halve or fall below 1% (100 draws, 5 years). Seed 20261213. Uses helpers from `18_sq3_scenarios.py`. Takes about an hour. | as `17` | `Code/outputs/tables/sq3_seis_results.csv`, `sq3_seis_threshold.csv`, `sq3_seis_timing.csv`, `sq3_seis_curves.csv`, `sq3_seis_log.txt` |
| `Code/19b_sq3_nullclines.py` | Nullclines of the compartmental model for Karamoja under each scenario, traced as parametric curves in the force of infection. Recalibrates at central values (deterministic) and asserts it reproduces `sq3_seis_results.csv` R꜀ for every region and scenario before writing. Run after `19_sq3_transmission_seis.py`. | `Code/outputs/data/analysis.parquet`; `Code/outputs/tables/sq1_coefficients.csv`, `sq2_regional_ci.csv`, `sq3_region_levers.csv`, `sq3_seis_results.csv` | `Code/outputs/tables/sq3_seis_nullclines.csv` |
| `Code/20_fig8_sq3_compartments.py` | Figure 8: children (I, E) and mosquitoes (I, E) over 36 months with both levers, Karamoja, Bukedi, Teso. Reads exported curves; runs no model. | `Code/outputs/tables/sq3_seis_curves.csv`, `sq3_seis_results.csv` | `Code/outputs/figures/fig8_sq3_compartments.png` (and `dark/`) |
| `Code/20b_figA3_sq3_all_regions.py` | Appendix Figure A3: children infected over 36 months, all 15 regions, three scenarios. | as `20` | `Code/outputs/figures/figA3_sq3_all_regions.png` (and `dark/`) |
| `Code/21_fig9_sq3_reproduction.py` | Figure 9: R꜀ by region now and under each scenario with ranges (log scale), and the spraying coverage at which R꜀ = 1 at calibrated and published R₀. | `Code/outputs/tables/sq3_seis_results.csv`, `sq3_seis_threshold.csv` | `Code/outputs/figures/fig9_sq3_reproduction.png` (and `dark/`) |
| `Code/22_figA4_sq3_phase_plane.py` | Appendix Figure A4: Karamoja phase plane (children infected against mosquitoes infectious), today's and each scenario's nullclines, and the 15-year path. | `Code/outputs/tables/sq3_seis_nullclines.csv`, `sq3_seis_curves.csv` | `Code/outputs/figures/figA4_sq3_phase_plane.png` (and `dark/`) |
| `Code/23_fig1_sq3_model_diagram.py` | Figure 1 (in `Methods`): compartment diagram of the transmission model, children S → E → I → S across the top, mosquitoes S → E → I right to left along the bottom, with the two links between them and where the levers act. A schematic; reads no data. | none | `Code/outputs/figures/fig1_sq3_model_diagram.png` (and `dark/`) |
| `Code/24_sq3_stop_spraying.py` | Sub-question 3 check: removes spraying at month 0 in the calibrated compartmental model for Lango (compared with Namuganga et al. 2021, months 10–31), Bukedi and Teso; ratio of new infections among uninfected children to the level before, prevalence at 10 and 31 months, R꜀ before and after; central and first 100 draws of `19`. About 15 minutes. | as `19` | `Code/outputs/tables/sq3_stop_results.csv`, `sq3_stop_curves.csv`, `sq3_stop_log.txt` |
| `Code/05_project_summary_pdf.py` | One-page project summary PDF, requested by the user: title, name, brief introduction, research question, objectives, hypotheses, data summary table. Text is set in the script and follows `Research Question`; it reads no data. Fails if the PDF is not exactly one page. Run with `cd Code && uv run python 05_project_summary_pdf.py`. | none | `Code/outputs/summary/Project_Summary.pdf` |

Full rebuild, in order: `cd Code && uv run python 02_merge_pr_hr.py && uv run python 03_merge_gps.py && uv run python 04_merge_env.py`. The DHS files and every row-level output are kept out of version control (see `Attachments/SOURCE.md`), so a fresh clone needs the source files placed in `Attachments/` first.

Packages beyond the template: `geopandas` 1.2.0 (reads the shapefiles; brings `pyogrio` 0.13.0, `shapely` 2.2.0, `pyproj` 3.8.0); `reportlab` 5.1.0 (writes the summary PDF, `05_project_summary_pdf.py`). Interpreter: Python 3.12.16.

## References

Ashaolu, J.O., Akanji, T.S., Ayansola, V.I., Olawale-Succes, O.O., Sunday, A.J. and Some, S.Y.M. (2025). [From risk factors to predictive modelling: applying machine learning to childhood malaria surveillance in resource-limited settings](https://doi.org/10.1186/s12879-025-12116-6). *BMC Infectious Diseases*, 25, 1693.

Brady, O.J., Godfray, H.C., Tatem, A.J., Gething, P.W., Cohen, J.M., McKenzie, F.E., Perkins, T.A., Reiner, R.C., Tusting, L.S., Sinka, M.E., Moyes, C.L., Eckhoff, P.A., Scott, T.W., Lindsay, S.W., Hay, S.I. and Smith, D.L. (2016). [Vectorial capacity and vector control: reconsidering sensitivity to parameters for malaria elimination](https://doi.org/10.1093/trstmh/trv113). *Transactions of the Royal Society of Tropical Medicine and Hygiene*, 110(2), 107–117.

Bretscher, M.T., Maire, N., Chitnis, N., Felger, I., Owusu-Agyei, S. and Smith, T. (2011). [The distribution of *Plasmodium falciparum* infection durations](https://doi.org/10.1016/j.epidem.2011.03.002). *Epidemics*, 3(2), 109–118.

Griffin, J.T., Hollingsworth, T.D., Okell, L.C., Churcher, T.S., White, M., Hinsley, W., Bousema, T., Drakeley, C.J., Ferguson, N.M., Basáñez, M.-G. and Ghani, A.C. (2010). [Reducing *Plasmodium falciparum* malaria transmission in Africa: a model-based evaluation of intervention strategies](https://doi.org/10.1371/journal.pmed.1000324). *PLOS Medicine*, 7(8), e1000324.

Le Menach, A., Takala, S., McKenzie, F.E., Perisse, A., Harris, A., Flahault, A. and Smith, D.L. (2007). [An elaborated feeding cycle model for reductions in vectorial capacity of night-biting mosquitoes by insecticide-treated nets](https://doi.org/10.1186/1475-2875-6-10). *Malaria Journal*, 6, 10.

Mandal, S., Sarkar, R.R. and Sinha, S. (2011). [Mathematical models of malaria – a review](https://doi.org/10.1186/1475-2875-10-202). *Malaria Journal*, 10, 202.

Ministry of Health Uganda (2023). [Malaria Reduction and Elimination Strategic Plan 2021–2025, revised at mid-term, December 26, 2023](https://mesamalaria.org/wp-content/uploads/2026/07/MALARIA-REDUCTION-AND-ELIMINATION-STRATEGIC-PLAN-2021-2025.pdf). The Republic of Uganda, Ministry of Health. Copy hosted by the MESA Malaria Knowledge Hub.

Namuganga, J.F., Epstein, A., Nankabirwa, J.I., Mpimbaza, A., Kiggundu, M., Sserwanga, A., Kapisi, J., Arinaitwe, E., Gonahasa, S., Opigo, J., Ebong, C., Staedke, S.G., Shililu, J., Okia, M., Rutazaana, D., Maiteki-Sebuguzi, C., Belay, K., Kamya, M.R., Dorsey, G. and Rodriguez-Barraquer, I. (2021). [The impact of stopping and starting indoor residual spraying on malaria burden in Uganda](https://doi.org/10.1038/s41467-021-22896-5). *Nature Communications*, 12, 2635.

Olasupo, I.I., Bakare, E.A. and Salaudeen, L.O. (2026). [Modelling the role of human and vector behavioural patterns on the persistent transmission of *Plasmodium falciparum* malaria in Nigeria](https://www.medrxiv.org/content/10.64898/2026.02.13.26346196v1). *medRxiv* preprint, not peer-reviewed. doi:10.64898/2026.02.13.26346196.

Onimisi, D. (2025). [Integrating DHS/MIS biomarkers with 34 years of CHIRPS-NDVI climate data for malaria risk prediction in Nigeria: a machine learning and spatial mapping approach](https://www.medrxiv.org/content/10.64898/2025.12.14.25342244v1). *medRxiv* preprint, not peer-reviewed. doi:10.64898/2025.12.14.25342244.

Parham, P.E. and Michael, E. (2010). [Modeling the effects of weather and climate change on malaria transmission](https://doi.org/10.1289/ehp.0901256). *Environmental Health Perspectives*, 118(5), 620–626.

Roestenberg, M., O'Hara, G.A., Duncan, C.J.A., Epstein, J.E., Edwards, N.J., Scholzen, A., van der Ven, A.J.A.M., Hermsen, C.C., Hill, A.V.S. and Sauerwein, R.W. (2012). [Comparison of clinical and parasitological data from controlled human malaria infection trials](https://doi.org/10.1371/journal.pone.0038434). *PLOS ONE*, 7(6), e38434.

Smith, D.L. and McKenzie, F.E. (2004). [Statics and dynamics of malaria infection in *Anopheles* mosquitoes](https://doi.org/10.1186/1475-2875-3-13). *Malaria Journal*, 3, 13.

Smith, D.L., Dushoff, J., Snow, R.W. and Hay, S.I. (2005). [The entomological inoculation rate and *Plasmodium falciparum* infection in African children](https://doi.org/10.1038/nature04024). *Nature*, 438(7067), 492–495. Read from the abstract only.

Smith, D.L., McKenzie, F.E., Snow, R.W. and Hay, S.I. (2007). [Revisiting the basic reproductive number for malaria and its implications for malaria control](https://doi.org/10.1371/journal.pbio.0050042). *PLOS Biology*, 5(3), e42.

Smith, D.L., Battle, K.E., Hay, S.I., Barker, C.M., Scott, T.W. and McKenzie, F.E. (2012). [Ross, Macdonald, and a theory for the dynamics and control of mosquito-transmitted pathogens](https://doi.org/10.1371/journal.ppat.1002588). *PLOS Pathogens*, 8(4), e1002588.

Tusting, L.S., Willey, B., Lucas, H., Thompson, J., Kafy, H.T., Smith, R. and Lindsay, S.W. (2013). [Socioeconomic development as an intervention against malaria: a systematic review and meta-analysis](https://doi.org/10.1016/S0140-6736%2813%2960851-X). *The Lancet*, 382(9896), 963–972.

Tusting, L.S., Ippolito, M.M., Willey, B.A., Kleinschmidt, I., Dorsey, G., Gosling, R.D. and Lindsay, S.W. (2015). [The evidence for improving housing to reduce malaria: a systematic review and meta-analysis](https://doi.org/10.1186/s12936-015-0724-1). *Malaria Journal*, 14, 209.

Tusting, L.S., Bottomley, C., Gibson, H., Kleinschmidt, I., Tatem, A.J., Lindsay, S.W. and Gething, P.W. (2017). [Housing improvements and malaria risk in sub-Saharan Africa: a multi-country analysis of survey data](https://doi.org/10.1371/journal.pmed.1002234). *PLOS Medicine*, 14(2), e1002234.

Uganda National Malaria Control Division (NMCD), Uganda Bureau of Statistics (UBOS) and ICF (2020). [Uganda Malaria Indicator Survey 2018-19](https://www.dhsprogram.com/pubs/pdf/MIS34/MIS34.pdf). Kampala, Uganda, and Rockville, Maryland, USA: NMCD, UBOS and ICF. DHS Program publication MIS34. Link confirmed by the user to open, 2026-12-10. It cannot be checked by script, because the DHS Program site refuses scripted requests.

World Health Organization (2017). [Keeping the vector out: housing improvements for vector control and sustainable development](https://www.who.int/publications/i/item/9789241513166). Policy brief. Geneva: World Health Organization. ISBN 9789241513166.

World Health Organization (2025). [New tools saved a million lives from malaria last year but progress under threat as drug resistance rises](https://www.who.int/news/item/04-12-2025-new-tools-saved-a-million-lives-from-malaria-last-year-but-progress-under-threat-as-drug-resistance-rises). News release on the World Malaria Report 2025, 4 December 2025. Geneva: World Health Organization.

World Health Organization (2026). [WHO guidelines for malaria, 10 September 2026](https://doi.org/10.2471/B09879). Geneva: World Health Organization. WHO reference number 10.2471/B09879.
