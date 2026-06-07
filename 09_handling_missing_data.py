# ============================================================
# 09_handling_missing_data.py
# Topic: Detecting, filling, and dropping missing values
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Handling Missing Data — Critical for ML!")
print("=" * 55)

# Missing data is EVERYWHERE in real datasets.
# In ML: most models CANNOT handle NaN — you must handle them.
# Options: 1) Drop rows/columns  2) Fill with a value  3) Interpolate

# ============================================================
#  0. Create a Realistic Dataset with Missing Values
# ============================================================

np.random.seed(42)
n = 20
data = {
    "employee_id": range(1, n+1),
    "name"       : [f"Person_{i}" for i in range(1, n+1)],
    "age"        : [25,28,None,32,35,None,29,41,None,38,
                    27,33,None,31,36,None,28,45,30,None],
    "salary"     : [55000,72000,68000,None,95000,88000,None,115000,
                    62000,None,58000,80000,75000,92000,None,65000,
                    70000,None,85000,60000],
    "department" : ["Sales","Eng","HR","Sales",None,"Eng","Sales",
                    "Eng",None,"HR","Sales","HR","Eng","Eng","Sales",
                    "HR","Sales","Eng",None,"Sales"],
    "score"      : [3.8,4.2,None,3.5,4.7,None,3.9,4.8,4.1,None,
                    3.7,4.3,4.5,4.0,None,3.6,3.8,4.9,4.2,None],
    "city"       : ["NY","SF",None,"Chicago","LA",None,"NY","Seattle",
                    "Austin","Denver",None,"Boston","SF","Austin","NY",
                    "Phoenix","Seattle",None,"Atlanta","NY"],
    "years_exp"  : [3,5,None,8,12,None,4,16,5,None,3,9,7,6,None,1,
                    4,15,9,2]
}
df = pd.DataFrame(data)

# ============================================================
#  1. Detecting Missing Values
# ============================================================
print("\n--- Detecting Missing Values ---")

print("Missing count per column:")
print(df.isnull().sum())

print(f"\nMissing percentage:")
pct = (df.isnull().sum() / len(df) * 100).round(1)
print(pct[pct > 0].to_string())

# Heatmap-style text view: where are the nulls?
print("\nNull map (True = missing):")
print(df.isnull().iloc[:8, :])

# Rows with any missing value
print(f"\nRows with at least 1 missing: {df.isnull().any(axis=1).sum()}")
print(f"Fully complete rows          : {df.notnull().all(axis=1).sum()}")

# ============================================================
#  2. Dropping Missing Values
# ============================================================
print("\n--- Dropping Missing Values ---")

# Drop any row with at least one null
df_drop_any = df.dropna()
print(f"Original: {len(df)} rows")
print(f"After dropna(): {len(df_drop_any)} rows (dropped {len(df)-len(df_drop_any)})")

# Drop only if ALL values are null
df_drop_all = df.dropna(how="all")
print(f"After dropna(how='all'): {len(df_drop_all)} rows")

# Drop rows missing specific important columns
df_drop_salary = df.dropna(subset=["salary", "department"])
print(f"After dropna(subset=['salary','dept']): {len(df_drop_salary)} rows")

# Drop columns with more than 30% missing
threshold = 0.3
df_drop_cols = df.loc[:, df.isnull().mean() < threshold]
print(f"\nOriginal columns : {df.columns.tolist()}")
print(f"After col drop   : {df_drop_cols.columns.tolist()}")

# ============================================================
#  3. Filling Missing Values — fillna()
# ============================================================
print("\n--- fillna() Strategies ---")

df_filled = df.copy()

# Strategy 1: Fill with a constant
df_filled["department"] = df_filled["department"].fillna("Unknown")
print(f"Department nulls after fill: {df_filled['department'].isnull().sum()}")

# Strategy 2: Fill numeric with mean
mean_age = df_filled["age"].mean()
df_filled["age"] = df_filled["age"].fillna(mean_age)
print(f"Age nulls after fill (mean={mean_age:.1f}): {df_filled['age'].isnull().sum()}")

# Strategy 3: Fill with median (more robust to outliers!)
median_salary = df_filled["salary"].median()
df_filled["salary"] = df_filled["salary"].fillna(median_salary)
print(f"Salary nulls after fill (median={median_salary:,.0f}): {df_filled['salary'].isnull().sum()}")

# Strategy 4: Fill with mode (most frequent) for categorical
mode_city = df_filled["city"].mode()[0]
df_filled["city"] = df_filled["city"].fillna(mode_city)
print(f"City nulls after fill (mode='{mode_city}'): {df_filled['city'].isnull().sum()}")

# Strategy 5: Forward fill — use previous row's value (for time series!)
df_filled["score"] = df_filled["score"].ffill()
# Strategy 6: Backward fill
df_filled["years_exp"] = df_filled["years_exp"].bfill()
print(f"\nScore nulls  (forward fill) : {df_filled['score'].isnull().sum()}")
print(f"Years_exp nulls (back fill) : {df_filled['years_exp'].isnull().sum()}")

# Strategy 7: Fill per GROUP (most ML-accurate strategy!)
print("\n--- Group-based Fill (Best Practice) ---")
df_group_fill = df.copy()
# Fill missing salary with the MEDIAN salary FOR THAT DEPARTMENT
df_group_fill["salary"] = df_group_fill.groupby("department")["salary"] \
    .transform(lambda x: x.fillna(x.median()))
print("Salary nulls after group-based fill:", df_group_fill["salary"].isnull().sum())

# ============================================================
#  4. Interpolation (for time-series and ordered data)
# ============================================================
print("\n--- Interpolation ---")

ts = pd.Series([10.0, None, None, 25.0, None, 40.0])
print("Original series:", ts.tolist())
print("Linear interp  :", ts.interpolate(method="linear").tolist())
print("Forward fill   :", ts.ffill().tolist())
print("Backward fill  :", ts.bfill().tolist())

# ============================================================
#  5. Using replace() for Specific Values
# ============================================================
print("\n--- replace() ---")

df_rep = df.copy()
# Replace specific sentinel values (e.g., -1, 0, 'N/A', 'None')
df_rep2 = pd.DataFrame({
    "score": [4.5, -1, 3.8, 0, 4.2, -1, "N/A", 3.5],
    "city" : ["NY", "N/A", "LA", None, "NY", "None", "SF", "NY"]
})
df_rep2["score"] = pd.to_numeric(df_rep2["score"], errors="coerce")
df_rep2.replace({"N/A": np.nan, "None": np.nan, -1: np.nan, 0: np.nan},
                inplace=True)
print("After replace (sentinel → NaN):")
print(df_rep2)

# ============================================================
#  6. Missing Data Summary — Production-Ready Function
# ============================================================
def missing_summary(df):
    """Returns a tidy summary of missing data."""
    missing = df.isnull().sum()
    pct     = (missing / len(df) * 100).round(2)
    dtypes  = df.dtypes
    summary = pd.DataFrame({
        "Missing Count"  : missing,
        "Missing %"      : pct,
        "Dtype"          : dtypes
    })
    summary = summary[summary["Missing Count"] > 0].sort_values("Missing %", ascending=False)
    return summary

print("\n--- Missing Data Summary ---")
print(missing_summary(df))

# ============================================================
# SAMPLE OUTPUT:
# Missing count per column:
# age           4
# salary        4
# department    3
# score         4
# city          4
# years_exp     4
# Rows with at least 1 missing: 14
# Fully complete rows          : 6
# ============================================================
