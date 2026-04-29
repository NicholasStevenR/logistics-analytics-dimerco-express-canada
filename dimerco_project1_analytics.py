"""
Dimerco Express Canada — Project 1
Taiwan-Canada Air Freight: LCC Consolidation vs. Spot Rate & Transit Time
Chart Pair B | Seed 1040
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1040)
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
months = np.arange(1, 25)

consolidation = rng.uniform(3.60, 4.10, 24)
spot_air      = rng.uniform(3.40, 4.50, 24)
spot_air[8]   = 6.80
spot_air[9]   = 6.20
spot_air[20]  = 6.50
spot_air[21]  = 5.90

quarters      = np.arange(1, 9)
transit_air   = rng.uniform(2.8, 3.4, 8)
transit_ocean = rng.uniform(22, 26, 8)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor(LGREY)

ax1.plot(months, consolidation, color=TEAL, linewidth=2.2, label="LCC Consolidation Rate")
ax1.plot(months, spot_air,      color=RED,  linewidth=1.8, linestyle='--', label="Spot Air Rate")
ax1.fill_between(months, consolidation, spot_air,
                 where=(spot_air > consolidation), alpha=0.1, color=RED, label="Spot Premium")
ax1.set_ylabel("Freight Rate (USD / kg)", fontsize=8)
ax1.set_xlabel("Month", fontsize=8)
ax1.set_title("Taiwan-Canada Air Freight: LCC vs. Spot Rate", fontsize=10, color=NAVY, fontweight='bold')
ax1.legend(fontsize=8)
ax1.annotate("Sept Y1: USD 6.80/kg\nTyphoon Season Surge",
             xy=(9, 6.80), xytext=(5.5, 6.50),
             arrowprops=dict(arrowstyle='->', color=RED), fontsize=7, color=RED)
ax1.set_ylim(2.5, 8.0)

x = np.arange(1, 9)
w = 0.35
ax2_twin = ax2.twinx()
ax2.bar(x - w/2, transit_air,   w, color=RED,  alpha=0.8, label="Air Transit (days)")
ax2.bar(x + w/2, transit_ocean, w, color=NAVY, alpha=0.8, label="Ocean Transit (days)")
ax2.set_ylabel("Air Transit (Days)", fontsize=8, color=RED)
ax2.set_xlabel("Quarter", fontsize=8)
ax2.set_title("Quarterly Transit Time: Air vs. Ocean", fontsize=10, color=NAVY, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels([("Q%d" % i) for i in range(1, 9)], fontsize=8)
ax2.set_ylim(0, 7)
ax2_twin.set_ylim(0, 35)
ax2_twin.set_ylabel("Ocean Transit (Days)", fontsize=8, color=NAVY)
lines1, labels1 = ax2.get_legend_handles_labels()
ax2.legend(lines1, labels1, fontsize=8, loc='upper right')

for ax in (ax1, ax2):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
