# ============================================================
# 12_merge_dataframes.py
# Topic: merge(), join(), concat() — combining DataFrames
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  Merging DataFrames — Combining Data Sources")
print("=" * 55)

# In the real world, data is always split across multiple tables.
# pd.merge() = SQL JOIN
# pd.concat() = stacking rows or columns together

# ============================================================
#  0. Sample DataFrames
# ============================================================

# Customers table
customers = pd.DataFrame({
    "customer_id": ["C001","C002","C003","C004","C005"],
    "customer_name": ["TechCorp","MediCare","RetailPlus","EduLearn","StartupXY"],
    "industry"    : ["Tech","Healthcare","Retail","Education","Tech"],
    "country"     : ["USA","USA","UK","India","USA"]
})

# Orders table (some customers may have no orders)
orders = pd.DataFrame({
    "order_id"   : [1001,1002,1003,1004,1010,1011],
    "customer_id": ["C001","C002","C003","C006","C002","C001"],
    "product"    : ["Laptop","Mouse","Chair","Desk","Laptop","Monitor"],
    "amount"     : [1899.98, 149.95, 749.97, 599.99, 2699.97, 1349.97]
})

# Products table
products = pd.DataFrame({
    "product"   : ["Laptop","Mouse","Chair","Monitor","Keyboard","Webcam"],
    "category"  : ["Electronics","Electronics","Furniture","Electronics","Electronics","Electronics"],
    "cost_price": [750, 15, 150, 280, 40, 55]
})

# Regions table
regions = pd.DataFrame({
    "region"    : ["North","South","East","West"],
    "manager"   : ["Alice","Bob","Carol","Dave"],
    "target"    : [50000, 45000, 48000, 42000]
})

print("Customers:\n", customers)
print("\nOrders:\n", orders)
print("\nProducts:\n", products)

# ============================================================
#  1. INNER JOIN — Only matching rows
# ============================================================
print("\n--- INNER JOIN (only matches) ---")

# Like SQL: SELECT * FROM orders INNER JOIN customers ON orders.customer_id = customers.customer_id
inner = pd.merge(orders, customers, on="customer_id", how="inner")
print(f"Orders ({len(orders)}) INNER JOIN Customers ({len(customers)}) = {len(inner)} rows")
print(inner[["order_id","customer_name","product","amount","industry"]])

# C006 has no customer record → dropped in inner join

# ============================================================
#  2. LEFT JOIN — All left rows, matching right rows (NaN if no match)
# ============================================================
print("\n--- LEFT JOIN (keep all left rows) ---")

left = pd.merge(orders, customers, on="customer_id", how="left")
print(f"Orders LEFT JOIN Customers = {len(left)} rows")
print(left[["order_id","customer_id","customer_name","product","amount"]])
print("→ C006 row kept with NaN for customer details")

# ============================================================
#  3. RIGHT JOIN — All right rows, matching left
# ============================================================
print("\n--- RIGHT JOIN (keep all right rows) ---")

right = pd.merge(orders, customers, on="customer_id", how="right")
print(f"Orders RIGHT JOIN Customers = {len(right)} rows")
print(right[["order_id","customer_id","customer_name","product","amount"]])
print("→ Customers with no orders (C004, C005) appear with NaN")

# ============================================================
#  4. OUTER JOIN — All rows from both sides
# ============================================================
print("\n--- OUTER JOIN (all rows, NaN where no match) ---")

outer = pd.merge(orders, customers, on="customer_id", how="outer")
print(f"Orders OUTER JOIN Customers = {len(outer)} rows")
print(outer[["order_id","customer_id","customer_name","product","amount"]])

# ============================================================
#  5. Merging on Different Column Names
# ============================================================
print("\n--- Merge with Different Key Names ---")

df_sales = pd.read_csv("sales_data.csv")
df_emp   = pd.read_csv("employee_data.csv")

# Sales has 'salesperson' (name), employees have 'name'
merged = pd.merge(
    df_sales,
    df_emp[["name","department","salary","city"]],
    left_on="salesperson",
    right_on="name",
    how="left"
)
print(f"Sales + Employee data: {merged.shape}")
print(merged[["salesperson","product","quantity","salary","city"]].head(6))

# ============================================================
#  6. Multi-Level Merge (3 tables)
# ============================================================
print("\n--- 3-Table Merge ---")

# orders → customers → products
full = (
    pd.merge(orders, customers, on="customer_id", how="left")
      .merge(products,   on="product",     how="left")
)
full["profit"] = full["amount"] - (full["cost_price"] * full["amount"] / full["amount"])
print("3-table merge result:")
print(full[["order_id","customer_name","product","category","amount","cost_price"]])

# ============================================================
#  7. pd.concat() — Stacking DataFrames
# ============================================================
print("\n--- pd.concat() ---")

# Stack rows: combine two DataFrames with same columns
q1_sales = df_sales[df_sales["date"].between("2024-01-01","2024-03-31")]
q2_sales = df_sales[df_sales["date"].between("2024-04-01","2024-06-30")]

all_h1 = pd.concat([q1_sales, q2_sales], ignore_index=True)
print(f"Q1: {len(q1_sales)} rows + Q2: {len(q2_sales)} rows = H1: {len(all_h1)} rows")

# Stack columns side by side (axis=1)
col1 = pd.DataFrame({"A": [1,2,3], "B": [4,5,6]})
col2 = pd.DataFrame({"C": [7,8,9], "D": [10,11,12]})
stacked_cols = pd.concat([col1, col2], axis=1)
print("\nConcatenate columns (axis=1):")
print(stacked_cols)

# ============================================================
#  8. merge_asof() — Nearest-key merge (useful for time series)
# ============================================================
print("\n--- merge_asof() (nearest match) ---")

# Match each order date to the nearest price update
price_updates = pd.DataFrame({
    "date"     : pd.to_datetime(["2024-01-01","2024-03-01","2024-05-01"]),
    "Laptop Pro": [999.99, 1049.99, 1099.99]
})
laptop_orders = df_sales[df_sales["product"] == "Laptop Pro"][["date","order_id","unit_price"]].copy()
laptop_orders["date"] = pd.to_datetime(laptop_orders["date"])
laptop_orders = laptop_orders.sort_values("date")
price_updates = price_updates.sort_values("date")

matched = pd.merge_asof(laptop_orders, price_updates,
                         on="date", direction="backward")
print("Laptop orders with nearest price update:")
print(matched.head(6))

# ============================================================
# SAMPLE OUTPUT:
# INNER JOIN: 5 rows (C006 excluded)
# LEFT JOIN : 6 rows (C006 kept, NaN customer details)
# OUTER JOIN: 8 rows (all unique IDs)
# ============================================================
