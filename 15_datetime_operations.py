# ============================================================
# 15_datetime_operations.py
# Topic: Date parsing, .dt accessor, resampling, time arithmetic
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  DateTime Operations — Working with Dates & Time")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Parsing Dates
# ============================================================
print("\n--- Parsing Dates ---")

# Different date formats
dates_raw = pd.Series([
    "2024-01-15",
    "15/01/2024",
    "January 15, 2024",
    "Jan 15 2024",
    "15-Jan-2024"
])

# pd.to_datetime() handles most formats automatically
parsed = pd.to_datetime(dates_raw, format="mixed", dayfirst=True)
print("Parsed dates:")
print(parsed)
print(f"dtype: {parsed.dtype}")

# Unix timestamps (seconds since 1970-01-01)
unix_ts = pd.Series([1704067200, 1706745600, 1709251200])
from_unix = pd.to_datetime(unix_ts, unit="s")
print("\nFrom Unix timestamps:")
print(from_unix)

# ============================================================
#  2. The .dt Accessor — Extract Date Parts
# ============================================================
print("\n--- .dt Accessor ---")

dates = df["date"]
print("Sample dates:")
print(dates.head(8).tolist())

print(f"\n.dt.year         : {dates.dt.year.head(5).tolist()}")
print(f".dt.month        : {dates.dt.month.head(5).tolist()}")
print(f".dt.day          : {dates.dt.day.head(5).tolist()}")
print(f".dt.hour         : {dates.dt.hour.head(3).tolist()}")
print(f".dt.quarter      : {dates.dt.quarter.head(5).tolist()}")
print(f".dt.dayofweek    : {dates.dt.dayofweek.head(5).tolist()}  (0=Mon)")
print(f".dt.day_name()   : {dates.dt.day_name().head(5).tolist()}")
print(f".dt.month_name() : {dates.dt.month_name().head(5).tolist()}")
print(f".dt.is_month_end : {dates.dt.is_month_end.head(5).tolist()}")
print(f".dt.strftime     : {dates.dt.strftime('%d %b %Y').head(3).tolist()}")
print(f".dt.to_period('M'): {dates.dt.to_period('M').head(3).tolist()}")
print(f".dt.to_period('Q'): {dates.dt.to_period('Q').head(3).tolist()}")

# ============================================================
#  3. Date Arithmetic
# ============================================================
print("\n--- Date Arithmetic ---")

today = pd.Timestamp("2024-12-31")

# Employee tenure
emp["tenure_days"]  = (today - emp["hire_date"]).dt.days
emp["tenure_years"] = (emp["tenure_days"] / 365.25).round(1)
emp["tenure_label"] = emp["tenure_years"].apply(
    lambda y: f"{int(y)}y {int((y%1)*12)}m"
)
print("Employee tenure:")
print(emp[["name","hire_date","tenure_years","tenure_label"]].head(8))

# Days since last order
df["days_ago"] = (today - df["date"]).dt.days
print("\nDays since each order:")
print(df[["date","product","days_ago"]].head(5))

# Add days / months / years
df["delivery_date"]   = df["date"] + pd.Timedelta(days=3)
df["followup_date"]   = df["date"] + pd.DateOffset(months=1)
df["annual_review"]   = df["date"] + pd.DateOffset(years=1)
print("\nDerived dates:")
print(df[["date","delivery_date","followup_date"]].head(4))

# ============================================================
#  4. Date Filtering
# ============================================================
print("\n--- Date Filtering ---")

# Filter between two dates
q1 = df[df["date"].between("2024-01-01", "2024-03-31")]
print(f"Q1 (Jan-Mar 2024)  : {len(q1)} orders")

# Filter by month
march = df[df["date"].dt.month == 3]
print(f"March 2024 orders  : {len(march)}")

# Filter by day of week (0=Monday, 5=Saturday, 6=Sunday)
weekday_orders = df[df["date"].dt.dayofweek < 5]
print(f"Weekday orders     : {len(weekday_orders)}")

# Orders in the last N days
cutoff = df["date"].max() - pd.Timedelta(days=60)
recent = df[df["date"] >= cutoff]
print(f"Last 60 days       : {len(recent)}")

# ============================================================
#  5. date_range() — Generating Date Sequences
# ============================================================
print("\n--- date_range() ---")

# Daily
daily = pd.date_range("2024-01-01", "2024-01-07", freq="D")
print("Daily:", daily.tolist())

# Weekly
weekly = pd.date_range("2024-01-01", periods=6, freq="W-MON")  # Every Monday
print("Weekly (Mon):", weekly.tolist())

# Monthly (first of each month)
monthly = pd.date_range("2024-01-01", periods=6, freq="MS")
print("Monthly (1st):", monthly.tolist())

# Business days only
bizdays = pd.bdate_range("2024-01-01", "2024-01-14")
print(f"Business days Jan 1-14: {len(bizdays)} days")

# ============================================================
#  6. Resampling — Aggregating by Time Period
# ============================================================
print("\n--- Resampling (Time Series Aggregation) ---")

df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
ts_df = df.set_index("date").sort_index()

# Resample to weekly total revenue
weekly_rev = ts_df["revenue"].resample("W").sum().round(2)
print("Weekly total revenue:")
print(weekly_rev)

# Monthly aggregation
monthly_agg = ts_df["revenue"].resample("ME").agg(
    Total="sum", Count="count", Avg="mean"
).round(2)
print("\nMonthly aggregation:")
print(monthly_agg)

# ============================================================
#  7. Period and Timezone Operations
# ============================================================
print("\n--- Period Operations ---")

# Convert to Period for month-level analysis
df["period_m"] = df["date"].dt.to_period("M")
df["period_q"] = df["date"].dt.to_period("Q")

monthly_orders = df.groupby("period_m")["order_id"].count()
print("Orders per month:")
print(monthly_orders)

quarterly_rev = df.groupby("period_q")["revenue"].sum().round(2)
print("\nRevenue per quarter:")
print(quarterly_rev)

# ============================================================
# SAMPLE OUTPUT:
# Employee tenure: Alice = 4.8 years, Karen Thomas = 7.1 years
# Weekly total revenue: fluctuates $500–$6000
# Monthly orders: Jan=8, Feb=8, Mar=9, Apr=9, May=9, Jun=7 (approx)
# ============================================================
