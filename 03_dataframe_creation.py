# ============================================================
# 03_dataframe_creation.py
# Topic: Creating DataFrames — all methods, index, dtypes
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  DataFrame Creation — All Methods")
print("=" * 55)

# ============================================================
#  1. From Dictionary of Lists (most common)
# ============================================================
print("\n--- From Dictionary of Lists ---")

data = {
    "product"  : ["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam"],
    "price"    : [999.99, 29.99, 79.99, 449.99, 89.99],
    "stock"    : [50, 200, 150, 80, 120],
    "category" : ["Electronics"] * 5,
    "in_stock" : [True, True, False, True, True]
}
df = pd.DataFrame(data)
print(df)
print(f"Shape: {df.shape}")

# ============================================================
#  2. From List of Dictionaries (each dict = one row)
# ============================================================
print("\n--- From List of Dictionaries ---")

records = [
    {"name": "Alice",  "dept": "Sales",  "salary": 72000},
    {"name": "Bob",    "dept": "Eng",    "salary": 95000},
    {"name": "Carol",  "dept": "HR",     "salary": 65000},
    {"name": "Dave",   "dept": "Sales",  "salary": 68000},
]
df2 = pd.DataFrame(records)
print(df2)

# ============================================================
#  3. From NumPy Array
# ============================================================
print("\n--- From NumPy Array ---")

np.random.seed(42)
arr = np.random.randint(50, 100, size=(4, 3))
df3 = pd.DataFrame(arr,
                   columns=["Math", "Science", "English"],
                   index=["Alice", "Bob", "Carol", "Dave"])
print(df3)

# ============================================================
#  4. From Pandas Series
# ============================================================
print("\n--- From Series ---")

s1 = pd.Series([85, 90, 78], name="Math",    index=["Alice","Bob","Carol"])
s2 = pd.Series([92, 88, 95], name="Science", index=["Alice","Bob","Carol"])
s3 = pd.Series([78, 83, 91], name="English", index=["Alice","Bob","Carol"])

df4 = pd.DataFrame({"Math": s1, "Science": s2, "English": s3})
print(df4)

# ============================================================
#  5. Setting and Resetting Index
# ============================================================
print("\n--- Index Management ---")

df5 = pd.DataFrame({
    "order_id": [1001, 1002, 1003, 1004],
    "customer": ["TechCorp", "MediCare", "RetailPlus", "EduLearn"],
    "total"   : [1899.98, 89.97, 749.97, 599.99]
})
print("Default integer index:")
print(df5)

# Set a column as the index
df5_idx = df5.set_index("order_id")
print("\nWith order_id as index:")
print(df5_idx)

# Reset index back to integers
df5_reset = df5_idx.reset_index()
print("\nReset index:")
print(df5_reset)

# ============================================================
#  6. Data Types and Type Conversion
# ============================================================
print("\n--- Data Types ---")

df6 = pd.DataFrame({
    "name"    : ["Alice", "Bob", "Carol"],
    "age"     : ["32", "28", "35"],       # stored as string — WRONG!
    "salary"  : [72000.0, 58000.0, 75000.0],
    "hire_date": ["2020-03-15", "2021-07-01", "2019-11-20"],
    "active"  : [1, 0, 1]                # stored as int
})
print("Before type conversion:")
print(df6.dtypes)

# Fix the types
df6["age"]       = df6["age"].astype(int)
df6["hire_date"] = pd.to_datetime(df6["hire_date"])
df6["active"]    = df6["active"].astype(bool)
print("\nAfter type conversion:")
print(df6.dtypes)
print(df6)

# ============================================================
#  7. Selecting Specific Columns and Reordering
# ============================================================
print("\n--- Column Selection & Reordering ---")

print("Original columns:", df.columns.tolist())
# Reorder columns
df_reordered = df[["product", "category", "price", "stock", "in_stock"]]
print("Reordered:\n", df_reordered)

# ============================================================
#  8. Useful Creation Shortcuts
# ============================================================
print("\n--- Useful Shortcuts ---")

# Date range index
dates = pd.date_range("2024-01-01", periods=5, freq="W")
df_ts = pd.DataFrame({
    "revenue": [12500, 18700, 9800, 21300, 15600],
    "units"  : [125, 187, 98, 213, 156]
}, index=dates)
print("Time-series DataFrame:")
print(df_ts)

# Empty DataFrame with defined schema
schema = pd.DataFrame(columns=["id", "name", "score", "grade"])
print(f"\nEmpty DataFrame with schema:\n{schema}")
print(f"Columns: {schema.columns.tolist()}")

# DataFrame from range
df_range = pd.DataFrame({"x": range(1,6),
                          "x_squared": [i**2 for i in range(1,6)],
                          "x_cubed"  : [i**3 for i in range(1,6)]})
print("\nMath table:\n", df_range)

# ============================================================
# SAMPLE OUTPUT:
# Shape: (5, 5)
# Before type conversion: age object, hire_date object
# After type conversion : age int64, hire_date datetime64
# ============================================================
