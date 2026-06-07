# ============================================================
# 08_sorting_data.py
# Topic: sort_values(), sort_index(), rank(), nlargest(), nsmallest()
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Sorting Data")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. sort_values() — Sort by Column Values
# ============================================================
print("\n--- sort_values() ---")

# Ascending (default)
sorted_asc = df.sort_values("revenue")
print("Lowest 5 revenue orders:")
print(sorted_asc[["salesperson","product","quantity","revenue"]].head())

# Descending
sorted_desc = df.sort_values("revenue", ascending=False)
print("\nTop 5 revenue orders:")
print(sorted_desc[["salesperson","product","quantity","revenue"]].head())

# ============================================================
#  2. Multi-Column Sort
# ============================================================
print("\n--- Multi-Column Sort ---")

# Sort by region (A-Z), then by revenue (high-to-low)
multi_sorted = df.sort_values(
    by=["region", "revenue"],
    ascending=[True, False]
)
print("Sorted by region ASC, revenue DESC:")
print(multi_sorted[["region","salesperson","product","revenue"]].head(10))

# Sort employees by department, then by salary descending
emp_sorted = emp.sort_values(
    by=["department", "salary"],
    ascending=[True, False]
)
print("\nEmployees sorted by dept, then salary (desc):")
print(emp_sorted[["name","department","salary","role"]].head(10))

# ============================================================
#  3. sort_index()
# ============================================================
print("\n--- sort_index() ---")

# Sort by the DataFrame index
df_rev_idx = df.sort_index(ascending=False)
print("Reverse index sort (last rows first):")
print(df_rev_idx[["order_id","product","revenue"]].head())

# Sort alphabetically when index is strings
df_named = df.set_index("salesperson")
sorted_idx = df_named.sort_index()
print(f"\nSorted by salesperson index:")
print(sorted_idx[["product","quantity","revenue"]].head(6))

# ============================================================
#  4. nlargest() and nsmallest() — Quick Top/Bottom N
# ============================================================
print("\n--- nlargest() and nsmallest() ---")

# Top 5 orders by revenue
top5 = df.nlargest(5, "revenue")
print("Top 5 orders by revenue:")
print(top5[["date","salesperson","product","quantity","unit_price","revenue"]])

# Bottom 5 orders by revenue
bottom5 = df.nsmallest(5, "revenue")
print("\nBottom 5 orders by revenue:")
print(bottom5[["date","salesperson","product","quantity","revenue"]])

# Top 3 highest-paid employees
print("\nTop 3 highest-paid employees:")
print(emp.nlargest(3, "salary")[["name","department","salary","role"]])

# Bottom 3 salaries
print("\nBottom 3 salaries:")
print(emp.nsmallest(3, "salary")[["name","department","salary","role"]])

# ============================================================
#  5. rank() — Assigning Rankings
# ============================================================
print("\n--- rank() ---")

# Add revenue rank to each order
df_ranked = df.copy()
df_ranked["revenue_rank"] = df_ranked["revenue"].rank(
    ascending=False,
    method="dense"    # ties get same rank, no gaps
).astype(int)

print("Orders with revenue ranking:")
print(df_ranked.sort_values("revenue_rank")
      [["salesperson","product","revenue","revenue_rank"]].head(10))

# Rank employees by salary within each department
emp_ranked = emp.copy()
emp_ranked["dept_salary_rank"] = emp_ranked.groupby("department")["salary"] \
    .rank(ascending=False, method="dense").astype(int)
print("\nSalary rank within department:")
print(emp_ranked.sort_values(["department","dept_salary_rank"])
      [["name","department","salary","dept_salary_rank"]].head(12))

# ============================================================
#  6. Sorting for Reports — inplace and Chaining
# ============================================================
print("\n--- Sorting for Reports ---")

# Monthly revenue report — sorted by month then revenue
monthly_report = (
    df.assign(month=df["date"].dt.to_period("M"))
    .groupby(["month","region"])["revenue"]
    .sum()
    .round(2)
    .reset_index()
    .sort_values(["month","revenue"], ascending=[True, False])
)
print("Monthly revenue by region (sorted):")
print(monthly_report.head(12))

# ============================================================
#  7. Stable Sort — Preserving Order of Equal Elements
# ============================================================
print("\n--- stable sort (kind='mergesort') ---")

# When ties exist, stable sort keeps original order
df_stable = df.sort_values("discount",
                            ascending=False,
                            kind="mergesort")    # stable
print("Sorted by discount (stable, ties keep original order):")
print(df_stable[["order_id","salesperson","discount","revenue"]].head(8))

# ============================================================
# SAMPLE OUTPUT:
# Top 5 orders by revenue:
# Laptop Pro × 3 = $2,699.97 (approx)
# Bottom 5 orders by revenue:
# Pen Set × 50 = $99.50 (approx)
# Top 3 highest-paid employees:
# Karen Thomas (Eng)  : $118,000
# Frank Miller (Eng)  : $115,000
# Tina Robinson (Eng) : $112,000
# ============================================================
