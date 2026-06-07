# ============================================================
# pandas_cheatsheet.py
# The Ultimate Pandas Reference for Data Analysis & ML
# ============================================================

import pandas as pd
import numpy as np

print("=" * 60)
print("  PANDAS CHEAT SHEET — Run Me Anytime!")
print("=" * 60)

# Quick setup
df = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
emp = pd.read_csv("employee_data.csv")

# ============================================================
#  SECTION 1: CREATING DATA
# ============================================================
print("\n── SECTION 1: CREATING DATA ──")

s  = pd.Series([1,2,3], index=["a","b","c"], name="vals")
df1 = pd.DataFrame({"A":[1,2,3], "B":[4,5,6]})
df2 = pd.DataFrame([{"name":"Alice","age":30},{"name":"Bob","age":25}])
df3 = pd.DataFrame(np.random.rand(4,3), columns=["x","y","z"])
df_dates = pd.DataFrame({"v":[1,2,3]},
    index=pd.date_range("2024-01-01", periods=3, freq="D"))

print("Series:\n", s)
print("From dict:\n", df1)
print("From records:\n", df2)

# ============================================================
#  SECTION 2: READING & WRITING
# ============================================================
print("\n── SECTION 2: READING & WRITING ──")
print("""
  pd.read_csv("file.csv")                  # basic
  pd.read_csv("file.csv",
      parse_dates=["date"],                # parse date cols
      usecols=["a","b","c"],               # select cols
      nrows=1000,                          # limit rows
      dtype={"id":str},                    # force dtypes
      na_values=["-","NA","N/A"])          # custom NaNs
  pd.read_excel("file.xlsx", sheet_name="Sheet1")
  pd.read_json("file.json")
  pd.read_sql(query, connection)

  df.to_csv("out.csv", index=False)
  df.to_excel("out.xlsx", sheet_name="Data", index=False)
  df.to_json("out.json", orient="records")
  df.to_dict("records")                    # list of dicts
  df.to_numpy()                            # → NumPy array
""")

# ============================================================
#  SECTION 3: EXPLORATION
# ============================================================
print("── SECTION 3: EXPLORATION ──")

print(f"df.shape        : {df.shape}")
print(f"df.dtypes       :\n{df.dtypes}")
print(f"df.head(3)      :\n{df.head(3)}")
df.info()
print(f"df.describe()   :\n{df.describe().round(2)}")
print(f"df.nunique()    :\n{df.nunique()}")
print(f"df.isnull().sum():\n{df.isnull().sum()}")
print(f"df.duplicated().sum(): {df.duplicated().sum()}")

# ============================================================
#  SECTION 4: SELECTION
# ============================================================
print("\n── SECTION 4: SELECTION ──")

col   = df["revenue"]                    # single col → Series
cols  = df[["product","revenue"]]        # multi col → DF
row   = df.loc[0]                        # row by label
cell  = df.loc[0, "product"]            # cell by label
rows  = df.iloc[0:5]                     # rows by position
cells = df.iloc[0:3, 2:5]              # rows+cols by position

mask  = df["revenue"] > 1000            # boolean mask
filt  = df[mask]                         # filter rows
multi = df[(df["region"]=="North") & (df["revenue"]>500)]
qry   = df.query("region == 'North' and revenue > 500")

print(f"Single col type : {type(col)}")
print(f"Multi col type  : {type(cols)}")
print(f"Boolean filter  : {len(filt)} rows")
print(f"isin filter     : {len(df[df['region'].isin(['North','South'])])} rows")
print(f"between filter  : {len(df[df['revenue'].between(500,2000)])} rows")

# ============================================================
#  SECTION 5: MANIPULATION
# ============================================================
print("\n── SECTION 5: MANIPULATION ──")

# Add/modify columns
df["tax"] = df["revenue"] * 0.1
df["tier"] = np.where(df["revenue"] > 1000, "High", "Low")
df = df.assign(margin=lambda x: (x["revenue"]/x["unit_price"]/x["quantity"]*100).round(1))

# Rename
df.rename(columns={"tax":"tax_10pct"}, inplace=True)
# Drop
df.drop(columns=["tax_10pct","tier","margin"], inplace=True)
# Sort
df_sorted = df.sort_values("revenue", ascending=False)
# Sort multiple
df_sorted2 = df.sort_values(["region","revenue"], ascending=[True,False])
# Reset index
df_reset = df.reset_index(drop=True)

