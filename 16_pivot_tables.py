# ============================================================
# 16_pivot_tables.py
# Topic: pivot_table(), pivot(), melt(), stack(), unstack()
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Pivot Tables — Reshaping Data for Analysis")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
df["month"]   = df["date"].dt.strftime("%b")
df["quarter"] = "Q" + df["date"].dt.quarter.astype(str)
emp = pd.read_csv("employee_data.csv")

# ============================================================
#  1. Basic pivot_table()
# ============================================================
print("\n--- Basic pivot_table() ---")

# Total revenue by region (rows) and category (columns)
pivot1 = pd.pivot_table(
    df,
    values  = "revenue",      # what to aggregate
    index   = "region",       # rows
    columns = "category",     # columns
    aggfunc = "sum",          # aggregation function
    fill_value = 0            # replace NaN with 0
).round(2)
print("Revenue by Region × Category:")
print(pivot1)

# Order counts by salesperson and region
pivot2 = pd.pivot_table(
    df,
    values  = "order_id",
    index   = "salesperson",
    columns = "region",
    aggfunc = "count",
    fill_value = 0
)
print("\nOrder counts by Salesperson × Region:")
print(pivot2)

# ============================================================
#  2. Multiple Aggregation Functions
# ============================================================
print("\n--- Multiple Aggregations ---")

pivot3 = pd.pivot_table(
    df,
    values  = "revenue",
    index   = "salesperson",
    aggfunc = {"revenue": ["sum", "mean", "count", "max"]}
).round(2)
pivot3.columns = ["Count","Max","Mean","Total"]
print("Salesperson performance pivot:")
print(pivot3.sort_values("Total", ascending=False))

# ============================================================
#  3. Multiple Values
# ============================================================
print("\n--- Multiple Values ---")

pivot4 = pd.pivot_table(
    df,
    values  = ["revenue", "quantity"],
    index   = "region",
    columns = "category",
    aggfunc = "sum",
    fill_value = 0
).round(2)
print("Revenue AND Quantity by Region × Category:")
print(pivot4)

# ============================================================
#  4. Adding Margins (Totals Row/Column)
# ============================================================
print("\n--- Pivot with Totals (margins=True) ---")

pivot5 = pd.pivot_table(
    df,
    values     = "revenue",
    index      = "region",
    columns    = "quarter",
    aggfunc    = "sum",
    fill_value = 0,
    margins    = True,       # adds 'All' row and column
    margins_name = "TOTAL"
).round(2)
print("Quarterly revenue with totals:")
print(pivot5)

# ============================================================
#  5. pivot() — Simple reshape (no aggregation)
# ============================================================
print("\n--- pivot() (no aggregation, exact reshape) ---")

# Monthly revenue per salesperson
monthly_sp = df.groupby(["month","salesperson"])["revenue"].sum().round(2).reset_index()
# Add month order for sorting
month_order = {"Jan":1,"Feb":2,"Mar":3,"Apr":4,"May":5,"Jun":6}
monthly_sp["month_num"] = monthly_sp["month"].map(month_order)
monthly_sp = monthly_sp.sort_values("month_num")

pivot_simple = monthly_sp.pivot(
    index   = "month",
    columns = "salesperson",
    values  = "revenue"
).fillna(0).round(2)

# Reorder months
months_present = [m for m in month_order.keys() if m in pivot_simple.index]
pivot_simple = pivot_simple.loc[months_present]
print("Monthly revenue per salesperson:")
print(pivot_simple)

# ============================================================
#  6. melt() — Unpivot / Wide to Long format
# ============================================================
print("\n--- melt() — Wide to Long ---")
# melt() is the REVERSE of pivot — turns column headers into rows

scores_wide = pd.DataFrame({
    "name"   : ["Alice", "Bob", "Carol"],
    "Math"   : [85, 92, 78],
    "Science": [90, 88, 95],
    "English": [78, 85, 91]
})
print("Wide format:")
print(scores_wide)

scores_long = scores_wide.melt(
    id_vars   = ["name"],          # columns to keep as-is
    var_name  = "subject",         # new column for old column names
    value_name= "score"            # new column for old values
)
print("\nLong format (after melt):")
print(scores_long)

# Melt the pivot table back
pivot_melted = pivot_simple.reset_index().melt(
    id_vars="month",
    var_name="salesperson",
    value_name="monthly_revenue"
)
print("\nMonthly pivot melted back to long:")
print(pivot_melted.head(8))

# ============================================================
#  7. stack() and unstack()
# ============================================================
print("\n--- stack() and unstack() ---")

# stack: moves column labels to row index (wide → long)
stacked = pivot1.stack()
print("Stacked pivot (all values as rows):")
print(stacked.head(8))

# unstack: moves row index to columns (long → wide)
unstacked = stacked.unstack()
print("\nUnstacked back to original:")
print(unstacked)

# ============================================================
#  8. Cross-tabulation with pd.crosstab()
# ============================================================
print("\n--- pd.crosstab() ---")

# Frequency table: region × category
ct = pd.crosstab(df["region"], df["category"],
                  margins=True, margins_name="Total")
print("Order count by region × category (crosstab):")
print(ct)

# Normalize to get percentages
ct_pct = pd.crosstab(df["region"], df["category"], normalize="index").round(3) * 100
print("\nAs % of region total:")
print(ct_pct)

# Employee cross-tab
emp_ct = pd.crosstab(emp["department"], emp["gender"],
                      values=emp["salary"],
                      aggfunc="mean",
                      margins=True).round(0)
print("\nAvg salary by dept × gender:")
print(emp_ct)

# ============================================================
# SAMPLE OUTPUT:
# Revenue by Region × Category (pivot):
#  category  Electronics  Furniture  Stationery
#  region
#  East          xxxx        xxxx       xxx
#  North         xxxx        xxxx       xxx
# Quarterly revenue with TOTAL row and column
# ============================================================
