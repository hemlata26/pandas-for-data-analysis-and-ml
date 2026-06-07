# ============================================================
# 01_pandas_intro.py
# Topic: What is Pandas? Why use it? Core data structures.
# ============================================================

# Pandas = Panel Data (named after econometrics term)
# It is THE library for data analysis in Python.
#
# Every Data Analyst, Data Scientist, and ML Engineer uses Pandas daily.
# It sits on top of NumPy and provides two key structures:
#
#   Series    → a 1D labeled array   (like a single spreadsheet column)
#   DataFrame → a 2D labeled table   (like a full spreadsheet)
#
# Real-world uses:
#   - Load CSVs, Excel, SQL databases
#   - Clean messy data (missing values, wrong types)
#   - Filter, sort, group, aggregate data
#   - Prepare data for ML models
#   - Generate reports and dashboards

# ---- Installation (run once) ----
# pip install pandas

import pandas as pd
import numpy as np

print("=" * 55)
print("  Welcome to Pandas!")
print("=" * 55)
print(f"  Pandas version : {pd.__version__}")
print(f"  NumPy version  : {np.__version__}")

# ============================================================
#  PART 1: The Two Core Data Structures
# ============================================================
print("\n--- SERIES: 1D Labeled Array ---")

# A Series is like a NumPy array WITH named labels (index)
# Think of it as ONE column from a spreadsheet

scores = pd.Series([85, 92, 78, 95, 88],
                   index=["Alice", "Bob", "Carol", "Dave", "Eve"])
print(scores)
print(f"\nType  : {type(scores)}")
print(f"dtype : {scores.dtype}")
print(f"shape : {scores.shape}")

# Access like a dictionary
print(f"\nAlice's score: {scores['Alice']}")
print(f"Top scores:\n{scores[scores >= 90]}")

print("\n--- DATAFRAME: 2D Labeled Table ---")

# A DataFrame is like a full spreadsheet: rows + named columns
# Created from a dictionary of lists
data = {
    "Name"   : ["Alice", "Bob", "Carol", "Dave", "Eve"],
    "Age"    : [32, 28, 35, 30, 26],
    "City"   : ["New York", "Chicago", "LA", "Houston", "Seattle"],
    "Salary" : [72000, 58000, 75000, 95000, 55000],
    "Active" : [True, True, False, True, True]
}

df = pd.DataFrame(data)
print(df)
print(f"\nType  : {type(df)}")
print(f"Shape : {df.shape}  → {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Columns: {list(df.columns)}")

# ============================================================
#  PART 2: Pandas vs Spreadsheet vs SQL — Mental Model
# ============================================================
print("\n--- Pandas ↔ Spreadsheet ↔ SQL ---")

print("""
  Spreadsheet  │  SQL           │  Pandas
  ─────────────┼────────────────┼──────────────────────────
  Sheet        │  Table         │  DataFrame
  Row          │  Record        │  Row (index)
  Column       │  Field         │  Series / Column
  Cell         │  Value         │  df.loc[row, col]
  Filter rows  │  WHERE clause  │  df[df['col'] > value]
  Sort         │  ORDER BY      │  df.sort_values('col')
  Group + Sum  │  GROUP BY      │  df.groupby('col').sum()
  Join sheets  │  JOIN          │  pd.merge(df1, df2)
""")

# ============================================================
#  PART 3: Quick Tour of Key Operations
# ============================================================
print("--- Quick Tour ---")

# Peek at data
print("First 3 rows (.head(3)):")
print(df.head(3))

print("\nLast 2 rows (.tail(2)):")
print(df.tail(2))

# Basic info
print(f"\nColumn types:\n{df.dtypes}")

# Quick statistics (numeric columns only)
print(f"\nQuick stats (.describe()):")
print(df.describe())

# Select one column → returns a Series
print(f"\nAll names: {df['Name'].tolist()}")

# Filter rows
print(f"\nSalary > 60,000:\n{df[df['Salary'] > 60000][['Name','Salary']]}")

# Add a new column
df["SeniorityLevel"] = df["Age"].apply(lambda x: "Senior" if x >= 30 else "Junior")
print(f"\nWith SeniorityLevel:\n{df[['Name','Age','SeniorityLevel']]}")

# ============================================================
#  PART 4: Pandas in the Data Science Workflow
# ============================================================
print("\n--- Pandas in the DS/ML Workflow ---")
print("""
  1. LOAD DATA         pd.read_csv()  / read_excel() / read_sql()
       ↓
  2. EXPLORE DATA      df.info()  / df.describe()  / df.head()
       ↓
  3. CLEAN DATA        dropna() / fillna() / astype() / str.strip()
       ↓
  4. TRANSFORM DATA    apply() / map() / groupby() / merge()
       ↓
  5. ANALYZE DATA      pivot_table() / corr() / value_counts()
       ↓
  6. EXPORT / MODEL    to_csv() / to_numpy() → sklearn / TensorFlow
""")

# ============================================================
# SAMPLE OUTPUT:
# Pandas version : 2.x.x
#
# scores:
# Alice    85
# Bob      92
# Carol    78
# Dave     95
# Eve      88
# dtype: int64
#
# DataFrame shape: (5, 5) → 5 rows × 5 columns
# ============================================================
