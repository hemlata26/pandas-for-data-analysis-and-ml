# ============================================================
# 05_dataframe_info.py
# Topic: Exploring DataFrames — info(), describe(), shape, dtypes
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Exploring DataFrames — Always Do This First!")
print("=" * 55)

# The FIRST thing you do with any new dataset is EXPLORE it.
# These functions answer: How big is it? What types? Any missing?

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Shape and Size
# ============================================================
print("\n--- Shape & Size ---")
print(f"df.shape       : {df.shape}")             # (rows, cols)
print(f"df.ndim        : {df.ndim}")              # always 2 for DataFrame
print(f"df.size        : {df.size}")              # total cells
print(f"len(df)        : {len(df)}")              # number of rows
print(f"df.shape[0]    : {df.shape[0]} rows")
print(f"df.shape[1]    : {df.shape[1]} columns")

# ============================================================
#  2. Column Names, Index, and Data Types
# ============================================================
print("\n--- Columns, Index, Types ---")
print(f"Columns : {df.columns.tolist()}")
print(f"Index   : {df.index[:5].tolist()}...")    # first 5 index values
print(f"\ndtypes:\n{df.dtypes}")

# ============================================================
#  3. info() — The Most Informative Method
# ============================================================
print("\n--- df.info() ---")
# info() shows: column names, non-null count, and dtype for every column
# GREAT for spotting missing data and wrong types at a glance!
df.info()

print("\n--- emp.info() ---")
emp.info()

# ============================================================
#  4. describe() — Statistical Summary
# ============================================================
print("\n--- df.describe() (numeric columns) ---")
print(df.describe().round(2))

# Include ALL columns (including object/string types)
print("\n--- df.describe(include='all') ---")
print(df.describe(include="all"))

# Just the string/categorical columns
print("\n--- describe for object columns only ---")
print(df.describe(include="object"))

# Employee data describe
print("\n--- emp.describe() ---")
print(emp.describe().round(2))

# ============================================================
#  5. Counting and Unique Values
# ============================================================
print("\n--- Unique Values & Counts ---")

# How many unique values in each column?
print("Unique values per column:")
print(df.nunique())

# Value counts for categorical columns
print(f"\nRegion distribution:\n{df['region'].value_counts()}")
print(f"\nCategory distribution:\n{df['category'].value_counts()}")
print(f"\nSalesperson order counts:\n{df['salesperson'].value_counts()}")
print(f"\nTop 5 products:\n{df['product'].value_counts().head()}")

# ============================================================
#  6. Missing Value Analysis
# ============================================================
print("\n--- Missing Value Analysis ---")

# Count nulls per column
null_counts = df.isnull().sum()
print("Null counts per column:")
print(null_counts)

# Percentage of nulls
null_pct = (df.isnull().sum() / len(df) * 100).round(2)
print(f"\nNull percentage per column:")
print(null_pct)

# Simulate some missing values
df_missing = df.copy()
np.random.seed(42)
null_positions = np.random.choice(df.index, size=5, replace=False)
df_missing.loc[null_positions, "discount"] = np.nan
df_missing.loc[null_positions[:3], "customer_name"] = np.nan

print(f"\nAfter injecting missing values:")
print(df_missing.isnull().sum()[df_missing.isnull().sum() > 0])
print(f"\nRows with ANY missing value: {df_missing.isnull().any(axis=1).sum()}")
print(f"Rows with ALL columns filled: {df_missing.notnull().all(axis=1).sum()}")

# ============================================================
#  7. Memory Usage
# ============================================================
print("\n--- Memory Usage ---")
print("Memory per column (bytes):")
print(df.memory_usage(deep=True))
print(f"\nTotal memory: {df.memory_usage(deep=True).sum() / 1024:.2f} KB")

# Tip: categorical dtype saves memory for low-cardinality string columns
df["region_cat"] = df["region"].astype("category")
print(f"\nregion as object  : {df['region'].memory_usage(deep=True):,} bytes")
print(f"region as category: {df['region_cat'].memory_usage(deep=True):,} bytes")
print("→ category dtype saves significant memory on large datasets!")

# ============================================================
#  8. Quick EDA Function — use this on every new dataset
# ============================================================
def quick_eda(df, name="DataFrame"):
    """Run a fast exploratory data analysis."""
    print(f"\n{'='*50}")
    print(f"  EDA: {name}")
    print(f"{'='*50}")
    print(f"  Shape     : {df.shape[0]:,} rows × {df.shape[1]} cols")
    print(f"  Memory    : {df.memory_usage(deep=True).sum()/1024:.1f} KB")
    print(f"  Duplicates: {df.duplicated().sum()}")
    print(f"\n  Missing values:")
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if len(missing) == 0:
        print("    None ✅")
    else:
        for col, cnt in missing.items():
            print(f"    {col}: {cnt} ({cnt/len(df)*100:.1f}%)")
    print(f"\n  Numeric columns : {df.select_dtypes('number').columns.tolist()}")
    print(f"  String columns  : {df.select_dtypes('object').columns.tolist()}")
    print(f"  DateTime columns: {df.select_dtypes('datetime').columns.tolist()}")

quick_eda(df,  "Sales Data")
quick_eda(emp, "Employee Data")

# ============================================================
# SAMPLE OUTPUT:
# df.shape: (50, 11)
# Null counts: all zeros (clean dataset)
# Region distribution:
# North     13
# South     13
# East      12
# West      12
# dtype: int64
# ============================================================
