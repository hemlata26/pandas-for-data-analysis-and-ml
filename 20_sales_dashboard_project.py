# ============================================================
# 20_sales_dashboard_project.py
# Topic: End-to-end Sales Dashboard — full Pandas workflow
# ============================================================

import pandas as pd
import numpy as np
import os

print("=" * 65)
print("    SALES ANALYTICS DASHBOARD — Full Pandas Project")
print("=" * 65)

# This project uses: read_csv, parse_dates, computed columns,
# groupby, pivot_table, merge, apply, sort_values, to_csv

# ============================================================
#  STEP 1: Load and Validate Data
# ============================================================
print("\n🔵 STEP 1: Loading & Validating Data")
print("-" * 45)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

print(f"  Sales records  : {len(df):,}")
print(f"  Date range     : {df['date'].min().date()} → {df['date'].max().date()}")
print(f"  Products       : {df['product'].nunique()}")
print(f"  Salespersons   : {df['salesperson'].nunique()}")
print(f"  Regions        : {df['region'].nunique()}")
print(f"  Customers      : {df['customer_id'].nunique()}")
print(f"  Missing values : {df.isnull().sum().sum()}")

# ============================================================
#  STEP 2: Feature Engineering
# ============================================================
print("\n🔵 STEP 2: Feature Engineering")
print("-" * 45)

df["gross_revenue"]    = (df["quantity"] * df["unit_price"]).round(2)
df["discount_amount"]  = (df["gross_revenue"] * df["discount"]).round(2)
df["net_revenue"]      = (df["gross_revenue"] - df["discount_amount"]).round(2)
df["month"]            = df["date"].dt.strftime("%b")
df["month_num"]        = df["date"].dt.month
df["quarter"]          = "Q" + df["date"].dt.quarter.astype(str)
df["year"]             = df["date"].dt.year
df["revenue_tier"]     = pd.cut(df["net_revenue"],
    bins=[0, 200, 1000, 2000, float("inf")],
    labels=["Low","Medium","High","Premium"])
df["is_discounted"]    = df["discount"] > 0

print(f"  Columns added  : gross_revenue, discount_amount, net_revenue,")
print(f"                   month, quarter, year, revenue_tier, is_discounted")
print(f"\n  Revenue stats:")
print(f"    Gross  : ${df['gross_revenue'].sum():>12,.2f}")
print(f"    Discounts: ${df['discount_amount'].sum():>10,.2f}")
print(f"    Net    : ${df['net_revenue'].sum():>12,.2f}")
print(f"    Discount %: {df['discount_amount'].sum()/df['gross_revenue'].sum()*100:.1f}%")

# ============================================================
#  STEP 3: Overall KPIs
# ============================================================
print("\n🔵 STEP 3: Key Performance Indicators (KPIs)")
print("-" * 45)

total_revenue  = df["net_revenue"].sum()
total_orders   = df["order_id"].nunique()
avg_order_val  = total_revenue / total_orders
total_units    = df["quantity"].sum()
revenue_per_unit = total_revenue / total_units

print(f"\n  {'KPI':<30} {'Value':>15}")
print(f"  {'-'*46}")
print(f"  {'Total Revenue':<30} ${total_revenue:>14,.2f}")
print(f"  {'Total Orders':<30} {total_orders:>15,}")
print(f"  {'Avg Order Value':<30} ${avg_order_val:>14,.2f}")
print(f"  {'Total Units Sold':<30} {total_units:>15,}")
print(f"  {'Revenue per Unit':<30} ${revenue_per_unit:>14,.2f}")
print(f"  {'Discounted Orders':<30} {df['is_discounted'].sum():>15,}")
print(f"  {'Discount Rate':<30} {df['discount_amount'].sum()/df['gross_revenue'].sum()*100:>14.1f}%")
print(f"  {'Unique Customers':<30} {df['customer_id'].nunique():>15,}")

# ============================================================
#  STEP 4: Salesperson Leaderboard
# ============================================================
print("\n🔵 STEP 4: Salesperson Leaderboard")
print("-" * 45)

sp_board = df.groupby("salesperson").agg(
    Orders        = ("order_id",    "count"),
    Total_Revenue = ("net_revenue", "sum"),
    Avg_Order     = ("net_revenue", "mean"),
    Units_Sold    = ("quantity",    "sum"),
    Top_Product   = ("product",     lambda x: x.mode()[0]),
    Top_Region    = ("region",      lambda x: x.mode()[0])
).round(2).sort_values("Total_Revenue", ascending=False).reset_index()

