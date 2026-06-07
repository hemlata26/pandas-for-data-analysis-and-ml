# ============================================================
# 17_data_visualization.py
# Topic: Built-in Pandas plotting + Matplotlib integration
# ============================================================

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")   # non-interactive backend (works without display)
import matplotlib.pyplot as plt
import os

print("=" * 55)
print("  Data Visualization with Pandas + Matplotlib")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
df["month"]   = df["date"].dt.strftime("%b")
emp = pd.read_csv("employee_data.csv")

OUT = "."  # save charts here

# ============================================================
#  1. Line Chart — Revenue Over Time
# ============================================================
print("\n--- Line Chart: Revenue Over Time ---")

daily_rev = df.set_index("date")["revenue"].resample("W").sum()

fig, ax = plt.subplots(figsize=(10, 4))
daily_rev.plot(ax=ax, kind="line", color="steelblue",
               marker="o", markersize=4, linewidth=2)
ax.set_title("Weekly Revenue Trend — 2024", fontsize=14, fontweight="bold")
ax.set_xlabel("Date")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("chart_01_line_revenue.png", dpi=80)
plt.close()
print("Saved: chart_01_line_revenue.png")

# ============================================================
#  2. Bar Chart — Revenue by Region
# ============================================================
print("--- Bar Chart: Revenue by Region ---")

region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 4))
colors = ["#2196F3","#4CAF50","#FF9800","#F44336"]
bars = ax.bar(region_rev.index, region_rev.values, color=colors, edgecolor="white")

