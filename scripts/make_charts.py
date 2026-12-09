"""Static figures for the report package (print / DOCX / PDF).

Usage: python scripts/make_charts.py   ->  reports/figures/fig*.png
Every value is copied from a cited claim in data/claims.csv (IDs in each caption).
Palette: reference categorical slots 1-2 (#257de0, #f47230); text #191919 / #666666.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "reports", "figures")
os.makedirs(OUT, exist_ok=True)
S1, S2, TXT, TXT2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
                     "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "text.color": TXT, "axes.spines.top": False, "axes.spines.right": False})


def finish(fig, ax, name, title, note):
    fig.text(0.01, 0.985, title, fontsize=12, fontweight="bold", color=TXT, ha="left", va="top")
    fig.text(0.01, 0.01, note, fontsize=7.5, color=TXT2, ha="left", va="bottom", wrap=True)
    h = fig.get_size_inches()[1]
    fig.tight_layout(rect=(0, 0.45 / h, 1, 1 - 0.45 / h))
    fig.savefig(os.path.join(OUT, name), dpi=200, facecolor="white")
    plt.close(fig)


def hbar(name, labels, values, fmt, title, note, xlabel):
    fig, ax = plt.subplots(figsize=(7, 0.55 * len(labels) + 1.6))
    y = range(len(labels))[::-1]
    ax.barh(list(y), values, color=S1, height=0.6, edgecolor="white", linewidth=2)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels)
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.set_xlabel(xlabel)
    for yi, v in zip(y, values):
        ax.text(v, yi, " " + fmt(v), va="center", fontsize=9, color=TXT)
    ax.set_xlim(0, max(values) * 1.18)
    finish(fig, ax, name, title, note)


# Fig 1: estimated users by substance, 2025 (lakh)
hbar("fig1_users_by_substance_2025.png", ["Cannabis", "Yaba (methamphetamine)", "Alcohol", "People who inject drugs"],
     [61.0, 22.92, 20.20, 0.39], lambda v: f"{v:g} lakh",
     "Estimated people who use each substance, Bangladesh, 2025",
     "NSUM national estimation, fieldwork Feb-Jun 2025, national (not Dhaka); categories overlap. "
     "Claims A1-C007, A1-C009, A1-C011, A1-C012 (press-relayed; primary report unpublished).", "lakh people (1 lakh = 100,000)")

# Fig 2: divisional prevalence 2025
hbar("fig2_divisional_prevalence_2025.png", ["Mymensingh", "Rangpur", "Chattogram", "Khulna", "Rajshahi"],
     [6.02, 6.00, 5.50, 4.08, 2.72], lambda v: f"{v:.2f}%",
     "Any-drug prevalence by division, 2025",
     "Division population base not published; Dhaka, Sylhet and Barishal rates not published "
     "(Dhaka division count 22,87,970). Divisional, not city, figures. Claim A1-C017.", "% of division population")

# Fig 3: yaba seizures (enforcement indicator)
years = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
vals = [20, 29.5, 40, 53, 30, 36, 53.1, 45.87, 42.9, 22.8, 43.5]
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(years, vals, color=S1, linewidth=2, marker="o", markersize=5)
ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.set_ylim(0, 60)
ax.set_ylabel("million pills seized"); ax.set_xticks(years); ax.tick_params(axis="x", labelsize=8)
for x, v in [(2018, 53), (2024, 22.8), (2025, 43.5)]:
    ax.annotate(f"{v:g}m", (x, v), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5)
ax.axvline(2018.4, color=TXT2, linewidth=0.8, linestyle=":")
ax.text(2018.5, 6, "May 2018 anti-drug campaign", fontsize=7.5, color=TXT2)
finish(fig, ax, "fig3_yaba_seizures.png", "Yaba seizures, Bangladesh, 2015-2025 (enforcement indicator)",
       "Seizures measure enforcement activity and consignment size, not drug use; never combine with prevalence. "
       "Sources A1-S12, A1-S13, A1-S16, A1-S17, A1-S18, A1-S19; 2022 value per X-007.")

# Fig 4: treated in government vs private facilities
fig, ax = plt.subplots(figsize=(7, 3.4))
import numpy as np
x = np.arange(2); w = 0.36
gov, priv = [13024, 7159], [26052, 32482]
b1 = ax.bar(x - w / 2 - 0.01, gov, w, color=S1, label="Government centres")
b2 = ax.bar(x + w / 2 + 0.01, priv, w, color=S2, label="Private facilities")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height(), f"{int(b.get_height()):,}", ha="center", va="bottom", fontsize=8.5)
ax.set_xticks(x); ax.set_xticklabels(["2024", "2025"]); ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_ylabel("people treated"); ax.legend(frameon=False, loc="upper left")
finish(fig, ax, "fig4_treatment_public_private.png", "People treated for drug use, by sector, 2024-2025",
       "DNC data relayed by press; may count episodes rather than people. Against ~8.2 million estimated users. Claim A8-C011.")

# Fig 5: Dhaka seller sample composition
hbar("fig5_seller_sample.png", ["Primary education or less", "Women", "Living on the street", "Children aged 12-15", "Men", "Sex work (all women)"],
     [55.7, 47.3, 28.6, 27.4, 25.3, 24.7], lambda v: f"{v:.1f}%",
     "Profile of 1,016 people involved in drug selling, Dhaka, 2023-24",
     "Snowball sample of the street-level trade (PLOS ONE, doi:10.1371/journal.pone.0349429): describes this sample only, "
     "not Dhaka's sellers or users. Claims A2-C003, A2-C004, A2-C006, A2-C007, A2-C008.", "% of 1,016")

# Fig 6: first-use reasons, AMIC multi-response
hbar("fig6_first_use_reasons.png", ["Curiosity", "Peer pressure", "Failure at love", "To reduce depression", "Unemployment"],
     [70.6, 40.4, 13.0, 11.4, 2.2], lambda v: f"{v:.1f}%",
     "Reasons given for first drug use, 911 treatment patients",
     "Multi-response item, 138 licensed centres (AMIC survey); ranking depends on question format (X-027). "
     "Claims A3-C001, A3-C002, A3-C003, A3-C004.", "% of 911 patients (multiple responses)")
print("figures written to", OUT)
