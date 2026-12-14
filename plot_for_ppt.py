"""Run the analysis and export PNG figures sized for PowerPoint slides."""
from pathlib import Path
import runpy
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

BASE = Path(__file__).resolve().parent
analysis = runpy.run_path(str(BASE / "price_analysis.py"))
data, counts = analysis["data"], analysis["counts"]
OUT = BASE / "results" / "ppt_images"
OUT.mkdir(exist_ok=True)
GREEN, BROWN, CREAM, INK = "#446A57", "#AE7049", "#F6F1E8", "#263F36"
plt.rcParams.update({"font.size": 14, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": "#B6BCAD"})

def prepare(ax):
    ax.set_facecolor(CREAM)
    ax.grid(axis="x", color="#DADBCF", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}%"))

def save(fig, name):
    fig.savefig(OUT / name, dpi=220, facecolor=CREAM)
    plt.close(fig)

def signed(value):
    return "0.0%" if value == 0 else f"{value:+.1f}%"

# Two panels preserve all 24 entries while keeping the text readable on a slide.
ranked = data.sort_values("change_po_pct", ascending=False, kind="stable")
fig, axes = plt.subplots(1, 2, figsize=(14, 5.7), layout="constrained")
for panel, ax in enumerate(axes):
    rows = ranked.iloc[panel * 12:(panel + 1) * 12]
    values = rows.change_po_pct
    bars = ax.barh(rows.label, values, color=[GREEN if v < 0 else BROWN for v in values])
    ax.invert_yaxis()
    ax.bar_label(bars, labels=[signed(v) for v in values], padding=3, fontsize=11)
    prepare(ax)
    ax.axvline(0, color="#7C8578", linewidth=0.8)
    ax.set(xlim=(-28, 38), xlabel="March to June 1922")
    ax.xaxis.set_major_locator(MultipleLocator(20))
    ax.tick_params(axis="y", labelsize=12)
save(fig, "01_food_price_changes.png")

# Keep both collection channels separate for the seven disagreements.
different = data.loc[~data.same_direction]
fig, ax = plt.subplots(figsize=(14, 5.7), layout="constrained")
positions = list(range(len(different)))
for offset, source, colour, label in [(-0.18, "po", GREEN, "Post Office"),
                                     (0.18, "other", BROWN, "Labour / Local Government")]:
    values = different[f"change_{source}_pct"]
    bars = ax.barh([p + offset for p in positions], values, height=0.33, color=colour, label=label)
    ax.bar_label(bars, labels=[signed(v) for v in values], padding=4, fontsize=12)
ax.set_yticks(positions, different.label)
ax.invert_yaxis()
prepare(ax)
ax.axvline(0, color="#7C8578", linewidth=0.8)
ax.set(xlim=(-15, 11), xlabel="Price change, March to June 1922")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2)
save(fig, "02_source_comparison.png")

# An additional overview is available for explaining the category counts.
fig, ax = plt.subplots(figsize=(12, 6), layout="constrained")
counts.rename(columns={"po": "Post Office", "other": "Labour / Local Government"}).plot.bar(
    ax=ax, color=[GREEN, BROWN], rot=0)
ax.set_facecolor(CREAM)
for bars in ax.containers:
    ax.bar_label(bars, padding=4)
ax.set(xlabel="Direction in the published prices", ylabel="Number of entries out of 24", ylim=(0, 20))
ax.yaxis.set_major_locator(MultipleLocator(5))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
save(fig, "03_direction_counts.png")

# Four illustrative entries for the optional pre-war comparison slide.
examples = data[data.item.isin(["Milk, Fresh", "Bread", "Tea, Cheapest", "Potatoes, old"])]
fig, ax = plt.subplots(figsize=(14, 5.7), layout="constrained")
positions = list(range(len(examples)))
for offset, source, colour, label in [(-0.18, "po", GREEN, "Post Office"),
                                     (0.18, "other", BROWN, "Labour / Local Government")]:
    values = examples[f"above1914_{source}_pct"]
    bars = ax.barh([p + offset for p in positions], values, height=0.33, color=colour, label=label)
    ax.bar_label(bars, labels=[signed(v) for v in values], padding=4, fontsize=12)
ax.set_yticks(positions, examples.label)
ax.invert_yaxis()
prepare(ax)
ax.set(xlim=(0, 230), xlabel="Price change, July 1914 to June 1922")
ax.xaxis.set_major_locator(MultipleLocator(50))
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2)
save(fig, "04_prewar_comparison.png")
print(f"PowerPoint PNG images: {OUT}")