sp_board["Revenue_Rank"]    = range(1, len(sp_board)+1)
sp_board["Revenue_Share%"]  = (sp_board["Total_Revenue"] / sp_board["Total_Revenue"].sum() * 100).round(1)

print(f"\n  {'Rank':<5} {'Salesperson':<12} {'Orders':>7} {'Revenue':>12} {'Avg Order':>11} {'Share':>7}")
print(f"  {'─'*55}")
for _, row in sp_board.iterrows():
    bar = "█" * int(row["Revenue_Share%"] / 2)
    print(f"  #{row['Revenue_Rank']:<4} {row['salesperson']:<12} {row['Orders']:>7} "
          f"${row['Total_Revenue']:>11,.2f} ${row['Avg_Order']:>10,.2f} {row['Revenue_Share%']:>6.1f}%  {bar}")

# ============================================================
#  STEP 5: Product Performance
# ============================================================
print("\n🔵 STEP 5: Product Performance")
print("-" * 45)

prod_perf = df.groupby(["product","category"]).agg(
    Orders     = ("order_id",     "count"),
    Units      = ("quantity",     "sum"),
    Revenue    = ("net_revenue",  "sum"),
    Avg_Price  = ("unit_price",   "mean"),
    Avg_Disc   = ("discount",     "mean")
).round(2).sort_values("Revenue", ascending=False).reset_index()

print(f"\n  {'Product':<18} {'Cat':<14} {'Orders':>7} {'Units':>6} {'Revenue':>12} {'Avg %off':>9}")
print(f"  {'─'*70}")
for _, row in prod_perf.iterrows():
    print(f"  {row['product']:<18} {row['category']:<14} {row['Orders']:>7} "
          f"{row['Units']:>6} ${row['Revenue']:>11,.2f} {row['Avg_Disc']*100:>8.1f}%")

# ============================================================
#  STEP 6: Regional Analysis
# ============================================================
print("\n🔵 STEP 6: Regional Analysis")
print("-" * 45)

regional = df.groupby("region").agg(
    Orders   = ("order_id",   "count"),
    Revenue  = ("net_revenue","sum"),
    Avg_Ord  = ("net_revenue","mean"),
    Customers= ("customer_id","nunique")
).round(2).sort_values("Revenue", ascending=False).reset_index()

regional["Revenue/Customer"] = (regional["Revenue"] / regional["Customers"]).round(2)

# Merge with regional targets (hypothetical)
targets = pd.DataFrame({
    "region" : ["North","South","East","West"],
    "target" : [12000, 10000, 11000, 10000]
})
regional = regional.merge(targets, on="region", how="left")
regional["vs_target%"] = ((regional["Revenue"] / regional["target"] - 1) * 100).round(1)
regional["Status"]     = regional["vs_target%"].apply(
    lambda x: "✅ Above" if x >= 0 else "❌ Below"
)

print(f"\n  {'Region':<10} {'Orders':>7} {'Revenue':>12} {'Target':>10} {'vs Target':>10} {'Status'}")
print(f"  {'─'*65}")
for _, row in regional.iterrows():
    print(f"  {row['region']:<10} {row['Orders']:>7} ${row['Revenue']:>11,.2f} "
          f"${row['target']:>9,.0f} {row['vs_target%']:>+9.1f}% {row['Status']}")

# ============================================================
#  STEP 7: Monthly Revenue Trend
# ============================================================
print("\n🔵 STEP 7: Monthly Revenue Trend")
print("-" * 45)

month_order = {"Jan":1,"Feb":2,"Mar":3,"Apr":4,"May":5,"Jun":6}
monthly = (
    df.groupby(["month","quarter"])["net_revenue"]
    .agg(Revenue="sum", Orders="count")
    .round(2)
    .reset_index()
    .assign(month_num=lambda x: x["month"].map(month_order))
    .sort_values("month_num")
)

# MoM growth
monthly["MoM_Growth%"] = monthly["Revenue"].pct_change() * 100

print(f"\n  {'Month':<6} {'Q':<4} {'Revenue':>12} {'Orders':>8} {'MoM':>9}  {'Bar'}")
print(f"  {'─'*60}")
max_rev = monthly["Revenue"].max()
for _, row in monthly.iterrows():
    bar  = "█" * int(row["Revenue"] / max_rev * 20)
    mom  = f"{row['MoM_Growth%']:>+6.1f}%" if pd.notnull(row['MoM_Growth%']) else "  —"
    print(f"  {row['month']:<6} {row['quarter']:<4} ${row['Revenue']:>11,.2f} "
          f"{row['Orders']:>8}  {mom}  {bar}")

