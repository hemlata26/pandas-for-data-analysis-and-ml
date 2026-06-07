# ============================================================
# 14_string_operations.py
# Topic: .str accessor — cleaning and transforming text data
# ============================================================

import pandas as pd
import numpy as np

print("=" * 55)
print("  String Operations — Cleaning Text Data")
print("=" * 55)

# The .str accessor gives you vectorized string methods
# without needing apply() or loops. Essential for data cleaning!

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
emp = pd.read_csv("employee_data.csv")

# ============================================================
#  1. Case Conversion
# ============================================================
print("\n--- Case Conversion ---")

names = pd.Series(["  alice johnson  ", "BOB SMITH", "carol_williams",
                   "dave BROWN", "Eve Davis"])
print("Original:")
print(names.tolist())

print("str.upper()     :", names.str.upper().tolist())
print("str.lower()     :", names.str.lower().tolist())
print("str.title()     :", names.str.title().tolist())
print("str.capitalize():", names.str.capitalize().tolist())

# ============================================================
#  2. Whitespace and Padding
# ============================================================
print("\n--- Whitespace & Strip ---")

messy = pd.Series(["  New York  ", "\tChicago\t", "  Los Angeles", "Seattle  "])
print("Before strip:", messy.tolist())
print("strip()      :", messy.str.strip().tolist())
print("lstrip()     :", messy.str.lstrip().tolist())
print("rstrip()     :", messy.str.rstrip().tolist())

# Padding
short = pd.Series(["A1", "B2", "C3", "D4"])
print("\nzfill (pad with zeros):", short.str.zfill(5).tolist())
print("ljust (pad right)     :", short.str.ljust(6, ".").tolist())
print("rjust (pad left)      :", short.str.rjust(6, ".").tolist())
print("center                :", short.str.center(8, "-").tolist())

# ============================================================
#  3. Searching and Checking
# ============================================================
print("\n--- Searching & Checking ---")

products = df["product"].unique()
products_s = pd.Series(products)
print("Products:", products.tolist())

print("\nContains 'Pro'      :", products_s.str.contains("Pro").tolist())
print("Startswith 'Laptop' :", products_s.str.startswith("Laptop").tolist())
print("Endswith 'in'       :", products_s.str.endswith("in").tolist())
print("isdigit             :", pd.Series(["123","abc","456"]).str.isdigit().tolist())
print("isalpha             :", pd.Series(["hello","world","123"]).str.isalpha().tolist())
print("isnumeric           :", pd.Series(["42","3.14","xyz"]).str.isnumeric().tolist())

# ============================================================
#  4. Replace and Remove
# ============================================================
print("\n--- Replace & Remove ---")

messy_data = pd.Series(["$1,234.56", "$5,678.90", "$999.00", "$10,000.00"])
print("Original:", messy_data.tolist())

# Remove $ and , then convert to float
clean = messy_data.str.replace("$", "", regex=False)
clean = clean.str.replace(",", "", regex=False)
clean = clean.astype(float)
print("Cleaned  :", clean.tolist())

# Remove all non-numeric characters using regex
dirty_phones = pd.Series(["(555) 123-4567", "+1-800-555-9999", "555.987.6543"])
clean_phones = dirty_phones.str.replace(r"[^\d]", "", regex=True)
print("\nOriginal phones:", dirty_phones.tolist())
print("Cleaned phones :", clean_phones.tolist())

# ============================================================
#  5. Split and Extract
# ============================================================
print("\n--- Split & Extract ---")

full_names = pd.Series(["Alice Johnson", "Bob Smith", "Carol Williams",
                          "Dave Brown Jr.", "Eve Davis"])

# Split into first and last name
split_names = full_names.str.split(" ", expand=True)
split_names.columns = ["first", "middle_last"] if split_names.shape[1] == 2 else [f"part_{i}" for i in range(split_names.shape[1])]
print("Split names:")
print(split_names)

# Extract first name only
first_names = full_names.str.split(" ").str[0]
print("\nFirst names:", first_names.tolist())

# Extract with regex: get numbers from strings
mixed = pd.Series(["Order-1001", "Order-2045", "Ref-9999", "ID-0042"])
numbers = mixed.str.extract(r"(\d+)")
print("\nExtracted numbers:")
print(numbers)

# Extract multiple groups
dates_raw = pd.Series(["2024-01-15", "2024-02-28", "2024-12-01"])
date_parts = dates_raw.str.extract(r"(\d{4})-(\d{2})-(\d{2})")
date_parts.columns = ["year", "month", "day"]
print("\nExtracted date parts:")
print(date_parts)

# ============================================================
#  6. Slice Characters
# ============================================================
print("\n--- Slice Characters ---")

codes = pd.Series(["EMP-2024-001", "EMP-2024-002", "MGR-2023-015"])
print("Codes:", codes.tolist())
print("First 3 chars  :", codes.str[:3].tolist())
print("Type (EMP/MGR) :", codes.str.split("-").str[0].tolist())
print("Year           :", codes.str[4:8].tolist())
print("ID (last 3)    :", codes.str[-3:].tolist())

# ============================================================
#  7. Joining Strings
# ============================================================
print("\n--- Joining ---")

first = pd.Series(["Alice", "Bob", "Carol"])
last  = pd.Series(["Johnson", "Smith", "Williams"])
full  = first + " " + last      # concatenate with +
print("Full names:", full.tolist())

# Join with separator
tags = pd.Series([["python","pandas","numpy"],
                  ["sql","excel"],
                  ["ml","ai","data"]])
joined = tags.str.join(", ")
print("Joined tags:", joined.tolist())

# ============================================================
#  8. Real-World Data Cleaning
# ============================================================
print("\n--- Real-World Data Cleaning ---")

# Simulate messy employee data
messy_emp = pd.DataFrame({
    "name"      : ["  alice JOHNSON  ", "Bob   Smith", "CAROL williams"],
    "email"     : ["Alice.Johnson@Company.COM", "bob.smith@company.com", "carol@Company.com"],
    "phone"     : ["(212) 555-1234", "212.555.5678", "+1-212-555-9012"],
    "salary_str": ["$72,000", "$95,000.00", "$ 75,000"],
    "department": ["sales ", " ENGINEERING", "hr"]
})
print("Messy data:")
print(messy_emp)

# Clean all at once
messy_emp["name"]       = messy_emp["name"].str.strip().str.title()
messy_emp["email"]      = messy_emp["email"].str.lower().str.strip()
messy_emp["phone"]      = messy_emp["phone"].str.replace(r"[^\d]","",regex=True)
messy_emp["salary"]     = messy_emp["salary_str"].str.replace(r"[$,\s]","",regex=True).astype(float)
messy_emp["department"] = messy_emp["department"].str.strip().str.title()
messy_emp.drop(columns=["salary_str"], inplace=True)

print("\nCleaned data:")
print(messy_emp)

# ============================================================
# SAMPLE OUTPUT:
# str.title(): ['Alice Johnson', 'Bob Smith', 'Carol_Williams', ...]
# Cleaned phones: ['5551234567', '18005559999', '5559876543']
# Full names: ['Alice Johnson', 'Bob Smith', 'Carol Williams']
# ============================================================
