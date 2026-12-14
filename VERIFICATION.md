# Verification

Reference run: 14 December 2026. Python 3.12.16, pandas 2.2.3, matplotlib 3.10.8, lxml 6.1.1.

The source-to-CSV step, transcription check, numerical analysis and all four slide-sized PNG exports completed successfully. The package was then extracted into a fresh directory, its generated results removed, and the complete pipeline run again from a different working directory.

All 46 numerical values cached in the four charts of the uploaded PowerPoint match the Python results within 1e-8 percentage points. The included PowerPoint is byte-for-byte identical to the upload; its filename alone changes. The analysis source remains 99 physical lines, matching the bilingual line-by-line explanation.

Post Office: 17 fall, 2 unchanged, 5 rise. Labour / Local Government: 15 fall, 2 unchanged, 7 rise. Exact direction agreement: 17/24. Disagreements: 7/24. Fall in both: 13/24. June above July 1914 in both: 24/24. Overall published cost-of-living change: approximately -3.24%.

The HTML supplies all 24 original item labels and 144 prices. One unit follows the scan rather than the HTML; the first-grade margarine display label also follows the scan. These changes do not alter any price value.

Four regenerated figures: {"01_food_price_changes.png": [3080, 1254], "02_source_comparison.png": [3080, 1254], "03_direction_counts.png": [2640, 1320], "04_prewar_comparison.png": [3080, 1254]}.

This verifies the supplied files in the reference environment. The user's Windows run and GitHub push are separate steps in RUN_WINDOWS.txt and PUSH_GITHUB.txt. Repository visibility is controlled on GitHub, not by this analysis.

## Captured reference output

```text
$ python prepare_data.py
Prepared 24 entries and 144 price values.
Source: printed page 7, via the included HTML transcription.
One unit and one display label follow the scan; see SOURCES.md.
CSV: <project>/data/food_prices_1922.csv
$ python rebuild_data.py
Verified all 24 original item labels and all 144 prices against the HTML.
One unit follows the scan: Irish condensed milk, per one-pound tin.
Use source/Price_Table_Page_7.png to inspect the printed evidence.
$ python plot_for_ppt.py
IRISH FOOD PRICES, MARCH TO JUNE 1922
Checked 24 entries and 144 price values.
           po  other
Fall       17     15
Unchanged   2      2
Rise        5      7
Same direction: 17/24. Different classification: 7/24.
Fall in both: 13/24. Rise in both: 3/24.
June above July 1914 in both series: 24/24.
Published overall cost-of-living index, March to June: -3.24%.
Results: <project>/results
PowerPoint PNG images: <project>/results/ppt_images
```