# ============================================================
#  STEP 8: Customer Analysis
# ============================================================
print("\n🔵 STEP 8: Top Customers")
print("-" * 45)

top_customers = (
    df.groupby(["customer_id","customer_name"])
    .agg(
        Orders   = ("order_id",    "count"),
        Revenue  = ("net_revenue", "sum"),
        Products = ("product",     "nunique"),
        Last_Order=("date",        "max")
    )
    .round(2)
    .reset_index()
    .sort_values("Revenue", ascending=False)
    .head(10)
)
print(f"\n  {'Customer':<15} {'Orders':>7} {'Revenue':>12} {'Products':>9} {'Last Order'}")
print(f"  {'─'*60}")
for _, row in top_customers.iterrows():
    print(f"  {row['customer_name']:<15} {row['Orders']:>7} "
          f"${row['Revenue']:>11,.2f} {row['Products']:>9} "
          f"  {row['Last_Order'].strftime('%d %b %Y')}")

# ============================================================
#  STEP 9: Pivot Summary Table
# ============================================================
print("\n🔵 STEP 9: Pivot — Salesperson × Quarter Revenue")
print("-" * 45)

pivot = pd.pivot_table(
    df,
    values     = "net_revenue",
    index      = "salesperson",
    columns    = "quarter",
    aggfunc    = "sum",
    fill_value = 0,
    margins    = True,
    margins_name = "TOTAL"
).round(2)

print(f"\n{pivot.to_string()}")

# ============================================================
#  STEP 10: Save Reports
# ============================================================
print("\n🔵 STEP 10: Saving Reports")
print("-" * 45)

os.makedirs("reports", exist_ok=True)

sp_board.to_csv("reports/salesperson_leaderboard.csv", index=False)
prod_perf.to_csv("reports/product_performance.csv", index=False)
regional.to_csv("reports/regional_analysis.csv", index=False)
monthly.to_csv("reports/monthly_trend.csv", index=False)
top_customers.to_csv("reports/top_customers.csv", index=False)
pivot.to_csv("reports/sp_quarterly_pivot.csv")

print("  ✅ salesperson_leaderboard.csv")
print("  ✅ product_performance.csv")
print("  ✅ regional_analysis.csv")
print("  ✅ monthly_trend.csv")
print("  ✅ top_customers.csv")
print("  ✅ sp_quarterly_pivot.csv")

# ============================================================
#  EXECUTIVE SUMMARY
# ============================================================
top_sp   = sp_board.iloc[0]
top_prod = prod_perf.iloc[0]
top_reg  = regional.iloc[0]
best_mon = monthly.loc[monthly["Revenue"].idxmax()]

print("\n" + "=" * 65)
print("  EXECUTIVE SUMMARY")
print("=" * 65)
print(f"  📅 Period              : Jan 2024 – Jun 2024")
print(f"  💰 Total Revenue       : ${total_revenue:>12,.2f}")
print(f"  📦 Total Orders        : {total_orders:>15,}")
print(f"  📊 Avg Order Value     : ${avg_order_val:>12,.2f}")
print(f"  🏆 Top Salesperson     : {top_sp['salesperson']} (${top_sp['Total_Revenue']:,.2f})")
print(f"  🥇 Top Product         : {top_prod['product']} (${top_prod['Revenue']:,.2f})")
print(f"  🌍 Top Region          : {top_reg['region']} (${top_reg['Revenue']:,.2f})")
print(f"  📈 Best Month          : {best_mon['month']} (${best_mon['Revenue']:,.2f})")
print(f"  💸 Total Discount Given: ${df['discount_amount'].sum():>12,.2f}")
print("=" * 65)

# Cleanup
import shutil
shutil.rmtree("reports", ignore_errors=True)
print("\nReports folder cleaned up.")

# ============================================================
# SAMPLE OUTPUT:
# Total Revenue    : ~$43,000 (approx across 50 orders)
# Top Salesperson  : Alice (highest total revenue)
# Top Product      : Laptop Pro (highest revenue, ~11 orders)
# Best Month       : June (holiday/end-of-H1 boost)
# ============================================================
