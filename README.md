# 🐼 Pandas for Beginners — 20 Programs

A complete, beginner-friendly Pandas tutorial in 20 standalone programs.  
Goes from absolute basics to real-world Data Analysis and ML data preparation.

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Any Program
```bash
python 01_pandas_intro.py
python 20_sales_dashboard_project.py
```

> **Tip:** Run files from the `pandas_for_beginners/` directory so CSV paths work correctly.

---

## ✅ Prerequisites

- Python 3.8+
- Basic Python knowledge (files 01–20 build progressively)
- NumPy basics helpful (see `numpy_for_beginners/`)

---

## 📂 File List & Concepts

| # | File | Concepts |
|---|------|----------|
| 01 | `01_pandas_intro.py` | What is Pandas, Series vs DataFrame, workflow overview |
| 02 | `02_series_basics.py` | Series creation, indexing, stats, map, missing values |
| 03 | `03_dataframe_creation.py` | All creation methods, index, dtypes, type conversion |
| 04 | `04_read_csv.py` | read_csv(), usecols, nrows, parse_dates, to_csv() |
| 05 | `05_dataframe_info.py` | info(), describe(), nunique, isnull, memory, quick_eda |
| 06 | `06_select_columns.py` | [], .loc[], .iloc[], boolean indexing, .query() |
| 07 | `07_filter_rows.py` | isin(), between(), .str.contains(), date filter, dedup |
| 08 | `08_sorting_data.py` | sort_values(), nlargest(), rank(), multi-sort |
| 09 | `09_handling_missing_data.py` | dropna, fillna, interpolate, group-based fill |
| 10 | `10_add_update_columns.py` | assign(), np.where, date parts, rename, drop, ML features |
| 11 | `11_groupby_basics.py` | groupby, agg, transform, filter, date grouping |
| 12 | `12_merge_dataframes.py` | inner/left/right/outer join, concat, merge_asof |
| 13 | `13_apply_functions.py` | map(), apply(), lambda, row-wise, multi-return |
| 14 | `14_string_operations.py` | .str accessor, clean, split, extract, regex, real-world clean |
| 15 | `15_datetime_operations.py` | .dt accessor, date_range, resample, arithmetic |
| 16 | `16_pivot_tables.py` | pivot_table, pivot, melt, stack/unstack, crosstab |
| 17 | `17_data_visualization.py` | Line, bar, pie, scatter, histogram, box, heatmap charts |
| 18 | `18_excel_processing.py` | read_excel, to_excel, multi-sheet, openpyxl formatting |
| 19 | `19_data_cleaning_project.py` | Full pipeline: messy → clean, types, outliers, validate |
| 20 | `20_sales_dashboard_project.py` | End-to-end: KPIs, leaderboard, regional, pivot, reports |
| — | `pandas_cheatsheet.py` | Complete reference — all operations in one runnable file |

---

## 📁 Data Files

| File | Rows | Description |
|------|------|-------------|
| `sales_data.csv` | 50 | Orders: date, region, salesperson, product, qty, price, discount |
| `employee_data.csv` | 25 | Staff: name, dept, salary, hire_date, performance, city |

---

## 📖 Recommended Learning Path

```
Week 1 — Core Basics    : Files 01–05  (what, create, load, explore)
Week 2 — Selecting Data : Files 06–08  (select, filter, sort)
Week 3 — Transforming   : Files 09–11  (clean, add, groupby)
Week 4 — Combining      : Files 12–13  (merge, apply)
Week 5 — Advanced       : Files 14–16  (strings, dates, pivot)
Week 6 — Real-World     : Files 17–20  (viz, Excel, cleaning, project)
```

---

## 🧰 Key Concepts Quick Reference

### Reading Data
```python
df = pd.read_csv("file.csv", parse_dates=["date"])
df = pd.read_excel("file.xlsx", sheet_name="Sheet1")
```

### Exploring Data
```python
df.shape          # (rows, cols)
df.info()         # types + nulls
df.describe()     # stats summary
df.isnull().sum() # missing count
df.value_counts() # frequency
```

### Selecting
```python
df["col"]                    # single column
df[["a","b"]]                # multiple columns
df.loc[0, "col"]             # by label
df.iloc[0, 2]                # by position
df[df["col"] > 100]          # filter rows
df.query("region == 'North'")# SQL-style filter
```

### Transforming
```python
df["new"] = df["a"] * df["b"]              # computed column
df["cat"] = np.where(df["x"]>5,"H","L")   # conditional
df["y"]   = df["date"].dt.year             # date part
df["z"]   = df["name"].str.upper()         # string op
```

### GroupBy
```python
df.groupby("region")["revenue"].sum()
df.groupby("region").agg({"revenue":["sum","mean"]})
df.groupby("region")["revenue"].transform("mean")  # keep index
```

### Merging
```python
pd.merge(df1, df2, on="key", how="left")
pd.concat([df1, df2], ignore_index=True)
```

---

## 🤖 ML Data Preparation with Pandas

```python
# Drop irrelevant columns
X = df.drop(columns=["id","target"])

# Handle missing values
X = X.fillna(X.median(numeric_only=True))

# Z-score normalization
X_scaled = (X - X.mean()) / X.std()

# One-hot encoding
X_encoded = pd.get_dummies(X, columns=["department"])

# Convert to NumPy for sklearn
X_np = X_encoded.to_numpy()
```

---

## 🏆 After This Course, You Can:

- Load any CSV, Excel, or JSON file
- Explore and profile a new dataset in minutes
- Clean messy real-world data confidently
- Build pivot tables and group-by reports
- Merge multiple data sources
- Create charts and visualizations
- Prepare data for ML models
- Write production-ready data pipelines

---

## 📊 Next Steps in the Data Science Stack

| Library | Builds On | Purpose |
|---------|-----------|---------|
| **Matplotlib/Seaborn** | Pandas/NumPy | Advanced visualization |
| **Scikit-learn** | Pandas/NumPy | ML models |
| **SQL** | Pandas logic | Database queries |
| **Plotly/Dash** | Pandas | Interactive dashboards |
| **TensorFlow/PyTorch** | NumPy | Deep learning |

---

*Happy Analyzing! 🐼✨*  
*"Data is the new oil — Pandas is the refinery."*
