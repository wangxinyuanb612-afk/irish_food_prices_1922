# Data dictionary

`data/food_prices_1922.csv` has 24 rows, one published food quotation entry per row. Grades are separate entries. These are averages, not individual households or shops.

| Column | Meaning |
| --- | --- |
| item | Original item text in the HTML transcription |
| label | Short chart label; first-grade margarine follows the scan |
| unit | Quantity being priced; Irish condensed milk follows the scan |
| jul1914_po / jul1914_other | July 1914 price in the two channels |
| mar1922_po / mar1922_other | March 1922 price in the two channels |
| jun1922_po / jun1922_other | June 1922 price in the two channels |
| source_page | Printed page number in the historical report |

All six price columns are old pence (d) per the stated quantity. `po` means Post Office; `other` means Ministry of Labour / Local Government Board. Both channels belong to the same inquiry and cover the whole island. They are not two countries.

`lb.` = pound; `lb. tin` = one-pound tin; `quart` = quart; `dozen` = 12 eggs; `2 lb. loaf` = a two-pound loaf; `14 lb.` = fourteen pounds. Units differ across rows. The code only compares the same entry in the same unit over time.

There are 24 × 3 × 2 = 144 price values. The code does not add prices with different quantity units or interpret their unweighted mean as household inflation.

`data/official_cost_of_living.csv` is separate context from page 3. Its index covers overall living costs, while the 24-entry analysis covers food prices.

Output `change_*_pct` means `(June / March - 1) * 100`; `direction_*` is Fall, Unchanged or Rise using the published rounded prices; `above1914_*_pct` means `(June / July1914 - 1) * 100`; `same_direction` compares the two direction labels.
