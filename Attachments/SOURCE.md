# Source data

The data files for this analysis are not in version control. The DHS Program releases them to registered users and they are not redistributed. To rebuild the analysis, place these files in `Attachments/` with the names and checksums given in `Appendix.md` → `Data Summary` → `Provenance`.

| File | Where to get it |
| --- | --- |
| `UGPR7IFL.DTA` (Household Member Recode) | DHS Program, Uganda MIS 2018–19, Stata format: <https://dhsprogram.com/data/dataset/Uganda_MIS_2018.cfm>. Registered access. |
| `UGHR7IFL.DTA` (Household Recode) | As above. |
| `UGGE7IFL/` (cluster GPS shapefile and its readme files) | As above, GPS dataset; requires GPS access on the DHS project request. |
| `Region/UDHS_Regions_2019.*` (region boundaries) | Publisher unknown; see `Data Summary`. |
| `malaria_points_for_gee.csv` | Made by the user from PR and GE outside this workspace and uploaded to Google Earth Engine. |
| `Uganda_Malaria_Env_Full-new.csv` | Google Earth Engine export, produced by the active script in `Earth_Engine_Script_code.txt` (which is in version control). |

The DHS Program pages refuse scripted requests, so the links above were not checked by script.
