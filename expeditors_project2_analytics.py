"""Expeditors Canada - Project 2: Incoterms 2020 Portfolio Mix & Modal Split Growth | Seed 1007"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(1007)
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

n_months = 24
months = np.arange(1, n_months + 1)
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"] * 2

# --- Incoterms mix by quarter (stacked bar) ---
quarters = ["Q1 Yr1", "Q2 Yr1", "Q3 Yr1", "Q4 Yr1", "Q1 Yr2", "Q2 Yr2", "Q3 Yr2", "Q4 Yr2"]
n_q = len(quarters)
fob_cnt  = rng.integers(80, 160, n_q)
cif_cnt  = rng.integers(50, 110, n_q)
exw_cnt  = rng.integers(20,  60, n_q)
ddp_cnt  = rng.integers(30,  90, n_q)
fca_cnt  = rng.integers(15,  50, n_q)
oth_cnt  = rng.integers(5,   25, n_q)
# Q4 uplift (peak season)
fob_cnt[3] = 175; fob_cnt[7] = 182
ddp_cnt[3] = 98;  ddp_cnt[7] = 104

# --- Modal split over 24 months ---
ocean_m  = rng.integers(80, 200, n_months)
air_m    = rng.integers(30, 100, n_months) + (months * 1.5).astype(int)
ground_m = rng.integers(20,  60, n_months)
intermod = rng.integers(8,   35, n_months)

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Left subplot: Incoterms stacked bar by quarter ---
ax1 = axes[0]
ax1.set_facecolor(LGREY)
x_q = np.arange(n_q)
ax1.bar(x_q, fob_cnt, color=NAVY,  alpha=0.85, label="FOB")
ax1.bar(x_q, cif_cnt, bottom=fob_cnt, color=TEAL, alpha=0.85, label="CIF")
ax1.bar(x_q, ddp_cnt, bottom=fob_cnt+cif_cnt, color=AMBER, alpha=0.85, label="DDP")
ax1.bar(x_q, exw_cnt, bottom=fob_cnt+cif_cnt+ddp_cnt, color=SLATE, alpha=0.85, label="EXW")
ax1.bar(x_q, fca_cnt, bottom=fob_cnt+cif_cnt+ddp_cnt+exw_cnt, color=RED, alpha=0.75, label="FCA")
ax1.bar(x_q, oth_cnt, bottom=fob_cnt+cif_cnt+ddp_cnt+exw_cnt+fca_cnt, color="#78909C", alpha=0.75, label="Other")
ax1.set_title("Incoterms 2020 Mix by Quarter - Expeditors Canada Portfolio", fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Quarter", fontsize=9, color=SLATE)
ax1.set_ylabel("Shipment Count", fontsize=9, color=SLATE)
ax1.set_xticks(x_q)
ax1.set_xticklabels(quarters, rotation=30, ha="right", fontsize=7.5, color=SLATE)
ax1.legend(fontsize=7.5, loc="upper left")
ax1.grid(axis="y", alpha=0.30, color=SLATE)

# --- Right subplot: Modal split stacked area ---
ax2 = axes[1]
ax2.set_facecolor(LGREY)
ax2.stackplot(months,
    ocean_m, air_m, ground_m, intermod,
    labels=["Ocean FCL/LCL", "Air Cargo", "Ground/Road", "Intermodal"],
    colors=[NAVY, TEAL, AMBER, SLATE], alpha=0.82)
ax2.set_title("Modal Split by Volume - 24 Month Growth Trend", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=9, color=SLATE)
ax2.set_ylabel("Shipment Units", fontsize=9, color=SLATE)
ax2.set_xticks(months[::2])
ax2.set_xticklabels(month_labels[::2], fontsize=7, color=SLATE)
ax2.annotate(
    "Air cargo\n+1.5 units/mo trend",
    xy=(22, int(ocean_m[21] + air_m[21])),
    xytext=(15, int(ocean_m[21] + air_m[21]) + 20),
    arrowprops=dict(arrowstyle="->", color=RED),
    fontsize=7.5, color=RED
)
ax2.legend(fontsize=7.5, loc="upper left")
ax2.grid(alpha=0.30, color=SLATE)
ax2.set_xlim(0.5, 24.5)

plt.tight_layout(pad=1.2)
plt.savefig(os.path.join(os.path.dirname(__file__), "chart_p2.png"), dpi=150, bbox_inches="tight")
plt.close()
print("chart_p2.png saved.")
