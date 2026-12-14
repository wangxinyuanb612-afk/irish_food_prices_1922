"""Compare published Irish food prices, March to June 1922, without an API."""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

BASE = Path(__file__).resolve().parent
OUT = BASE / "results"
OUT.mkdir(exist_ok=True)
data = pd.read_csv(BASE / "data" / "food_prices_1922.csv")
price_cols = [f"{date}_{source}" for date in ("jul1914", "mar1922", "jun1922") for source in ("po", "other")]
data[price_cols] = data[price_cols].apply(pd.to_numeric, errors="raise")
assert len(data) == 24 and data["item"].is_unique, "Check the 24 food entries on page 7."
assert data[price_cols].notna().all().all(), "A price is missing."
assert (data[price_cols] > 0).all().all(), "Prices must be positive."

def direction(value):
    if value > 0:
        return "Rise"
    if value < 0:
        return "Fall"
    return "Unchanged"

for source in ("po", "other"):
    march = data[f"mar1922_{source}"]
    june = data[f"jun1922_{source}"]
    data[f"change_{source}_pct"] = (june / march - 1) * 100
    data[f"direction_{source}"] = (june - march).apply(direction)
    data[f"above1914_{source}_pct"] = (june / data[f"jul1914_{source}"] - 1) * 100

data["same_direction"] = data["direction_po"] == data["direction_other"]
different = data.loc[~data["same_direction"]].copy()
counts = pd.DataFrame({source: data[f"direction_{source}"].value_counts() for source in ("po", "other")})
counts = counts.reindex(["Fall", "Unchanged", "Rise"]).fillna(0).astype(int)
cross = pd.crosstab(data["direction_po"], data["direction_other"])
data.to_csv(OUT / "calculated_prices.csv", index=False, encoding="utf-8-sig")
different.to_csv(OUT / "source_disagreements.csv", index=False, encoding="utf-8-sig")
counts.to_csv(OUT / "direction_counts.csv", index_label="direction")
cross.to_csv(OUT / "direction_crosstab.csv")

official = pd.read_csv(BASE / "data" / "official_cost_of_living.csv").set_index("period")
official_change = (official.loc["June 1922", "official_index"] / official.loc["March 1922", "official_index"] - 1) * 100
summary = {"entries": len(data), "same_direction": int(data["same_direction"].sum()),
           "different_direction": len(different), "fall_in_both": int(((data.direction_po == "Fall") & (data.direction_other == "Fall")).sum()),
           "rise_in_both": int(((data.direction_po == "Rise") & (data.direction_other == "Rise")).sum()),
           "above1914_in_both": int(((data.above1914_po_pct > 0) & (data.above1914_other_pct > 0)).sum()),
           "official_change_pct": float(official_change)}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

# Use Times New Roman when installed, with a serif fallback on other systems.
fonts = {font.name for font in font_manager.fontManager.ttflist}
family = "Times New Roman" if "Times New Roman" in fonts else "Liberation Serif" if "Liberation Serif" in fonts else "DejaVu Serif"
plt.rcParams.update({"font.family": family, "font.size": 12, "axes.spines.top": False, "axes.spines.right": False})
green, brown, cream = "#446A57", "#AE7049", "#F6F1E8"
ranked = data.sort_values("change_po_pct")
fig, ax = plt.subplots(figsize=(11, 10), layout="constrained")
colours = [green if value < 0 else brown if value > 0 else "#A8B49A" for value in ranked.change_po_pct]
bars = ax.barh(ranked.label, ranked.change_po_pct, color=colours)
ax.bar_label(bars, labels=[f"{v:+.1f}%" for v in ranked.change_po_pct], padding=4, fontsize=11)
ax.axvline(0, color="#555555", linewidth=0.8)
ax.set(xlim=(-28, 38), xlabel="Price change, March to June 1922 (%)", title="Most quoted food prices fell in the Post Office series")
ax.grid(axis="x", alpha=0.15)
ax.set_axisbelow(True)
fig.savefig(OUT / "01_price_changes_po.png", dpi=220)
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 6), layout="constrained")
positions = list(range(len(different)))
ax.barh([p - 0.18 for p in positions], different.change_po_pct, height=0.34, color=green, label="Post Office")
ax.barh([p + 0.18 for p in positions], different.change_other_pct, height=0.34, color=brown, label="Labour and Local Government")
ax.set_yticks(positions, different.label)
ax.axvline(0, color="#555555", linewidth=0.8)
ax.set(xlabel="Price change, March to June 1922 (%)", title="Seven entries receive different direction classifications")
ax.legend(frameon=False, loc="lower right")
ax.grid(axis="x", alpha=0.15)
ax.set_axisbelow(True)
fig.savefig(OUT / "02_source_comparison.png", dpi=220)
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5.5), layout="constrained")
counts.rename(columns={"po": "Post Office", "other": "Labour and Local Government"}).plot.bar(ax=ax, color=[green, brown], rot=0)
for container in ax.containers:
    ax.bar_label(container, padding=3)
ax.set(xlabel="Direction in the published prices", ylabel="Number of entries out of 24", ylim=(0, 20), title="The overall pattern appears in both series")
ax.legend(frameon=False)
fig.savefig(OUT / "03_direction_counts.png", dpi=220)
plt.close(fig)

print("IRISH FOOD PRICES, MARCH TO JUNE 1922")
print(f"Checked {len(data)} entries and {len(data) * len(price_cols)} price values.")
print(counts.to_string())
print(f"Same direction: {summary['same_direction']}/24. Different classification: {len(different)}/24.")
print(f"Fall in both: {summary['fall_in_both']}/24. Rise in both: {summary['rise_in_both']}/24.")
print(f"June above July 1914 in both series: {summary['above1914_in_both']}/24.")
print(f"Published overall cost-of-living index, March to June: {official_change:.2f}%.")
print(f"Results: {OUT}")
