# ============================================================
# 13_apply_functions.py
# Topic: apply(), map(), applymap()/map(), lambda functions
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  apply() and map() — Custom Functions on Data")
print("=" * 55)

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
emp = pd.read_csv("employee_data.csv")

# ============================================================
#  1. .map() on a Series — Element-wise on one column
# ============================================================
print("\n--- .map() on Series ---")

# Map a function to each element in a column
df["product_code"] = df["product"].map({
    "Laptop Pro"     : "LP01",
    "Wireless Mouse" : "WM02",
    "Office Chair"   : "OC03",
    "Standing Desk"  : "SD04",
    "Keyboard"       : "KB05",
    "Webcam"         : "WC06",
    "Monitor 27in"   : "MN07",
    "Notebook A5"    : "NB08",
    "Pen Set"        : "PS09",
    "Whiteboard"     : "WB10"
})
print("Mapped product codes:")
print(df[["product","product_code"]].drop_duplicates().sort_values("product_code"))

# Map a lambda function
df["price_band"] = df["unit_price"].map(
    lambda p: "Premium" if p >= 400 else ("Mid" if p >= 80 else "Budget")
)
print("\nPrice bands:")
print(df[["product","unit_price","price_band"]].drop_duplicates())

# ============================================================
#  2. .apply() on a Series — More powerful than .map()
# ============================================================
print("\n--- .apply() on Series ---")

# Grade assignment function
def assign_grade(score):
    if   score >= 4.5: return "Excellent"
    elif score >= 4.0: return "Good"
    elif score >= 3.5: return "Average"
    else:              return "Needs Improvement"

emp["grade"] = emp["performance_score"].apply(assign_grade)
print("Performance grades:")
print(emp[["name","performance_score","grade"]].head(8))

# Lambda with apply
emp["salary_k"] = emp["salary"].apply(lambda s: f"${s/1000:.0f}k")
print("\nSalary in K format:")
print(emp[["name","salary","salary_k"]].head(6))

# Format a date column
df["date_label"] = df["date"].apply(lambda d: d.strftime("%d %b %Y"))
print("\nFormatted dates:")
print(df[["date","date_label"]].head(4))

# ============================================================
#  3. .apply() on a DataFrame — Row-wise or Column-wise
# ============================================================
print("\n--- .apply() on DataFrame ---")

# Column-wise (axis=0, default) — apply func to each COLUMN
scores = pd.DataFrame({
    "Math"   : [85, 92, 78, 95, 88],
    "Science": [90, 88, 82, 91, 76],
    "English": [78, 85, 90, 88, 92]
}, index=["Alice","Bob","Carol","Dave","Eve"])

col_stats = scores.apply(lambda col: col.mean()).round(1)
print("Subject averages (apply on columns):")
print(col_stats)

# Row-wise (axis=1) — apply func to each ROW
scores["total"]  = scores.apply(lambda row: row.sum(),     axis=1)
scores["avg"]    = scores.apply(lambda row: row.mean(),    axis=1)
scores["passed"] = scores.apply(
    lambda row: "Pass" if all(row[["Math","Science","English"]] >= 60) else "Fail",
    axis=1
)
print("\nStudent results:")
print(scores)

# ============================================================
#  4. Complex apply() with Multiple Return Values
# ============================================================
print("\n--- apply() returning multiple values ---")

def analyze_order(row):
    """Returns multiple computed values for an order."""
    total     = row["quantity"] * row["unit_price"]
    discount  = total * row["discount"]
    net       = total - discount
    category  = "Bulk" if row["quantity"] >= 5 else "Single"
    return pd.Series({
        "gross"   : round(total, 2),
        "discount": round(discount, 2),
        "net"     : round(net, 2),
        "type"    : category
    })

order_analysis = df.apply(analyze_order, axis=1)
df_enriched = pd.concat([df[["order_id","salesperson","product"]], order_analysis], axis=1)
print("Order analysis:")
print(df_enriched.head(8))

# ============================================================
#  5. Vectorized Alternatives — When NOT to use apply()
# ============================================================
print("\n--- Vectorized Alternatives (FASTER than apply) ---")

# ❌ SLOW: apply() for simple math
slow_result = df["revenue"].apply(lambda x: x * 1.1)

# ✅ FAST: Direct vectorized operation
fast_result = df["revenue"] * 1.1

# ❌ SLOW: apply() for string operations
slow_upper = df["product"].apply(lambda x: x.upper())

# ✅ FAST: Use .str accessor
fast_upper = df["product"].str.upper()

print("Vectorized upper():", fast_upper.head(3).tolist())
print("Both give same result:", slow_upper.equals(fast_upper))
print("→ Use .str., .dt., direct math instead of apply() when possible!")

# ============================================================
#  6. applymap() / map() on entire DataFrame (element-wise)
# ============================================================
print("\n--- Element-wise on whole DataFrame ---")

# Round all numeric values in a DataFrame
numeric_df = df[["quantity","unit_price","discount","revenue"]].head(5)
rounded    = numeric_df.apply(lambda col: col.round(1))
print("Rounded DataFrame:")
print(rounded)

# Format numbers as strings (useful for reporting)
formatted = numeric_df.map(lambda x: f"{x:,.2f}" if isinstance(x, float) else str(x))
print("\nFormatted as strings:")
print(formatted)

# ============================================================
#  7. Practical: Salary Bands for HR Analytics
# ============================================================
print("\n--- HR Analytics with apply ---")

def salary_band(row):
    dept   = row["department"]
    salary = row["salary"]
    if dept in ["Engineering"]:
        if salary >= 110000: return "Band 5 (Principal)"
        if salary >= 90000:  return "Band 4 (Senior)"
        return "Band 3 (Mid)"
    elif dept in ["Sales","Marketing"]:
        if salary >= 80000: return "Band 4 (Senior)"
        if salary >= 60000: return "Band 3 (Mid)"
        return "Band 2 (Junior)"
    else:  # HR etc.
        if salary >= 75000: return "Band 3 (Manager)"
        return "Band 2 (Staff)"

emp["band"] = emp.apply(salary_band, axis=1)
print("Salary bands:")
print(emp[["name","department","salary","band"]].sort_values(["department","salary"]))

# ============================================================
# SAMPLE OUTPUT:
# Product codes: LP01=Laptop Pro, WM02=Wireless Mouse, ...
# Performance grades: Excellent, Good, Average counts
# Subject averages: Math=87.6, Science=85.4, English=86.6
# ============================================================
