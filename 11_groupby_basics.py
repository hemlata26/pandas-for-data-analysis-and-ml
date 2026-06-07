# ============================================================
# 11_groupby_basics.py
# Topic: groupby() — aggregate, transform, filter, pivot
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  GroupBy — Split → Apply → Combine")
print("=" * 55)

# groupby() splits data into groups, applies a function,
# then combines results. It's the Pandas equivalent of SQL GROUP BY.

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
emp = pd.read_csv("employee_data.csv")

# ============================================================
#  1. Basic groupby + single aggregation
# ============================================================
print("\n--- Basic GroupBy ---")

# Total revenue per region
region_rev = df.groupby("region")["revenue"].sum().round(2)
print("Total revenue per region:")
print(region_rev.sort_values(ascending=False))

# Average order value per salesperson
avg_order = df.groupby("salesperson")["revenue"].mean().round(2)
print("\nAverage order value per salesperson:")
print(avg_order.sort_values(ascending=False))

# Order count per product
order_count = df.groupby("product")["order_id"].count()
print("\nOrders per product:")
print(order_count.sort_values(ascending=False))

# ============================================================
#  2. Multiple Aggregations with .agg()
# ============================================================
print("\n--- Multiple Aggregations with .agg() ---")

# Sales summary per salesperson
sales_summary = df.groupby("salesperson")["revenue"].agg(
    Total_Revenue = "sum",
    Avg_Revenue   = "mean",
    Max_Order     = "max",
    Min_Order     = "min",
    Order_Count   = "count"
).round(2)
print("Sales summary per salesperson:")
print(sales_summary.sort_values("Total_Revenue", ascending=False))

# Different aggregations for different columns
multi_agg = df.groupby("region").agg({
    "revenue"   : ["sum", "mean", "count"],
    "quantity"  : "sum",
    "discount"  : "mean"
}).round(2)
multi_agg.columns = ["_".join(c) for c in multi_agg.columns]  # flatten MultiIndex
print("\nMulti-column aggregation by region:")
print(multi_agg.sort_values("revenue_sum", ascending=False))

# ============================================================
#  3. GroupBy on Multiple Columns
# ============================================================
print("\n--- Group by Multiple Columns ---")

# Revenue by region AND category
reg_cat = df.groupby(["region", "category"])["revenue"].sum().round(2)
print("Revenue by Region × Category:")
print(reg_cat.unstack(fill_value=0))

# Salesperson + Product performance
sp_prod = df.groupby(["salesperson", "product"])["revenue"].agg(
    Orders="count", Total="sum"
).round(2).sort_values("Total", ascending=False)
print("\nTop salesperson × product combos:")
print(sp_prod.head(10))

# ============================================================
#  4. .transform() — Keep Original Index
# ============================================================
print("\n--- .transform() ---")
# Unlike agg() which REDUCES rows, transform() keeps the SAME shape
# Great for adding group-level stats as new columns

# Add regional total and salesperson average to each row
df["region_total"]    = df.groupby("region")["revenue"].transform("sum")
df["sp_avg_revenue"]  = df.groupby("salesperson")["revenue"].transform("mean")
df["revenue_vs_sp_avg"] = (df["revenue"] - df["sp_avg_revenue"]).round(2)

print("Per-row group stats (transform):")
print(df[["salesperson","product","revenue",
          "sp_avg_revenue","revenue_vs_sp_avg"]].head(8))

# Normalize revenue within each region (0-1 scaling per group)
df["revenue_normalized"] = df.groupby("region")["revenue"].transform(
    lambda x: (x - x.min()) / (x.max() - x.min())
).round(3)
print("\nNormalized revenue (per region):")
print(df[["region","product","revenue","revenue_normalized"]].head(8))

# ============================================================
#  5. .filter() — Keep/Remove Groups Based on Condition
# ============================================================
print("\n--- .filter() ---")

# Keep only salespeople with total revenue > $5,000
high_performers = df.groupby("salesperson").filter(
    lambda x: x["revenue"].sum() > 5000
)
print(f"Salespeople with revenue > $5k: {high_performers['salesperson'].unique()}")
print(f"Rows kept: {len(high_performers)} of {len(df)}")

# ============================================================
#  6. Groupby with Date (Time-Based Analysis)
# ============================================================
print("\n--- GroupBy with Dates ---")

# Monthly revenue
df["month"] = df["date"].dt.to_period("M")
monthly = df.groupby("month")["revenue"].agg(
    Total="sum", Orders="count", Avg_Order="mean"
).round(2)
print("Monthly revenue:")
print(monthly)

# Quarterly summary
df["quarter"] = df["date"].dt.to_period("Q")
quarterly = df.groupby("quarter")["revenue"].sum().round(2)
print("\nQuarterly revenue:")
print(quarterly)

# ============================================================
#  7. Employee GroupBy Examples
# ============================================================
print("\n--- Employee GroupBy ---")

# Salary stats by department
dept_salary = emp.groupby("department")["salary"].agg(
    Count="count",
    Mean="mean",
    Median="median",
    Min="min",
    Max="max"
).round(0)
print("Salary by department:")
print(dept_salary)

# Average performance score by gender and education
gender_edu = emp.groupby(["gender","education"])["performance_score"].mean().round(2)
print("\nAvg performance by gender × education:")
print(gender_edu.unstack())

# ============================================================
#  8. GroupBy → Reset Index → Clean Output
# ============================================================
print("\n--- Clean GroupBy Output ---")

# reset_index() turns the group labels back into regular columns
clean = (
    df.groupby(["region","salesperson"])
    .agg(
        Orders    = ("order_id", "count"),
        Revenue   = ("revenue", "sum"),
        Avg_Order = ("revenue", "mean")
    )
    .round(2)
    .reset_index()
    .sort_values("Revenue", ascending=False)
)
print("Regional leaderboard:")
print(clean.head(10).to_string(index=False))

# ============================================================
# SAMPLE OUTPUT:
# Total revenue per region (sorted):
# North    $xx,xxx
# South    $xx,xxx
# Sales summary: Alice has highest total revenue
# Monthly: Jan lowest, June highest
# ============================================================
