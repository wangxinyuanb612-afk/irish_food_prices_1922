"""Recreate the 24-entry CSV from the included historical HTML transcription."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
LABELS = [
    "Beef", "Mutton", "Pork chops", "Pork sausages", "Bacon", "Creamery butter",
    "Farmers butter", "Cheese", "Margarine, first grade", "Margarine, second grade",
    "Lard", "Fresh milk", "Irish condensed milk", "Imported condensed milk",
    "Eggs, first grade", "Bread", "Household flour", "Oatmeal", "Rice", "Old potatoes",
    "Best tea", "Cheapest tea", "White sugar", "Jam",
]

def extract_prices():
    tables = pd.read_html(BASE / "source" / "report_1922.html")
    table = tables[1]
    first = table.index[table[0].eq("FOOD.")][0] + 1
    last = table.index[table[0].eq("CLOTHING.")][0]
    prices = table.iloc[first:last].copy().reset_index(drop=True)
    prices.columns = ["item", "unit", "jul1914_po", "jul1914_other",
                      "mar1922_po", "mar1922_other", "jun1922_po", "jun1922_other"]
    assert len(prices) == 24, "Expected the 24 food entries on printed page 7."
    for column in prices.columns[2:]:
        prices[column] = pd.to_numeric(prices[column], errors="raise")
    # The scan specifies a one-pound tin for both condensed-milk entries.
    prices.loc[prices["item"].eq("Condensed Milk, Irish"), "unit"] = "lb. tin"
    prices.insert(1, "label", LABELS)
    prices["source_page"] = 7
    return prices

if __name__ == "__main__":
    destination = BASE / "data" / "food_prices_1922.csv"
    destination.parent.mkdir(exist_ok=True)
    prices = extract_prices()
    prices.to_csv(destination, index=False, encoding="utf-8-sig")
    print(f"Prepared {len(prices)} entries and {len(prices) * 6} price values.")
    print("Source: printed page 7, via the included HTML transcription.")
    print("One unit and one display label follow the scan; see SOURCES.md.")
    print(f"CSV: {destination}")
