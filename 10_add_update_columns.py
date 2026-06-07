# ============================================================
# 10_add_update_columns.py
# Topic: Creating, updating, renaming, and dropping columns
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Adding & Updating Columns — Feature Engineering")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Adding New Columns — Simple Math
# ============================================================
print("\n--- Adding Columns (Computed) ---")

# Revenue = quantity × price × (1 – discount)
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
df["revenue"] = df["revenue"].round(2)
print("Added 'revenue' column:")
print(df[["product","quantity","unit_price","discount","revenue"]].head(6))

# Discount amount in dollars
df["discount_amount"] = (df["quantity"] * df["unit_price"] * df["discount"]).round(2)

# Gross revenue (before discount)
df["gross_revenue"] = (df["quantity"] * df["unit_price"]).round(2)

print(f"\nRevenue components:")
print(df[["gross_revenue","discount_amount","revenue"]].head(5))

# ============================================================
#  2. Conditional Columns with np.where
# ============================================================
print("\n--- Conditional Columns ---")

# Revenue tier based on order size
df["revenue_tier"] = np.where(df["revenue"] >= 2000, "High",
                    np.where(df["revenue"] >= 500,  "Medium", "Low"))
print("Revenue tiers:")
print(df["revenue_tier"].value_counts())
print(df[["product","revenue","revenue_tier"]].head(8))

# Employee seniority level
emp["seniority"] = np.where(emp["years_experience"] >= 10, "Senior",
                   np.where(emp["years_experience"] >= 5,  "Mid-level", "Junior"))
print("\nEmployee seniority:")
print(emp["seniority"].value_counts())

# ============================================================
#  3. Adding Columns from Date Parts
# ============================================================
print("\n--- Date-Derived Columns ---")

df["year"]       = df["date"].dt.year
df["month"]      = df["date"].dt.month
df["month_name"] = df["date"].dt.strftime("%B")    # "January", "February", ...
df["quarter"]    = df["date"].dt.quarter
df["day_of_week"]= df["date"].dt.day_name()
df["week_num"]   = df["date"].dt.isocalendar().week

print("Date-derived columns:")
print(df[["date","year","month","month_name","quarter","day_of_week"]].head(8))

# Employee tenure in years
import datetime
today = pd.Timestamp("2024-12-31")
emp["tenure_years"] = ((today - emp["hire_date"]).dt.days / 365.25).round(1)
print(f"\nEmployee tenure:")
print(emp[["name","hire_date","tenure_years","department"]].head(8))

# ============================================================
#  4. .assign() — Chained Column Creation (recommended style)
# ============================================================
print("\n--- .assign() Method (Chaining) ---")

# .assign() is great because it doesn't modify the original
# and supports method chaining
df_enriched = (
    df
    .assign(
        profit_margin = lambda x: (x["revenue"] / x["gross_revenue"] * 100).round(1),
        units_label   = lambda x: x["quantity"].apply(
                            lambda q: "Bulk" if q >= 5 else "Single"),
        price_tier    = lambda x: pd.cut(x["unit_price"],
                            bins=[0, 50, 200, 500, float("inf")],
                            labels=["Budget","Mid","Premium","Luxury"])
    )
)
print("After .assign():")
print(df_enriched[["product","quantity","units_label",
                    "unit_price","price_tier","profit_margin"]].head(8))

# ============================================================
#  5. Updating Existing Column Values
# ============================================================
print("\n--- Updating Values ---")

# Update specific cells using .loc
df_upd = df.copy()
print(f"Before update - order 1001 discount: {df_upd.loc[df_upd['order_id']==1001,'discount'].values[0]}")
df_upd.loc[df_upd["order_id"] == 1001, "discount"] = 0.10
print(f"After update  - order 1001 discount: {df_upd.loc[df_upd['order_id']==1001,'discount'].values[0]}")

# Apply a cap: cap discounts at 10%
df_upd["discount"] = df_upd["discount"].clip(upper=0.10)
print(f"Discounts after clip(upper=0.10):")
print(df_upd["discount"].value_counts().sort_index())

# ============================================================
#  6. Renaming Columns
# ============================================================
print("\n--- Renaming Columns ---")

df_renamed = df.rename(columns={
    "unit_price"     : "price",
    "customer_name"  : "customer",
    "order_id"       : "id"
})
print(f"Renamed columns: {df_renamed.columns.tolist()[:6]}")

# Rename all columns to lowercase with underscores
df_clean_cols = df.copy()
df_clean_cols.columns = [c.lower().replace(" ", "_") for c in df_clean_cols.columns]
print(f"After lowercasing: {df_clean_cols.columns.tolist()}")

# ============================================================
#  7. Dropping Columns and Rows
# ============================================================
print("\n--- Dropping Columns & Rows ---")

# Drop columns
df_dropped_cols = df.drop(columns=["customer_id", "customer_name"])
print(f"After dropping customer cols: {df_dropped_cols.columns.tolist()}")

# Drop multiple columns at once
df_minimal = df[["order_id","date","region","salesperson","product",
                  "quantity","unit_price","revenue"]]
print(f"Minimal DataFrame columns: {df_minimal.columns.tolist()}")

# Drop specific rows by index
df_no_first = df.drop(index=[0, 1, 2])
print(f"After dropping rows 0-2: {len(df_no_first)} rows")

# Drop rows meeting a condition
df_no_low = df[df["revenue"] > 100]    # keep only revenue > 100
print(f"After removing low-value: {len(df_no_low)} rows")

# ============================================================
#  8. Feature Engineering for ML
# ============================================================
print("\n--- ML Feature Engineering ---")

# Encode boolean: is_bulk, is_discounted, is_electronics
df["is_bulk"]        = (df["quantity"] >= 5).astype(int)
df["is_discounted"]  = (df["discount"] > 0).astype(int)
df["is_electronics"] = (df["category"] == "Electronics").astype(int)

# Revenue per unit
df["revenue_per_unit"] = (df["revenue"] / df["quantity"]).round(2)

print("ML features added:")
print(df[["product","is_bulk","is_discounted",
          "is_electronics","revenue_per_unit"]].head(8))

# ============================================================
# SAMPLE OUTPUT:
# Revenue tiers: Low=24, Medium=15, High=11
# Employee seniority: Mid-level=10, Junior=9, Senior=6
# Discount after clip(upper=0.10): {0.0:16, 0.05:16, 0.10:18}
# ============================================================
