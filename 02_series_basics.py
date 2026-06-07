# ============================================================
# 02_series_basics.py
# Topic: Creating and working with Pandas Series
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Pandas Series — The Building Block")
print("=" * 55)

# A Series = 1D array + labels (index)
# It's like a dictionary that also behaves like an array.
# Every column in a DataFrame is a Series.

# ============================================================
#  1. Creating Series — Multiple Ways
# ============================================================
print("\n--- Creating Series ---")

# From a Python list (default integer index)
s1 = pd.Series([10, 20, 30, 40, 50])
print("From list (default index):")
print(s1)

# From a list with custom index
s2 = pd.Series([88, 72, 95, 61, 84],
               index=["Math", "English", "Science", "History", "Art"],
               name="Student_Scores")
print("\nFrom list with named index:")
print(s2)
print(f"Name: {s2.name}")

# From a Python dictionary (keys become index)
stock_prices = pd.Series({
    "AAPL": 182.50,
    "GOOGL": 141.80,
    "MSFT": 375.20,
    "AMZN": 185.10,
    "META": 490.30
})
print("\nFrom dictionary (stock prices):")
print(stock_prices)

# From a NumPy array
arr = np.linspace(0, 100, 6)
s3  = pd.Series(arr, index=[f"Day_{i}" for i in range(6)])
print("\nFrom NumPy array:")
print(s3)

# Scalar — broadcasts to fill all indices
s4 = pd.Series(42, index=["a", "b", "c", "d"])
print("\nFrom scalar (broadcast):")
print(s4)

# ============================================================
#  2. Accessing Elements
# ============================================================
print("\n--- Accessing Elements ---")

s = pd.Series([100, 200, 300, 400, 500],
              index=["a", "b", "c", "d", "e"])
print("Series s:")
print(s)

# By label (.loc)
print(f"\ns['b']        = {s['b']}")
print(f"s.loc['c']    = {s.loc['c']}")

# By position (.iloc)
print(f"s.iloc[0]     = {s.iloc[0]}")
print(f"s.iloc[-1]    = {s.iloc[-1]}")

# Slicing
print(f"\ns['b':'d']:\n{s['b':'d']}")       # label-based (inclusive!)
print(f"s.iloc[1:4]:\n{s.iloc[1:4]}")      # position-based (exclusive end)

# Multiple labels (fancy indexing)
print(f"\ns[['a','c','e']]:\n{s[['a','c','e']]}")

# ============================================================
#  3. Series Attributes
# ============================================================
print("\n--- Series Attributes ---")

print(f"s.values   : {s.values}")      # NumPy array
print(f"s.index    : {s.index.tolist()}")
print(f"s.dtype    : {s.dtype}")
print(f"s.shape    : {s.shape}")
print(f"s.size     : {s.size}")
print(f"s.name     : {s.name}")

# ============================================================
#  4. Vectorized Operations
# ============================================================
print("\n--- Vectorized Operations ---")

prices = pd.Series([999.99, 29.99, 249.99, 79.99, 449.99],
                   index=["Laptop","Mouse","Chair","Keyboard","Monitor"])
print("Prices:")
print(prices)

print(f"\nWith 10% discount:\n{(prices * 0.90).round(2)}")
print(f"\nExpensive items (>200):\n{prices[prices > 200]}")
print(f"\nLog prices:\n{np.log(prices).round(3)}")

# ============================================================
#  5. Series Statistical Methods
# ============================================================
print("\n--- Statistical Methods ---")

sales = pd.Series([12500, 18700, 9800, 21300, 15600, 8900, 19400],
                  index=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
print("Weekly Sales:")
print(sales)

print(f"\nmean()   : {sales.mean():>10,.2f}")
print(f"median() : {sales.median():>10,.2f}")
print(f"std()    : {sales.std():>10,.2f}")
print(f"min()    : {sales.min():>10,.2f}")
print(f"max()    : {sales.max():>10,.2f}")
print(f"sum()    : {sales.sum():>10,.2f}")
print(f"var()    : {sales.var():>10,.2f}")
print(f"\ndescribe():\n{sales.describe()}")

# ============================================================
#  6. Useful Series Methods
# ============================================================
print("\n--- Useful Methods ---")

cats = pd.Series(["cat","dog","cat","bird","dog","cat","fish","dog"])
print("Pet types:")
print(cats)

print(f"\nvalue_counts():\n{cats.value_counts()}")
print(f"\nunique()   : {cats.unique()}")
print(f"nunique()  : {cats.nunique()}")

# Sorting
print(f"\nsort_values():\n{sales.sort_values()}")
print(f"\nsort_index():\n{sales.sort_index()}")

# ============================================================
#  7. Missing Values in Series
# ============================================================
print("\n--- Missing Values ---")

s_missing = pd.Series([10, None, 30, np.nan, 50, None])
print("Series with missing values:")
print(s_missing)

print(f"\nisnull():\n{s_missing.isnull()}")
print(f"\nCount nulls: {s_missing.isnull().sum()}")
print(f"dropna()  :\n{s_missing.dropna()}")
print(f"fillna(0) :\n{s_missing.fillna(0)}")
print(f"fillna(mean):\n{s_missing.fillna(s_missing.mean())}")

# ============================================================
#  8. Series → DataFrame and back
# ============================================================
print("\n--- Series ↔ DataFrame ---")

# Series to DataFrame
df = stock_prices.reset_index()
df.columns = ["Ticker", "Price"]
print("Series → DataFrame:")
print(df)

# DataFrame column → Series
prices_series = df["Price"]
print(f"\nDF column → Series type: {type(prices_series)}")
print(f"Name: {prices_series.name}")

# ============================================================
# SAMPLE OUTPUT:
# Stock prices:
# AAPL     182.50
# GOOGL    141.80
# MSFT     375.20
# value_counts():
# cat     3
# dog     3
# bird    1
# fish    1
# ============================================================
