# -*- coding: utf-8 -*-
"""
Created on Thu Feb 12 21:15:02 2026

@author: Yuangga Rizky Illahi
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
import matplotlib.patches as mpatches

# ---------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------
file_path = r"D:\Pribadi\Berlari\RUNRUN.xlsx"
df = pd.read_excel(file_path)

df.columns = ["Day", "Month", "Year", "Distance", "Minute", "Second", "Elevation"]

# ---------------------------------------------------------
# 2. CREATE DATETIME COLUMN
# ---------------------------------------------------------
df["Date"] = pd.to_datetime(df[["Year", "Month", "Day"]].astype(str).agg("-".join, axis=1))
df = df.sort_values("Date")

# ---------------------------------------------------------
# 3. PACE IN SECONDS + MINUTES
# ---------------------------------------------------------
df["Pace_sec"] = df["Minute"] * 60 + df["Second"]
df["Pace_min_per_km"] = df["Pace_sec"] / 60

# ---------------------------------------------------------
# 4. WEEKLY METRICS
# ---------------------------------------------------------
df["Week"] = df["Date"].dt.isocalendar().week
df["Year_num"] = df["Date"].dt.year

weekly = df.groupby(["Year_num", "Week"]).agg(
    Weekly_Distance=("Distance", "sum"),
    Weekly_Avg_Pace=("Pace_min_per_km", "mean"),
    Weekly_Elevation=("Elevation", "sum")
).reset_index()

# ---------------------------------------------------------
# 5. PACE TREND WITH TRENDLINE
# ---------------------------------------------------------
plt.figure(figsize=(10,5))
plt.scatter(df["Date"], df["Pace_min_per_km"], label="Pace", color="blue")

# Trendline
x = df["Date"].map(pd.Timestamp.toordinal)
slope, intercept, r, p, stderr = linregress(x, df["Pace_min_per_km"])
plt.plot(df["Date"], intercept + slope * x, color="red", label="Trendline")

plt.title("Pace Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Pace (min/km)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# 6. WEEKLY MILEAGE TREND WITH INJURY RISK COLORS + TRENDLINE + LEGEND + CORRELATION
# ---------------------------------------------------------

# Compute ACWR for injury risk coloring
weekly["4wk_avg"] = weekly["Weekly_Distance"].rolling(4).mean()
weekly["AC_ratio"] = weekly["Weekly_Distance"] / weekly["4wk_avg"]

# Assign colors based on injury risk
colors = []
for ac in weekly["AC_ratio"]:
    if pd.isna(ac):
        colors.append("gray")      # not enough data yet
    elif ac > 1.5:
        colors.append("red")       # high injury risk
    elif ac > 1.3:
        colors.append("orange")    # elevated risk
    else:
        colors.append("green")     # safe zone

plt.figure(figsize=(12,6))
plt.bar(weekly.index, weekly["Weekly_Distance"], color=colors, alpha=0.85)

# Trendline
xw = weekly.index
slope_w, intercept_w, r_w, p_w, stderr_w = linregress(xw, weekly["Weekly_Distance"])
plt.plot(xw, intercept_w + slope_w * xw, color="black", linewidth=2, label="Trendline")

# Add correlation text inside the graph
corr_text = f"Distance Trend Correlation (r) = {r_w:.2f}"
plt.text(0.02, 0.95, corr_text, transform=plt.gca().transAxes,
         fontsize=12, color="black", bbox=dict(facecolor="white", alpha=0.7))

# Title and labels
plt.title("Weekly Mileage Trend with Injury Risk Highlighting")
plt.xlabel("Week Index")
plt.ylabel("Distance (km)")
plt.grid(True, axis="y")

# Add custom legend
legend_patches = [
    mpatches.Patch(color="green",  label="Safe Load (ACWR 0.8–1.3)"),
    mpatches.Patch(color="orange", label="Elevated Risk (ACWR 1.3–1.5)"),
    mpatches.Patch(color="red",    label="High Risk (ACWR > 1.5)"),
    mpatches.Patch(color="gray",   label="Insufficient Data")
]

plt.legend(handles=legend_patches + [plt.Line2D([], [], color='black', label='Trendline')],
           loc="upper left")

plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# 7. ELEVATION VS PACE WITH REGRESSION LINE
# ---------------------------------------------------------
plt.figure(figsize=(8,6))
plt.scatter(df["Elevation"], df["Pace_min_per_km"], alpha=0.7, label="Data")

# Regression line
slope_e, intercept_e, r_e, p_e, stderr_e = linregress(df["Elevation"], df["Pace_min_per_km"])
x_vals = np.linspace(df["Elevation"].min(), df["Elevation"].max(), 100)
plt.plot(x_vals, intercept_e + slope_e * x_vals, color="red", label="Trendline")

plt.title("Elevation Gain vs Pace")
plt.xlabel("Elevation Gain (m)")
plt.ylabel("Pace (min/km)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# 8. CORRELATIONS
# ---------------------------------------------------------
corr_elev_pace = df["Elevation"].corr(df["Pace_min_per_km"])
corr_dist_pace = df["Distance"].corr(df["Pace_min_per_km"])

# ---------------------------------------------------------
# 9. PRINT EVALUATION SUMMARY
# ---------------------------------------------------------
print("\n==================== EVALUATION SUMMARY ====================\n")

# Pace trend
if slope < 0:
    print(f"✔ Pace is improving (trendline slope = {slope:.4f} min/km per day).")
else:
    print(f"⚠ Pace is slowing slightly (trendline slope = {slope:.4f} min/km per day).")

# Mileage trend
if slope_w > 0:
    print(f"✔ Weekly mileage is increasing (trendline slope = {slope_w:.2f} km/week).")
else:
    print(f"⚠ Weekly mileage is decreasing (trendline slope = {slope_w:.2f} km/week).")

# Elevation impact
print(f"Elevation–pace correlation: {corr_elev_pace:.2f}")

# Injury risk (AC ratio)
latest_ac = weekly["AC_ratio"].iloc[-1]
if latest_ac > 1.5:
    print(f"⚠ Injury risk HIGH — AC ratio = {latest_ac:.2f} (too much increase).")
elif latest_ac > 1.3:
    print(f"• Injury risk elevated — AC ratio = {latest_ac:.2f}.")
elif latest_ac < 0.8:
    print(f"• Training load dropping — AC ratio = {latest_ac:.2f}.")
else:
    print(f"✔ Training load balanced — AC ratio = {latest_ac:.2f}.")

print("\n============================================================\n")