# Add value labels on bars
for bar, val in zip(bars, region_rev.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
            f"${val:,.0f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

ax.set_title("Total Revenue by Region", fontsize=14, fontweight="bold")
ax.set_xlabel("Region")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("chart_02_bar_region.png", dpi=80)
plt.close()
print("Saved: chart_02_bar_region.png")

# ============================================================
#  3. Horizontal Bar — Salesperson Performance
# ============================================================
print("--- Horizontal Bar: Salesperson Revenue ---")

sp_rev = df.groupby("salesperson")["revenue"].sum().sort_values()

fig, ax = plt.subplots(figsize=(8, 4))
bars = ax.barh(sp_rev.index, sp_rev.values, color="teal", edgecolor="white")
for bar, val in zip(bars, sp_rev.values):
    ax.text(val + 50, bar.get_y() + bar.get_height()/2,
            f"${val:,.0f}", va="center", fontsize=9)
ax.set_title("Revenue by Salesperson", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue ($)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig("chart_03_hbar_salesperson.png", dpi=80)
plt.close()
print("Saved: chart_03_hbar_salesperson.png")

# ============================================================
#  4. Pie / Donut Chart — Category Mix
# ============================================================
print("--- Pie Chart: Category Revenue Share ---")

cat_rev = df.groupby("category")["revenue"].sum()

fig, ax = plt.subplots(figsize=(6, 6))
wedge_props = {"width": 0.5, "edgecolor": "white", "linewidth": 2}
colors = ["#2196F3","#FF9800","#4CAF50"]
ax.pie(cat_rev, labels=cat_rev.index, autopct="%1.1f%%",
       colors=colors, wedgeprops=wedge_props, startangle=90)
ax.set_title("Revenue by Category", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_04_pie_category.png", dpi=80)
plt.close()
print("Saved: chart_04_pie_category.png")

# ============================================================
#  5. Scatter Plot — Salary vs Performance (HR Analytics)
# ============================================================
print("--- Scatter Plot: Salary vs Performance ---")

dept_colors = {"Engineering":"steelblue","Sales":"tomato",
               "HR":"green","Marketing":"purple"}
colors_list = emp["department"].map(dept_colors)

fig, ax = plt.subplots(figsize=(8, 5))
scatter = ax.scatter(emp["salary"], emp["performance_score"],
                     c=colors_list, s=80, alpha=0.8, edgecolors="white")

# Add employee name labels for top performers
top = emp[emp["performance_score"] >= 4.7]
for _, row in top.iterrows():
    ax.annotate(row["name"].split()[0],
                (row["salary"], row["performance_score"]),
                textcoords="offset points", xytext=(5,5), fontsize=8)

# Legend
for dept, color in dept_colors.items():
    ax.scatter([], [], c=color, label=dept, s=60)
ax.legend(title="Department", loc="lower right")

ax.set_title("Salary vs Performance Score", fontsize=14, fontweight="bold")
ax.set_xlabel("Salary ($)")
ax.set_ylabel("Performance Score")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1000:.0f}k"))
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("chart_05_scatter_salary_perf.png", dpi=80)
plt.close()
print("Saved: chart_05_scatter_salary_perf.png")

# ============================================================
#  6. Histogram — Revenue Distribution
# ============================================================
print("--- Histogram: Revenue Distribution ---")

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["revenue"], bins=15, color="steelblue",
        edgecolor="white", alpha=0.8)
ax.axvline(df["revenue"].mean(), color="red", linestyle="--",
           linewidth=2, label=f"Mean: ${df['revenue'].mean():,.0f}")
ax.axvline(df["revenue"].median(), color="orange", linestyle="--",
           linewidth=2, label=f"Median: ${df['revenue'].median():,.0f}")
ax.set_title("Order Revenue Distribution", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue ($)")
ax.set_ylabel("Frequency")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("chart_06_hist_revenue.png", dpi=80)
plt.close()
print("Saved: chart_06_hist_revenue.png")

# ============================================================
#  7. Stacked Bar — Monthly Revenue by Category
# ============================================================
print("--- Stacked Bar: Monthly Revenue by Category ---")

month_cat = df.groupby([df["date"].dt.strftime("%b"),
                         "category"])["revenue"].sum().unstack(fill_value=0)
month_order = ["Jan","Feb","Mar","Apr","May","Jun"]
month_cat = month_cat.loc[[m for m in month_order if m in month_cat.index]]

fig, ax = plt.subplots(figsize=(10, 5))
month_cat.plot(kind="bar", stacked=True, ax=ax,
               color=["#2196F3","#FF9800","#4CAF50"],
               edgecolor="white")
ax.set_title("Monthly Revenue by Category (Stacked)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.tick_params(axis="x", rotation=0)
ax.legend(title="Category", loc="upper left")
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("chart_07_stacked_monthly.png", dpi=80)
plt.close()
print("Saved: chart_07_stacked_monthly.png")

# ============================================================
#  8. Box Plot — Salary by Department
# ============================================================
print("--- Box Plot: Salary Distribution by Department ---")

dept_salary = {dept: group["salary"].values
               for dept, group in emp.groupby("department")}

fig, ax = plt.subplots(figsize=(8, 5))
ax.boxplot(dept_salary.values(), labels=dept_salary.keys(), patch_artist=True,
           boxprops=dict(facecolor="lightblue", color="steelblue"),
           medianprops=dict(color="red", linewidth=2))
ax.set_title("Salary Distribution by Department", fontsize=14, fontweight="bold")
ax.set_xlabel("Department")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1000:.0f}k"))
ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("chart_08_boxplot_salary.png", dpi=80)
plt.close()
print("Saved: chart_08_boxplot_salary.png")

# ============================================================
#  9. Heatmap — Correlation Matrix
# ============================================================
print("--- Heatmap: Correlation Matrix ---")

num_cols = emp[["age","salary","performance_score","years_experience","tenure" if "tenure" in emp.columns else "age"]]
num_cols = emp.select_dtypes("number")
corr = num_cols.corr()

fig, ax = plt.subplots(figsize=(7, 5))
import matplotlib.colors as mcolors
cax = ax.matshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
fig.colorbar(cax)
cols = corr.columns.tolist()
ax.set_xticks(range(len(cols)))
ax.set_yticks(range(len(cols)))
ax.set_xticklabels(cols, rotation=45, ha="left", fontsize=8)
ax.set_yticklabels(cols, fontsize=8)
for i in range(len(cols)):
    for j in range(len(cols)):
        ax.text(j, i, f"{corr.iloc[i,j]:.2f}", ha="center",
                va="center", fontsize=7,
                color="white" if abs(corr.iloc[i,j]) > 0.5 else "black")
ax.set_title("Correlation Matrix — Employee Data", pad=20,
             fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_09_heatmap_corr.png", dpi=80)
plt.close()
print("Saved: chart_09_heatmap_corr.png")

# Summary
charts = [f for f in os.listdir(".") if f.startswith("chart_") and f.endswith(".png")]
print(f"\n✅ Generated {len(charts)} charts:")
for c in sorted(charts):
    print(f"   {c}")

# Cleanup
for f in sorted(charts):
    os.remove(f)
print("\nCharts cleaned up (in production, keep them!)")
print("Tip: Remove cleanup lines and open .png files to view your charts!")

# ============================================================
# SAMPLE OUTPUT:
# Saved: chart_01_line_revenue.png  (weekly revenue trend)
# Saved: chart_02_bar_region.png    (bar by region)
# ...
# Generated 9 charts total
# ============================================================
