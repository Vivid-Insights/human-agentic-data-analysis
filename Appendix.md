# Appendix

*The running record. Filled from the first step, not at the end. Everything that does not belong in the report belongs here: the workings, the diagnostics, the decisions and what each one cost.*

## Data Summary

*Status: scope decisions taken; the analysis dataset is built (`Code/outputs/data/analysis.parquet`, 7,780 children, of whom 7,053 have a location). The description of the old two-column environmental export has been reduced to a note, since it is not used. PR and HR variables that were not selected are named once and not described. Step 1 closed on 2026-11-12. All counts are unweighted, from `Code/01_describe_sources.py` (full output in `Code/outputs/01_describe/describe.txt`) and the build scripts' logs.*

### Provenance

The DHS files are from the **2018–19 Uganda Malaria Indicator Survey (UMIS)**, not the Uganda Demographic and Health Survey. Three things in the files show this: the survey code `hv000 = UG7`, the GPS year `DHSYEAR = 2018`, and `UGGE7IFL/DATA_NOTE.txt`, which is headed "Data Note - 2018 Uganda MIS (UGGE7IFL)". The `7I` in the file names is the DHS Program's code for this survey. The project brief calls the person file "UDHS Malaria Survey Data", which should be corrected to UMIS 2018–19.

The download date and account are not recorded in the files. The DHS file timestamps are 26–27 March 2026. The DHS Program dataset page (`dhsprogram.com/data/dataset/Uganda_MIS_2018.cfm`) refuses scripted requests (HTTP 403), so its contents and the survey report (DHS publication MIS34) have not been checked against the files. They are not yet in `References`.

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

The RDT brand and target antigen are not in the data file. They have to be taken from the survey report, which has not yet been opened.

### Household and person characteristics

The selected variables, as carried in the analysis dataset. Codes are DHS codes.

| Variable | Source file | Meaning | Coding / unit |
| --- | --- | --- | --- |
| `hv104` | PR | sex | 1 male, 2 female |
| `hml16a` | PR | age in months (corrected from the individual file) | months, 0–59 |
| `hml19` | PR | slept under an ever-treated net last night | 0 no, 1 yes |
| `hv253` | HR | dwelling sprayed against mosquitoes (IRS) in last 12 months | 0 no, 1 yes; "don't know" set to missing |
| `hv270` | HR | wealth index quintile | 1 poorest … 5 richest. DHS builds the index as a principal-components score from asset and housing items, so it is a constructed score, not a measurement. |
| `hv213`, `hv214`, `hv215` | HR | main floor, wall and roof material | DHS categorical codes (e.g. roof: thatch 2,986, iron sheets 5,737 households in HR) |
| `hv005`, `hv022`, `hv001` | PR | sample weight (÷ 1,000,000), stratum, cluster (= PSU) | survey design |
| `hv008`, `hv024`, `hv025` | PR | interview month (CMC), region, urban/rural/refugee | as described under Structure and linkage |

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

**Decision (scope, current): all 7,780 children kept, with a flag `has_location`.** Taken by the user, reversing the decision below. `has_location` = 1 for the 7,053 children whose cluster has coordinates, and therefore environmental values. It is 0 for the 727 without: 674 in 22 refugee-settlement clusters withheld by DHS, and 53 in clusters 172 and 208, whose location DHS could not verify. Reason: the 727 children have a test result, every child and household variable, and a region (`hv024`) and stratum (`hv022`). Regional prevalence and its weights cover them, and dropping them would leave West Nile's figure describing only its host communities. Analyses that need environmental values use `has_location` = 1. The two samples, 7,780 and 7,053, are to be stated wherever each is used.

Analysis dataset (`Code/outputs/data/analysis.parquet`): 7,780 children, 4,991 households, 340 clusters, 32 columns. Outcome `hml32`: negative 6,897, positive 883.

