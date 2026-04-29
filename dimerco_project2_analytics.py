"""
Dimerco Express Canada — Project 2
Cargo Insurance Claim Rate & Loss Ratio by Origin Country — Taiwan Typhoon Season
Chart Pair F | Seed 1041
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

rng = np.random.default_rng(1041)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
months = np.arange(1, 25)

claim_rate = rng.uniform(1.3, 2.1, 24)
claim_rate[8]  = 5.4
claim_rate[9]  = 4.6
claim_rate[20] = 5.1
claim_rate[21] = 4.3

origins     = ["Taiwan", "China", "Korea", "Japan", "SE Asia"]
loss_ratio  = [0.71, 0.58, 0.52, 0.38, 0.60]
loss_target = [0.62, 0.55, 0.50, 0.42, 0.55]
colors_bar  = [RED if lr > lt else TEAL for lr, lt in zip(loss_ratio, loss_target)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor(LGREY)

ax1.plot(months, claim_rate, color=NAVY, linewidth=2, marker='o', markersize=4)
ax1.axhline(2.0, color=TEAL, linestyle='--', linewidth=1.2, label="2.0% ICC Target")
ax1.axhspan(4.5, 6.5, color=RED, alpha=0.07)
ax1.set_ylabel("Cargo Claim Rate (%)", fontsize=8)
ax1.set_xlabel("Month", fontsize=8)
ax1.set_title("Monthly Cargo Claim Rate", fontsize=10, color=NAVY, fontweight='bold')
ax1.set_ylim(0, 6.5)
ax1.legend(fontsize=8)
ax1.annotate("Sept Y1: 5.4%\nTaiwan Typhoon\nSeason",
             xy=(9, 5.4), xytext=(11.5, 5.9),
             arrowprops=dict(arrowstyle='->', color=RED), fontsize=7, color=RED)
ax1.annotate("Sept Y2: 5.1%",
             xy=(21, 5.1), xytext=(17.5, 5.8),
             arrowprops=dict(arrowstyle='->', color=RED), fontsize=7, color=RED)

x = np.arange(len(origins))
ax2.bar(x, loss_ratio, color=colors_bar, alpha=0.85, edgecolor='white', linewidth=0.5, label="Actual Loss Ratio")
ax2.plot(x, loss_target, color=SLATE, linestyle='--', marker='D', markersize=5, linewidth=1.5, label="Target Loss Ratio")
ax2.set_xticks(x)
ax2.set_xticklabels(origins, fontsize=8.5)
ax2.set_ylabel("Loss Ratio", fontsize=8)
ax2.set_title("Loss Ratio by Origin Country vs. Target", fontsize=10, color=NAVY, fontweight='bold')
ax2.legend(fontsize=8)
ax2.annotate("Taiwan: 0.71\nhighest typhoon\nexposure",
             xy=(0, 0.71), xytext=(1.3, 0.74),
             arrowprops=dict(arrowstyle='->', color=RED), fontsize=7, color=RED)
ax2.set_ylim(0, 0.90)

for ax in (ax1, ax2):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

ax1.set_xticks(np.arange(1, 25, 2))
plt.tight_layout()
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
