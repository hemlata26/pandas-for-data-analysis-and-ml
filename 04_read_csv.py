# ============================================================
# 04_read_csv.py
# Topic: Reading CSV files — the most common data loading task
# ============================================================

import pandas as pd
import numpy as np
import os

print("=" * 55)
print("  Reading CSV Files")
print("=" * 55)

# pd.read_csv() is the most used Pandas function in the real world.
# It loads data from a CSV file into a DataFrame instantly.

# ============================================================
#  1. Basic CSV Reading
# ============================================================
print("\n--- Basic read_csv() ---")

df = pd.read_csv("sales_data.csv")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print("\nFirst 5 rows:")
print(df.head())

# ============================================================
#  2. Useful read_csv() Parameters
# ============================================================
print("\n--- Useful Parameters ---")

# Read only specific columns (saves memory on large files!)
df_slim = pd.read_csv("sales_data.csv",
                       usecols=["order_id","date","salesperson",
                                "product","quantity","unit_price"])
print("Only selected columns:")
print(df_slim.head(3))

# Limit number of rows (great for testing on big datasets)
df_small = pd.read_csv("sales_data.csv", nrows=5)
print(f"\nFirst 5 rows only: shape = {df_small.shape}")

# Skip rows
df_skip = pd.read_csv("sales_data.csv", skiprows=[1, 2])  # skip rows 1 and 2
print(f"After skiprows=[1,2]: shape = {df_skip.shape}")

# ============================================================
#  3. Setting Correct Data Types on Load
# ============================================================
print("\n--- Setting dtypes on Load ---")

# Parse dates automatically while reading
df = pd.read_csv("sales_data.csv", parse_dates=["date"])
print("Dtypes after parse_dates:")
print(df.dtypes)
print(f"\n'date' column type: {df['date'].dtype}")
print(f"First date: {df['date'].iloc[0]} (type: {type(df['date'].iloc[0])})")

# ============================================================
#  4. Reading Employee Data
# ============================================================
print("\n--- Reading employee_data.csv ---")

emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])
print(f"Shape: {emp.shape}")
print("\nFirst 3 rows:")
print(emp.head(3))
print("\nColumn types:")
print(emp.dtypes)

# ============================================================
#  5. Creating and Reading Different Formats
# ============================================================
print("\n--- CSV with Custom Separator ---")

# Create a pipe-separated file as example
pipe_data = "name|score|grade\nAlice|92|A\nBob|78|B\nCarol|85|A"
with open("grades.csv", "w") as f:
    f.write(pipe_data)

df_pipe = pd.read_csv("grades.csv", sep="|")
print("Pipe-separated file:")
print(df_pipe)

# CSV with no header
no_header = "Alice,92,A\nBob,78,B\nCarol,85,A"
with open("no_header.csv", "w") as f:
    f.write(no_header)

df_nh = pd.read_csv("no_header.csv",
                     header=None,
                     names=["name", "score", "grade"])
print("\nCSV with no header (names added manually):")
print(df_nh)

# ============================================================
#  6. Writing CSV Files
# ============================================================
print("\n--- Writing CSV with to_csv() ---")

# Compute a summary and save it
df = pd.read_csv("sales_data.csv")
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])

summary = df.groupby("region")["revenue"].agg(
    Total="sum", Average="mean", Count="count"
).round(2)
print("Regional Summary:")
print(summary)

# Save to CSV
summary.to_csv("regional_summary.csv")                    # includes index
summary.to_csv("regional_summary_no_idx.csv", index=False)  # no index col
print("\nSaved: regional_summary.csv")

# ============================================================
#  7. Quick Data Peek Functions
# ============================================================
print("\n--- Quick Data Peeking ---")

df = pd.read_csv("sales_data.csv")
print(f"head(3):\n{df.head(3)}\n")
print(f"tail(3):\n{df.tail(3)}\n")
print(f"sample(3) (random rows):\n{df.sample(3, random_state=42)}")
print(f"\nColumns : {df.columns.tolist()}")
print(f"Shape   : {df.shape}")
print(f"Memory  : {df.memory_usage(deep=True).sum() / 1024:.1f} KB")

# Cleanup
for f in ["grades.csv","no_header.csv","regional_summary.csv",
          "regional_summary_no_idx.csv"]:
    if os.path.exists(f): os.remove(f)
print("\nTemp files cleaned up.")

# ============================================================
# SAMPLE OUTPUT:
# Shape: (50, 11)
# Columns: ['order_id','date','region','salesperson','product',
#           'category','quantity','unit_price','discount',
#           'customer_id','customer_name']
# 'date' column type: datetime64[ns]
# ============================================================