| Missing values | All 7,780 | `has_location` = 1 (7,053) |
| --- | --- | --- |
| `hv253` (IRS; "don't know" set to missing) | 41 | 41 |
| `LATNUM`, `LONGNUM` and all nine environmental columns | 727 each | 0 |
| `ALT_DEM` | 120 | 0 |
| every other column | 0 | 0 |

**Missing data: left missing, nothing imputed.** Taken by the user. The gaps are systematic, not random. The 727 are exactly the clusters DHS withheld or could not verify, and filling them would invent a location. The 41 are the children whose household did not know whether it was sprayed. For a model on the 7,053 children with a location, the only missing values are those 41 `hv253` values. How a model handles them (drop the 41, a separate "don't know" category, or an estimator that accepts missing values) is a modelling choice, left to the step that fits the model.

*Superseded: the decision below was reversed by the user in favour of the flag above.*

**Decision (scope, superseded): children without a location are dropped.** Taken by the user. The 727 children without coordinates are exactly the 727 without environmental values. They are dropped, leaving the analysis dataset.

| | Children | Households | Clusters |
| --- | --- | --- | --- |
| Before | 7,780 | 4,991 | 340 |
| Dropped: `SOURCE` WTH (refugee settlements, withheld) | 674 | | 22 |
| Dropped: `SOURCE` MIS (clusters 172 Lango, 208 Acholi, location unverified) | 53 | | 2 |
| Dropped, total | 727 | 417 | 24 |
| **Analysis dataset** | **7,053** | **4,574** | **316** |

What this costs. The analysis dataset contains no refugee-settlement children: `hv025` is now urban 1,482 and rural 5,571, and the "refugee" category is empty. Inferences cannot extend to the refugee population, which DHS sampled as its own stratum. The dropped children are not spread evenly across regions (`hv024`): West Nile 435, Tooro 104, Ankole 79, Acholi 48, Lango 35, Bunyoro 26, and none elsewhere. West Nile loses the most, 435 children, all from refugee-settlement clusters (the two unverified clusters are in Lango and Acholi). The DHS sample weights were designed for the full sample including refugee settlements. Any weighted figure from the analysis dataset describes the non-refugee population of the 316 located clusters.

The superseded version of the dataset had 7,053 children × 31 columns (no `has_location`, `ALT_GPS` still present): outcome negative 6,269, positive 784; missing `hv253` 41 and `ALT_GPS` 968.

### Decisions

Taken: survey round (2018–19 only); spatial unit (region; no district file); outcome (`hml32`); net variable (`hml19`); age variable (`hml16a`; `hv105` dropped); survey design variables (`hv005`, `hv022`; `hv001` as PSU); IRS "don't know" set to missing; GPS placeholders set to missing; altitude (`ALT_DEM` only); environmental data (all nine columns of the nine-column export); all 7,780 children kept with `has_location`; missing values left missing; old two-column export to trash; region shapefile publisher accepted as unknown; stray `UGGE7IFL.shp` copy kept. Superseded: "the environmental export of record is the two-column `Uganda_Malaria_Env_Full-new.csv`" (that file was overwritten); "children without a location are dropped" (reversed).

Outstanding housekeeping (no bearing on the data used): the old two-column export is still to be moved to trash. The Obsidian CLI is not enabled in this vault, so the file was not moved by script, and no script reads it.

## Research Question

*Written in step 2, before anything is tested. Three parts: `Discussion` — how the question was arrived at and what was ruled out; `Question` — the single main thing being asked; `Sub-questions` — the separately answerable parts, each naming its variables and what would count as an answer either way.*

## Analysis

*The workings, one sub-heading per sub-question, added as steps 3 and 4 proceed. Diagnostics, alternative specifications, checks that changed nothing, and anything computed but not reported.*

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

## Code Summary