print(f"Added & dropped columns: {df.columns.tolist()}")

# ============================================================
#  SECTION 6: MISSING DATA
# ============================================================
print("\n── SECTION 6: MISSING DATA ──")
print("""
  df.isnull().sum()                    # count nulls per col
  df.notnull().all(axis=1)            # fully complete rows
  df.dropna()                          # drop any null row
  df.dropna(how='all')                 # drop all-null rows
  df.dropna(subset=["a","b"])          # drop if a or b null
  df.fillna(0)                         # fill with constant
  df.fillna(df.mean(numeric_only=True)) # fill with mean
  df["col"].fillna(method="ffill")     # forward fill
  df["col"].fillna(method="bfill")     # backward fill
  df["col"].interpolate()              # linear interpolation
  df.groupby("dept")["sal"].transform(
      lambda x: x.fillna(x.median()))  # group-wise fill
""")

# ============================================================
#  SECTION 7: GROUPBY
# ============================================================
print("── SECTION 7: GROUPBY ──")

g1 = df.groupby("region")["revenue"].sum().round(2)
g2 = df.groupby("salesperson")["revenue"].agg(["sum","mean","count"]).round(2)
g3 = df.groupby(["region","category"])["revenue"].sum().unstack(fill_value=0).round(2)
g4 = df.groupby("region")["revenue"].transform("mean")  # keeps index

print("Sum by region:\n", g1)
print("\nAgg by salesperson:\n", g2.head(3))
print("\nUnstacked pivot:\n", g3)
print(f"\nTransform mean (first 5): {g4.head().tolist()}")

# ============================================================
#  SECTION 8: MERGE / JOIN
# ============================================================
print("\n── SECTION 8: MERGE / JOIN ──")
print("""
  pd.merge(df1, df2, on="key")           # inner join
  pd.merge(df1, df2, on="key", how="left")  # left join
  pd.merge(df1, df2, on="key", how="right") # right join
  pd.merge(df1, df2, on="key", how="outer") # full outer
  pd.merge(df1, df2,
      left_on="name", right_on="full_name") # diff col names
  pd.concat([df1, df2], ignore_index=True)  # stack rows
  pd.concat([df1, df2], axis=1)             # stack cols
""")

# ============================================================
#  SECTION 9: STRING OPERATIONS
# ============================================================
print("── SECTION 9: STRING OPERATIONS (.str) ──")

s = df["product"]
print(f"upper          : {s.str.upper().head(2).tolist()}")
print(f"lower          : {s.str.lower().head(2).tolist()}")
print(f"strip          : {pd.Series(['  hi  ']).str.strip().tolist()}")
print(f"contains 'Pro' : {s.str.contains('Pro').sum()} matches")
print(f"startswith 'L' : {s.str.startswith('L').sum()} matches")
print(f"replace        : {s.str.replace('Pro','Plus').head(2).tolist()}")
print(f"split          : {s.str.split(' ').head(2).tolist()}")
print(f"len            : {s.str.len().head(3).tolist()}")
print(f"extract        : {s.str.extract(r'(\\w+)').head(2)[0].tolist()}")

# ============================================================
#  SECTION 10: DATETIME OPERATIONS
# ============================================================
print("\n── SECTION 10: DATETIME (.dt) ──")

d = df["date"]
print(f"year           : {d.dt.year.head(3).tolist()}")
print(f"month          : {d.dt.month.head(3).tolist()}")
print(f"day_name()     : {d.dt.day_name().head(3).tolist()}")
print(f"quarter        : {d.dt.quarter.head(3).tolist()}")
print(f"strftime       : {d.dt.strftime('%d %b %Y').head(2).tolist()}")
print(f"to_period('M') : {d.dt.to_period('M').head(2).tolist()}")
print("""
  pd.to_datetime(series)              # parse any format
  pd.date_range("2024-01",periods=6,freq="MS")  # monthly
  df.set_index("date").resample("W").sum()       # weekly agg
  (today - df["date"]).dt.days        # days difference
  df["date"] + pd.Timedelta(days=7)   # add 7 days
  df["date"] + pd.DateOffset(months=1)# add 1 month
""")

