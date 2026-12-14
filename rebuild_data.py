"""Check every original item, unit and price against the included transcription."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
table = pd.read_html(BASE / "source" / "report_1922.html")[1]
first = table.index[table[0].eq("FOOD.")][0] + 1
last = table.index[table[0].eq("CLOTHING.")][0]
raw = table.iloc[first:last].copy().reset_index(drop=True)
raw.columns = ["item", "unit", "jul1914_po", "jul1914_other", "mar1922_po",
               "mar1922_other", "jun1922_po", "jun1922_other"]
for column in raw.columns[2:]:
    raw[column] = pd.to_numeric(raw[column], errors="raise")
csv = pd.read_csv(BASE / "data" / "food_prices_1922.csv")
numeric = list(raw.columns[2:])
pd.testing.assert_frame_equal(raw[["item"] + numeric], csv[["item"] + numeric], check_dtype=False)
unit_difference = raw["unit"] != csv["unit"]
assert raw.loc[unit_difference, "item"].tolist() == ["Condensed Milk, Irish"]
assert csv.loc[unit_difference, "unit"].tolist() == ["lb. tin"]
print("Verified all 24 original item labels and all 144 prices against the HTML.")
print("One unit follows the scan: Irish condensed milk, per one-pound tin.")
print("Use source/Price_Table_Page_7.png to inspect the printed evidence.")