| File | What it does | Reads | Writes |
| --- | --- | --- | --- |
| `Code/01_describe_sources.py` | Step 1 description of every source file: shape, keys, labels, coding, completeness, linkage between files, coordinate checks, and which rows the two derived CSVs contain. Computes no relationship between variables. Run with `cd Code && uv run python 01_describe_sources.py`. No parameters or seeds. | `Attachments/UGPR7IFL.DTA`, `UGHR7IFL.DTA`, `UGGE7IFL/UGGE7IFL.shp`, `Region/UDHS_Regions_2019.shp`, `malaria_points_for_gee.csv`, `Uganda_Malaria_Env_Full.csv` | `Code/outputs/01_describe/describe.txt`, `PR_variables.csv` and `HR_variables.csv` (every variable with its label and non-missing count), `GE_clusters.csv` (GPS attribute table) |
| `Code/01b_describe_env_new.py` | Step 1 description of the nine-column Earth Engine export: structure, keys and coordinates against the uploaded points, ranges, which rows are missing, constancy within cluster-month, and a check that its monthly rainfall totals match the old file's two-month daily mean × 61 days. Run with `cd Code && uv run python 01b_describe_env_new.py`. No parameters or seeds. | `Attachments/Uganda_Malaria_Env_Full-new.csv`, `Uganda_Malaria_Env_Full.csv`, `malaria_points_for_gee.csv`, `UGGE7IFL/UGGE7IFL.shp` | `Code/outputs/01_describe/describe_env_new.txt` |
| `Code/02_merge_pr_hr.py` | Merge 1 of the analysis dataset. Keeps PR children with `hml32` ∈ {0, 1}, selects the agreed PR and HR columns, and left-joins HR on `hv001`, `hv002` (validated many-to-one, asserts every child matches). Keeps DHS numeric codes, except `hv253` = 8 → missing. Run with `cd Code && uv run python 02_merge_pr_hr.py`. No parameters or seeds. | `Attachments/UGPR7IFL.DTA`, `UGHR7IFL.DTA` | `Code/outputs/data/01_pr_hr.parquet` (used by the next merge), `01_pr_hr.csv` (same, for inspection), `01_pr_hr_log.txt` (row counts) |
| `Code/03_merge_gps.py` | Merge 2. Left-joins the GPS cluster table on `hv001` = `DHSCLUST` (validated many-to-one, asserts every child matches). Adds `LATNUM`, `LONGNUM`, `ALT_GPS`, `ALT_DEM`, `SOURCE`. Sets (0, 0) coordinates and 9999 altitudes to missing at cluster level before joining. Run with `cd Code && uv run python 03_merge_gps.py`, after `02_merge_pr_hr.py`. No parameters or seeds. | `Code/outputs/data/01_pr_hr.parquet`, `Attachments/UGGE7IFL/UGGE7IFL.shp` | `Code/outputs/data/02_pr_hr_ge.parquet`, `02_pr_hr_ge.csv`, `02_pr_hr_ge_log.txt` |
| `Code/04_merge_env.py` | Merge 3. Left-joins all nine environmental columns on `hv001`, `hv002`, `hvidx` (validated one-to-one, asserts every child matches). Drops `ALT_GPS`. Adds `has_location` (1 = cluster has coordinates), after asserting that the children without coordinates are exactly those without environmental values. Keeps all 7,780 children. Logs missing values for all children and for `has_location` = 1. Run with `cd Code && uv run python 04_merge_env.py`, after `03_merge_gps.py`. No parameters or seeds. | `Code/outputs/data/02_pr_hr_ge.parquet`, `Attachments/Uganda_Malaria_Env_Full-new.csv` | `Code/outputs/data/analysis.parquet` (the analysis dataset), `analysis.csv`, `analysis_log.txt` |

Full rebuild, in order: `cd Code && uv run python 02_merge_pr_hr.py && uv run python 03_merge_gps.py && uv run python 04_merge_env.py`. The DHS files and every row-level output are kept out of version control (see `Attachments/SOURCE.md`), so a fresh clone needs the source files placed in `Attachments/` first.

Packages beyond the template: `geopandas` 1.2.0 (reads the shapefiles; brings `pyogrio` 0.13.0, `shapely` 2.2.0, `pyproj` 3.8.0). Interpreter: Python 3.12.16.

## References

*Added as sources are cited. Always the last section.*
