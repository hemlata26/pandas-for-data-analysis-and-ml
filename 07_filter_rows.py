# ============================================================
# 07_filter_rows.py
# Topic: Filtering rows — boolean indexing, query, isin, between
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Filtering Rows — Finding What You Need")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Single Condition
# ============================================================
print("\n--- Single Condition ---")

north   = df[df["region"] == "North"]
laptops = df[df["product"] == "Laptop Pro"]
high_rev = df[df["revenue"] > 1000]

print(f"North region orders  : {len(north)}")
print(f"Laptop Pro orders    : {len(laptops)}")
print(f"Revenue > $1000      : {len(high_rev)}")
print(high_rev[["salesperson","product","quantity","revenue"]].head())

# ============================================================
#  2. Multiple Conditions
# ============================================================
print("\n--- Multiple Conditions ---")
# IMPORTANT: Use & (and), | (or), ~ (not) — NOT Python's 'and'/'or'
# Each condition MUST be in parentheses!

# AND: Both conditions must be True
north_electronics = df[(df["region"] == "North") & (df["category"] == "Electronics")]
print(f"North AND Electronics: {len(north_electronics)}")

# OR: At least one condition is True
bob_or_alice = df[(df["salesperson"] == "Bob") | (df["salesperson"] == "Alice")]
print(f"Bob OR Alice orders  : {len(bob_or_alice)}")

# NOT: Negate a condition
not_electronics = df[~(df["category"] == "Electronics")]
print(f"NOT Electronics      : {len(not_electronics)}")
print(f"  Categories: {not_electronics['category'].unique()}")

# Complex combination
premium_sales = df[
    (df["unit_price"] > 400) &
    (df["quantity"] >= 2) &
    (df["discount"] == 0.05)
]
print(f"\nPremium bulk w/ 5% discount: {len(premium_sales)}")
print(premium_sales[["salesperson","product","quantity","unit_price","revenue"]])

# ============================================================
#  3. .isin() — Match Against a List of Values
# ============================================================
print("\n--- .isin() ---")

# Filter for multiple specific values (much cleaner than multiple OR conditions!)
top_reps = df[df["salesperson"].isin(["Alice", "Carol"])]
print(f"Alice or Carol orders: {len(top_reps)}")

# Electronics and Furniture only
two_cats = df[df["category"].isin(["Electronics", "Furniture"])]
print(f"Electronics/Furniture: {len(two_cats)}")

# NOT isin — exclude certain values
not_bob_dave = df[~df["salesperson"].isin(["Bob", "Dave"])]
print(f"Everyone except Bob & Dave: {len(not_bob_dave)}")

# Filter employees in specific cities
major_cities = emp[emp["city"].isin(["New York", "San Francisco", "Seattle"])]
print(f"\nEmployees in major cities: {len(major_cities)}")
print(major_cities[["name","city","department","salary"]])

# ============================================================
#  4. .between() — Numerical Range Filter
# ============================================================
print("\n--- .between() ---")

# Price between 50 and 500 (inclusive by default)
mid_price = df[df["unit_price"].between(50, 500)]
print(f"Price $50–$500: {len(mid_price)} orders")
print(f"  Products: {mid_price['product'].unique()}")

# Employee salary range
mid_salary = emp[emp["salary"].between(60000, 90000)]
print(f"\nSalary $60k–$90k employees: {len(mid_salary)}")
print(mid_salary[["name","salary","department"]].sort_values("salary"))

# ============================================================
#  5. String Filtering with .str methods
# ============================================================
print("\n--- String-Based Filtering ---")

# Contains a substring (case-insensitive)
has_pro = df[df["product"].str.contains("Pro", case=False)]
print(f"Products containing 'Pro': {len(has_pro)}")

# Starts with / ends with
starts_lap = df[df["product"].str.startswith("Lap")]
print(f"Products starting with 'Lap': {len(starts_lap)}")

# Employee names containing specific letters
emp_a = emp[emp["name"].str.contains("^[A-E]")]  # starts A-E
print(f"\nEmployees with names A-E: {len(emp_a)}")

# ============================================================
#  6. Date Filtering
# ============================================================
print("\n--- Date Filtering ---")

# Orders in Q1 (Jan–Mar 2024)
q1 = df[(df["date"] >= "2024-01-01") & (df["date"] <= "2024-03-31")]
print(f"Q1 orders (Jan-Mar): {len(q1)}")

# Orders in a specific month
feb_orders = df[df["date"].dt.month == 2]
print(f"February orders    : {len(feb_orders)}")

# Most recent orders (last 30 days of data)
latest = df["date"].max()
recent = df[df["date"] >= latest - pd.Timedelta(days=30)]
print(f"Orders in last 30 days of data: {len(recent)}")

# Employees hired after 2021
new_hires = emp[emp["hire_date"].dt.year >= 2022]
print(f"\nHired in 2022 or later: {len(new_hires)}")
print(new_hires[["name","hire_date","department"]])

# ============================================================
#  7. Filtering with .loc and conditions together
# ============================================================
print("\n--- .loc with conditions ---")

# Filter rows AND select specific columns in one step
result = df.loc[
    (df["region"] == "South") & (df["revenue"] > 500),
    ["date", "salesperson", "product", "revenue"]
]
print("South region, high revenue orders:")
print(result.sort_values("revenue", ascending=False))

# ============================================================
#  8. Duplicate Handling
# ============================================================
print("\n--- Duplicates ---")

print(f"Total rows          : {len(df)}")
print(f"Duplicate rows      : {df.duplicated().sum()}")
print(f"Unique order_ids    : {df['order_id'].nunique()}")

# Create some artificial duplicates for demo
df_dup = pd.concat([df.head(3), df.head(3)])
print(f"\nWith duplicates: {len(df_dup)} rows")
df_clean = df_dup.drop_duplicates()
print(f"After drop_duplicates: {len(df_clean)} rows")

# Keep first occurrence only, by specific columns
df_unique_orders = df.drop_duplicates(subset=["customer_id","product"])
print(f"\nUnique customer-product combos: {len(df_unique_orders)}")

# ============================================================
# SAMPLE OUTPUT:
# North region orders  : 13
# Laptop Pro orders    : 11
# Alice or Carol orders: 26
# Q1 orders (Jan-Mar)  : 22
# Duplicate rows: 0 (clean dataset)
# ============================================================
