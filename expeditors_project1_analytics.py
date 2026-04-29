"""Expeditors Canada - Project 1: Freight Rate Trend Analysis FAK/NAC — Ocean vs Air Cost per kg | Seed 1006"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(1006)
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

n_months = 24
months = np.arange(1, n_months + 1)
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"] * 2

# --- Ocean vs Air freight cost per kg (Canada-Asia trade lane) ---
ocean_cost = rng.normal(0.85, 0.12, n_months)   # USD/kg ocean FCL
air_cost   = rng.normal(4.20, 0.45, n_months)   # USD/kg air cargo
ocean_cost[7]  = 1.18   # Trans-Pacific congestion spike Aug
ocean_cost[8]  = 1.09   # continued
air_cost[5]    = 5.10   # mid-year peak
air_cost[11]   = 5.42   # Q4 air surge
ocean_cost = np.clip(ocean_cost, 0.55, 1.35)
air_cost   = np.clip(air_cost, 3.20, 5.80)

# --- Total transit days: ocean departure to CBSA customs release ---
transit_days = rng.normal(28.5, 2.8, n_months)
transit_days = np.clip(transit_days, 22, 38)
transit_days[7]  = 36.2   # congestion peak
transit_days[8]  = 34.8

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

# --- Left subplot: Ocean vs Air freight rate ---
ax1 = axes[0]
ax1.set_facecolor(LGREY)
ax1.plot(months, ocean_cost, color=NAVY, linewidth=2.0, marker="o", markersize=4, label="Ocean FCL (USD/kg)")
ax1.plot(months, air_cost,   color=TEAL, linewidth=2.0, marker="^", markersize=4, label="Air Cargo (USD/kg)")
ax1_r = ax1.twinx()
ax1_r.fill_between(months, 0, air_cost - ocean_cost, alpha=0.12, color=AMBER, label="Cost Premium (Air-Ocean)")
ax1_r.set_ylabel("Air-Ocean Premium (USD/kg)", fontsize=8, color=AMBER)
ax1_r.tick_params(axis="y", labelcolor=AMBER, labelsize=7)
ax1_r.set_ylim(0, 8)
ax1.set_title("Ocean vs Air Freight Rate per kg - Canada-Asia Lane (24 mo.)", fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=9, color=SLATE)
ax1.set_ylabel("USD per kg", fontsize=9, color=SLATE)
ax1.set_xticks(months[::2])
ax1.set_xticklabels(month_labels[::2], fontsize=7, color=SLATE)
ax1.annotate("Trans-Pac\nspike $1.18/kg", xy=(8, ocean_cost[7]), xytext=(5, 1.28),
             arrowprops=dict(arrowstyle="->", color=RED), fontsize=7.5, color=RED)
ax1.annotate("Q4 air\nsurge $5.42", xy=(12, air_cost[11]), xytext=(14, 5.55),
             arrowprops=dict(arrowstyle="->", color=RED), fontsize=7.5, color=RED)
lines1, lbl1 = ax1.get_legend_handles_labels()
ax1.legend(lines1, lbl1, fontsize=8, loc="upper left")
ax1.grid(alpha=0.30, color=SLATE)
ax1.set_xlim(0.5, 24.5)

# --- Right subplot: Total transit time ocean ---
ax2 = axes[1]
ax2.set_facecolor(LGREY)
ax2.bar(months, transit_days, color=NAVY, alpha=0.75, width=0.7, label="Avg Transit + Clearance Days")
ax2.axhline(30.0, color=AMBER, linewidth=2.0, linestyle="--", label="Target: 30 days")
ax2.axhline(35.0, color=RED, linewidth=1.4, linestyle=":", label="Alert: 35 days")
ax2.set_title("Average Total Transit Time (Days) - Ocean Canada-Asia", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=9, color=SLATE)
ax2.set_ylabel("Days (Departure to Release)", fontsize=9, color=SLATE)
ax2.set_xticks(months[::2])
ax2.set_xticklabels(month_labels[::2], fontsize=7, color=SLATE)
ax2.annotate("Port congestion\n36.2 days", xy=(8, transit_days[7]), xytext=(10, 37),
             arrowprops=dict(arrowstyle="->", color=RED), fontsize=7.5, color=RED)
ax2.legend(fontsize=8)
ax2.grid(axis="y", alpha=0.30, color=SLATE)
ax2.set_xlim(0.5, 24.5)
ax2.set_ylim(18, 42)

plt.tight_layout(pad=1.2)
plt.savefig(os.path.join(os.path.dirname(__file__), "chart_p1.png"), dpi=150, bbox_inches="tight")
plt.close()
print("chart_p1.png saved.")
