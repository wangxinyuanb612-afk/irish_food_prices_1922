# Sources and scope

Ireland, Ministry of Economic Affairs. *Report on the Cost of Living in Ireland, June 1922*. Dublin: Stationery Office, 1922.

Official scan: https://www.cso.ie/en/media/csoie/methods/consumerpriceindex/Report_on_The_Cost_Of_Living_editable.pdf

Searchable transcription: https://www.gutenberg.org/files/37666/37666-h/37666-h.htm#Page_7

Printed page 3: official overall increases above July 1914 of 91.4% in March and 85.2% in June 1922. The indices 191.4 and 185.2 imply (185.2/191.4 - 1)*100 = -3.239289446%, using rounded published figures.

Printed pages 5 and 6: collection channels, geographic coverage and separate compilation of average retail prices. Towns have at least 500 inhabitants. The inquiry covers the whole island, including the Six-County area. P.O. and M.L./L.G. are collection channels, not separate territories.

Printed page 7: all 24 entries under FOOD, ending at Jam before CLOTHING. Six prices per entry, 144 numeric price observations. Prices are old pence per the stated quantity. Grades remain separate. This is a deliberately bounded set with a common 1914 comparison. It excludes the nine additional quotations on page 9, which lack corresponding 1914 prices and partly describe other grades. It also excludes clothing and other commodities.

Printed pages 9 and 10: retrospective collection of 1914 figures from shopkeepers' records and the need to compare articles of comparable quality.

source/Report_June_1922.pdf contains the complete 39-page June report. source/Source_Extract.pdf contains printed pages 3, 5, 6, 7, 9 and 10 in that order. Both derive from the CSO scan. The HTML derives from Project Gutenberg ebook 37666 and retains its original notice.

data/food_prices_1922.csv preserves the searchable transcription's food labels, quantities and prices and adds readable chart labels. No individual household records enter this analysis. prepare_data.py regenerates this CSV from the included HTML. rebuild_data.py checks all 24 original item labels and 144 prices, and separately checks the documented unit correction. The scan is the authority for checking transcription.

All results are descriptive. Counts weight listed quotations equally, not by spending, calories, shops or population. Exact direction refers to the displayed rounded prices. The two collection channels are within one inquiry. They are not guaranteed independent validation samples. No source-specific town list or raw dispersion is available in this published table. Source differences alone cannot establish their cause or statistical significance.

Political and seasonal explanations remain hypotheses. The analysis does not measure real wages, household welfare, food intake or an expenditure-weighted food inflation rate. Do not equate this 1922 cost inquiry with the 1926 census in the course title.

The included presentation is a byte-for-byte copy of the user-uploaded 12-slide PowerPoint, with only its filename changed.

The chart label "Margarine, first grade" restores the grade visible in the scan. The searchable transcription shortens this item to "Margarine". No price values change.


Scan-based unit correction: the HTML gives Irish condensed milk as "lb."; printed page 7 gives "per lb. tin". The CSV uses "lb. tin" for this entry, as for imported condensed milk. Prices and all percentage changes are unaffected. The display label for first-grade margarine also follows the scan; the original item text remains unchanged.

The CSV for the official index is a small manual transcription of printed page 3: July 1914 = 100, March 1922 = 191.4, June 1922 = 185.2. prepare_data.py regenerates the food-price table only; it does not pretend to derive these index values from page 7.