# ============================================================
#  SECTION 11: APPLY / MAP
# ============================================================
print("── SECTION 11: APPLY / MAP ──")
print("""
  s.map(func)                # element-wise on Series
  s.map({"a":1,"b":2})       # dictionary mapping
  df["col"].apply(func)      # element-wise on column
  df.apply(func, axis=1)     # row-wise on DataFrame
  df.apply(func, axis=0)     # column-wise on DataFrame
  df.map(func)               # element-wise on whole DF
  np.vectorize(func)(series) # fast vectorized version
""")

# ============================================================
#  SECTION 12: PIVOT & RESHAPE
# ============================================================
print("── SECTION 12: PIVOT & RESHAPE ──")
print("""
  pd.pivot_table(df,
      values="revenue",  index="region",
      columns="category", aggfunc="sum",
      fill_value=0, margins=True)      # with totals

  df.pivot(index="month", columns="product", values="rev")
  df.melt(id_vars=["name"], var_name="subject", value_name="score")
  pd.crosstab(df["region"], df["category"])
  df.stack()     # wide → long (col labels → row index)
  df.unstack()   # long → wide (row index → col labels)
""")

# ============================================================
#  SECTION 13: ML DATA PREPARATION
# ============================================================
print("── SECTION 13: ML DATA PREPARATION ──")

# Z-score normalization
num_cols = emp.select_dtypes("number").columns
X = emp[num_cols].copy()
X_scaled = (X - X.mean()) / X.std()
print(f"Scaled columns: {X_scaled.columns.tolist()}")
print(f"Mean ≈ 0: {X_scaled.mean().round(8).tolist()}")

# Label encoding
dept_codes = emp["department"].astype("category").cat.codes
print(f"\nDept codes: {dict(zip(emp['department'].unique(), dept_codes.unique()))}")

# One-hot encoding
dept_ohe = pd.get_dummies(emp["department"], prefix="dept")
print(f"One-hot shape: {dept_ohe.shape}")
print(dept_ohe.head(3))

# Train/test split
from sklearn.model_selection import train_test_split
X_full = emp[["age","salary","performance_score","years_experience"]]
y_full = emp["department"]
X_tr, X_te, y_tr, y_te = train_test_split(X_full, y_full, test_size=0.2, random_state=42)
print(f"\nTrain: {X_tr.shape}  Test: {X_te.shape}")

# ============================================================
#  SECTION 14: COMMON DATA ANALYST PATTERNS
# ============================================================
print("\n── SECTION 14: ANALYST PATTERNS ──")
print("""
  # Revenue YoY / MoM growth
  df["MoM"] = df["revenue"].pct_change() * 100

  # Running total
  df["cumulative_rev"] = df["revenue"].cumsum()

  # Rolling average (7-day)
  df.set_index("date")["revenue"].rolling(7).mean()

  # Rank within group
  df["rank"] = df.groupby("dept")["salary"].rank(ascending=False)

  # Pareto / 80-20 rule
  prod_rev = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
  prod_rev_pct = (prod_rev.cumsum() / prod_rev.sum() * 100)

  # Correlation matrix
  df.select_dtypes("number").corr()

  # Frequency table
  df["category"].value_counts(normalize=True) * 100

  # Conditional aggregation
  df[df["region"]=="North"].groupby("product")["revenue"].sum()

  # Cross-tabulation
  pd.crosstab(df["region"], df["category"], margins=True)
""")

print("=" * 60)
print("  Pandas Cheat Sheet Complete! ✅")
print("=" * 60)

# ============================================================
# KEY RULES TO REMEMBER:
# 1. .loc[]  → label-based  (df.loc[0, "col"])
# 2. .iloc[] → integer-based (df.iloc[0, 2])
# 3. Boolean conditions need () and use & | ~ not and/or/not
# 4. Slices create VIEWS not copies → use .copy() to be safe
# 5. .apply() is slow → prefer .str., .dt., vectorized math
# 6. Always parse_dates=["col"] when reading CSVs with dates
# 7. Use astype("category") for string cols with few unique values
# 8. groupby().agg() is faster than groupby().apply()
# ============================================================
