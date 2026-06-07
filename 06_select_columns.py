# ============================================================
# 06_select_columns.py
# Topic: Selecting columns and rows — [], .loc[], .iloc[]
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Selecting Columns & Rows")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Selecting Columns with []
# ============================================================
print("\n--- Selecting Columns with [] ---")

# Single column → returns a Series
product_col = df["product"]
print("Single column (Series):")
print(product_col.head())
print(f"Type: {type(product_col)}")

# Multiple columns → returns a DataFrame
cols_df = df[["salesperson", "product", "quantity", "unit_price"]]
print("\nMultiple columns (DataFrame):")
print(cols_df.head())

# ============================================================
#  2. .loc[] — Label-Based Selection
# ============================================================
print("\n--- .loc[] (label-based) ---")
# Syntax: df.loc[row_label, column_label]
# Row labels are the INDEX (default is 0,1,2,...)
# Column labels are the column NAMES

# Single cell
print(f"df.loc[0, 'product']   : {df.loc[0, 'product']}")
print(f"df.loc[2, 'unit_price']: {df.loc[2, 'unit_price']}")

# A range of rows + specific columns
print("\nRows 0-3, key columns:")
print(df.loc[0:3, ["salesperson", "product", "quantity", "unit_price"]])

# All rows of one column (same as df["col"])
print("\nAll salespeople (loc style):")
print(df.loc[:, "salesperson"].value_counts())

# Set index to order_id for named row access
df_idx = df.set_index("order_id")
print(f"\ndf.loc[1005, 'product']  : {df_idx.loc[1005, 'product']}")
print(f"df.loc[1005, :]:")
print(df_idx.loc[1005])

# ============================================================
#  3. .iloc[] — Position-Based Selection
# ============================================================
print("\n--- .iloc[] (integer position) ---")
# Syntax: df.iloc[row_position, col_position]
# ALWAYS uses integers; end is EXCLUSIVE like Python slices

print(f"df.iloc[0, 0]       : {df.iloc[0, 0]}")    # first row, first col
print(f"df.iloc[-1, -1]     : {df.iloc[-1, -1]}")  # last row, last col

print("\nFirst 3 rows, first 4 columns:")
print(df.iloc[0:3, 0:4])

print("\nLast 5 rows, last 3 columns:")
print(df.iloc[-5:, -3:])

# Pick specific rows and columns by position
print("\nRows [0,5,10], cols [2,4,6]:")
print(df.iloc[[0, 5, 10], [2, 4, 6]])

# ============================================================
#  4. .loc vs .iloc — The Key Difference
# ============================================================
print("\n--- .loc vs .iloc KEY DIFFERENCE ---")

# If the index is reset or custom, the difference matters a lot!
df_custom = df.copy()
df_custom.index = range(100, 150)   # custom index: 100, 101, ..., 149

# .loc uses the INDEX LABELS
print(f"df.loc[100]  (label 100, i.e., first row):")
print(df_custom.loc[100, ["product","quantity"]].to_frame().T)

# .iloc uses POSITION
print(f"\ndf.iloc[0]   (position 0, i.e., also first row):")
print(df_custom.iloc[0][["product","quantity"]])

print("\nRule: Use .loc when you know the label, .iloc when you know the position")

# ============================================================
#  5. Selecting with Conditions (Boolean Indexing)
# ============================================================
print("\n--- Conditional Selection ---")

# Electronics products only
electronics = df[df["category"] == "Electronics"]
print(f"Electronics orders: {len(electronics)}")
print(electronics[["product","quantity","unit_price"]].head(5))

# Multiple conditions: & (and), | (or), ~ (not)
# Must wrap each condition in parentheses!
high_value = df[(df["unit_price"] > 400) & (df["quantity"] > 1)]
print(f"\nHigh-value bulk orders (price>400 & qty>1):")
print(high_value[["product","quantity","unit_price","region"]])

# Alice's laptop orders
alice_laptops = df[(df["salesperson"] == "Alice") & (df["product"] == "Laptop Pro")]
print(f"\nAlice's Laptop Pro orders: {len(alice_laptops)}")
print(alice_laptops[["date","quantity","unit_price","region"]])

# ============================================================
#  6. .query() — SQL-like filtering
# ============================================================
print("\n--- .query() method ---")

# query() uses string expressions — very readable!
north_electronics = df.query("region == 'North' and category == 'Electronics'")
print(f"North + Electronics: {len(north_electronics)} orders")
print(north_electronics[["salesperson","product","quantity"]].head())

# Using Python variables in query with @
min_price = 100
big_discounts = df.query("unit_price > @min_price and discount > 0.05")
print(f"\nOrders (price>100 & discount>5%): {len(big_discounts)}")
print(big_discounts[["product","unit_price","discount"]].head())

# ============================================================
#  7. Column Selection Patterns for ML
# ============================================================
print("\n--- ML Data Prep: Selecting Features ---")

# Select all numeric columns
numeric_cols = emp.select_dtypes(include="number").columns.tolist()
print(f"Numeric columns  : {numeric_cols}")

# Select all non-numeric (string/categorical) columns
string_cols = emp.select_dtypes(include="object").columns.tolist()
print(f"String columns   : {string_cols}")

# Feature matrix X and target y
feature_cols = ["age", "salary", "performance_score", "years_experience"]
X = emp[feature_cols]
y = emp["department"]
print(f"\nFeature matrix X:\n{X.head()}")
print(f"\nTarget y (first 5): {y.head().tolist()}")

# ============================================================
# SAMPLE OUTPUT:
# Single column (Series) type: <class 'pandas.core.series.Series'>
# Multiple columns type: <class 'pandas.core.frame.DataFrame'>
# Electronics orders: 35
# Alice's Laptop Pro orders: 3
# Numeric columns: ['age', 'salary', 'performance_score', 'years_experience']
# ============================================================
