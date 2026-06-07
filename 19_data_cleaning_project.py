# ============================================================
# 19_data_cleaning_project.py
# Topic: Full data cleaning pipeline — messy → production-ready
# ============================================================

import pandas as pd
import numpy as np
import os

print("=" * 60)
print("  Data Cleaning Project — Raw → Clean → Export")
print("=" * 60)

# Real datasets are ALWAYS messy. This project covers:
# 1. Wrong data types          5. Duplicate records
# 2. Missing values            6. Inconsistent categories
# 3. Outliers                  7. Wrong formats (dates, phones, etc.)
# 4. Extra whitespace          8. Derived column errors

# ============================================================
#  STEP 0: Create Intentionally Messy Dataset
# ============================================================
messy_data = {
    "employee_id": ["E001","E002","E003","E003","E004","E005","E006",
                    "E007","E008","E009","E010","E011","E012"],
    "name"       : ["  alice johnson  ","BOB SMITH","Carol Williams",
                    "Carol Williams","  Dave Brown","Eve Davis","frank miller",
                    "Grace Wilson","Henry Moore","iris taylor",
                    "Jack anderson","Karen Thomas",""],
    "age"        : ["32","28","thirty-five","35","30","26","38",
                    "-5","29","","38","40","30"],
    "salary"     : ["$72,000","58000","$75,000.00","$75,000.00","95000",
                    "55000","115000","80000","92000","62000",
                    "999999","118000","88000"],
    "department" : ["Sales","eng","SALES","SALES","Engineering","sales",
                    "engineering","HR","Engineering","HR",
                    "  HR  ","engineering","Marketing"],
    "hire_date"  : ["2020-03-15","01/07/2021","2019-11-20","2019-11-20",
                    "10-01-2020","2022/04/18","2018-06-05","22-08-2019",
                    "2021-02-14","2022-01-15","15th Jan 2022",
                    "2017-12-01","2021-10-05"],
    "email"      : ["Alice.Johnson@Company.COM","bob.smith@company.com",
                    "carol@company.com","carol@company.com",
                    "dave.brown@company","eve.davis@company.com",
                    "frank@company.com","grace@","henry.moore@company.com",
                    "iris.taylor@company.com","jack@company.com",
                    "karen.thomas@company.com","leo@company.com"],
    "phone"      : ["(212)555-1234","212.555.5678","+1-212-555-9012",
                    "+1-212-555-9012","212-555-3456","(212) 555-7890",
                    "212 555 4321","2125556789","212-555-0000",
                    "212555-1111","555-123","212-555-2222","212-555-9999"],
    "performance": ["4.5","4.2","4.7","4.7","excellent","3.5","4.8",
                    "4.3","4.0","3.6","3.8","4.9","3.9"],
    "city"       : ["New York","Chicago","Los Angeles","Los Angeles",
                    "San Francisco","Houston","Seattle","new york",
                    "Austin","Dallas","CHICAGO","San Francisco","Los Angeles"]
}
df_messy = pd.DataFrame(messy_data)

print(f"RAW MESSY DATA: {df_messy.shape}")
print(df_messy.to_string())

# ============================================================
#  STEP 1: Initial Audit
# ============================================================
print("\n" + "="*60)
print("  STEP 1: AUDIT")
print("="*60)

def audit(df, label):
    print(f"\n[{label}]")
    print(f"  Shape       : {df.shape}")
    print(f"  Duplicates  : {df.duplicated().sum()}")
    missing = df.isnull().sum()
    if missing.any():
        print(f"  Missing vals: {missing[missing>0].to_dict()}")
    print(f"  Dtypes      : {df.dtypes.to_dict()}")

audit(df_messy, "BEFORE CLEANING")

df_clean = df_messy.copy()

# ============================================================
#  STEP 2: Remove Duplicates
# ============================================================
print("\n--- STEP 2: Remove Duplicates ---")
before = len(df_clean)
df_clean = df_clean.drop_duplicates(subset=["employee_id"])
print(f"Rows: {before} → {len(df_clean)} (removed {before - len(df_clean)} dupes)")

# ============================================================
#  STEP 3: Fix Names
# ============================================================
print("\n--- STEP 3: Clean Names ---")
df_clean["name"] = df_clean["name"].str.strip().str.title()
df_clean.loc[df_clean["name"] == "", "name"] = np.nan
print("Cleaned names:", df_clean["name"].tolist())

# ============================================================
#  STEP 4: Fix Age
# ============================================================
print("\n--- STEP 4: Fix Age ---")
df_clean["age"] = pd.to_numeric(df_clean["age"], errors="coerce")
# Replace nonsensical ages (negative or >100)
df_clean.loc[~df_clean["age"].between(18, 70), "age"] = np.nan
median_age = df_clean["age"].median()
df_clean["age"] = df_clean["age"].fillna(median_age).round(0).astype(int)
print("Cleaned ages:", df_clean["age"].tolist())

# ============================================================
#  STEP 5: Fix Salary
# ============================================================
print("\n--- STEP 5: Fix Salary ---")
df_clean["salary"] = (
    df_clean["salary"]
    .str.replace(r"[$,\s]", "", regex=True)   # remove $, comma, spaces
    .pipe(pd.to_numeric, errors="coerce")
)
# Flag and fix outliers (salary > 200k unlikely for this company)
outlier_mask = df_clean["salary"] > 200000
print(f"Salary outliers: {outlier_mask.sum()}")
df_clean.loc[outlier_mask, "salary"] = np.nan
dept_median = df_clean.groupby("department")["salary"].transform("median")
df_clean["salary"] = df_clean["salary"].fillna(dept_median).fillna(df_clean["salary"].median()).round(0).astype(int)
print("Cleaned salaries:", df_clean["salary"].tolist())

# ============================================================
#  STEP 6: Standardize Department
# ============================================================
print("\n--- STEP 6: Standardize Department ---")
dept_map = {
    "sales"      : "Sales",
    "SALES"      : "Sales",
    "Sales"      : "Sales",
    "eng"        : "Engineering",
    "engineering": "Engineering",
    "Engineering": "Engineering",
    "ENGINEERING": "Engineering",
    "hr"         : "HR",
    "HR"         : "HR",
    "marketing"  : "Marketing",
    "Marketing"  : "Marketing",
}
df_clean["department"] = (
    df_clean["department"].str.strip().map(dept_map)
    .fillna(df_clean["department"].str.strip().str.title())
)
print("Unique departments:", df_clean["department"].unique().tolist())

# ============================================================
#  STEP 7: Parse Hire Dates
# ============================================================
print("\n--- STEP 7: Parse Hire Dates ---")
df_clean["hire_date"] = pd.to_datetime(df_clean["hire_date"],
                                        format="mixed",
                                        errors="coerce",
                                        dayfirst=True)
# Check for nulls (unparseable dates)
print(f"Unparseable dates: {df_clean['hire_date'].isnull().sum()}")
print("Parsed hire_dates:", df_clean["hire_date"].dt.strftime("%Y-%m-%d").tolist())

# ============================================================
#  STEP 8: Validate Emails
# ============================================================
print("\n--- STEP 8: Validate Emails ---")
# Basic check: contains @ and a domain with .
email_valid = df_clean["email"].str.contains(
    r"^[\w.+-]+@[\w-]+\.[a-z]{2,}$", regex=True, na=False
)
df_clean.loc[~email_valid, "email"] = np.nan
print(f"Invalid emails set to NaN: {(~email_valid).sum()}")
print("Email sample:", df_clean["email"].head(6).tolist())

# ============================================================
#  STEP 9: Clean Phone Numbers
# ============================================================
print("\n--- STEP 9: Clean Phones ---")
df_clean["phone_clean"] = df_clean["phone"].str.replace(r"[^\d]","",regex=True)
# Valid US phone = 10 digits
valid_phone = df_clean["phone_clean"].str.len() == 10
df_clean["phone_clean"] = df_clean["phone_clean"].where(valid_phone, np.nan)
# Format as (XXX) XXX-XXXX
df_clean["phone"] = df_clean["phone_clean"].apply(
    lambda x: f"({x[:3]}) {x[3:6]}-{x[6:]}" if pd.notnull(x) else np.nan
)
df_clean.drop(columns=["phone_clean"], inplace=True)
print("Formatted phones:", df_clean["phone"].tolist())

# ============================================================
#  STEP 10: Fix Performance Score
# ============================================================
print("\n--- STEP 10: Fix Performance Score ---")
df_clean["performance"] = pd.to_numeric(df_clean["performance"], errors="coerce")
df_clean.loc[~df_clean["performance"].between(0, 5), "performance"] = np.nan
mean_perf = df_clean["performance"].mean()
df_clean["performance"] = df_clean["performance"].fillna(mean_perf).round(2)
print("Performance scores:", df_clean["performance"].tolist())

# ============================================================
#  STEP 11: Standardize City
# ============================================================
print("\n--- STEP 11: Standardize City ---")
df_clean["city"] = df_clean["city"].str.strip().str.title()
print("Cities:", df_clean["city"].tolist())

# ============================================================
#  STEP 12: Add Derived Columns
# ============================================================
print("\n--- STEP 12: Add Derived Columns ---")
today = pd.Timestamp("2024-12-31")
df_clean["tenure_years"]  = ((today - df_clean["hire_date"]).dt.days / 365.25).round(1)
df_clean["seniority"]     = df_clean["tenure_years"].apply(
    lambda y: "Senior" if y >= 5 else ("Mid" if y >= 2 else "Junior") if pd.notnull(y) else "Unknown"
)
df_clean["salary_band"]   = pd.cut(df_clean["salary"],
    bins=[0, 65000, 80000, 100000, float("inf")],
    labels=["Band 1","Band 2","Band 3","Band 4"]
)
print("Derived columns added.")

# ============================================================
#  FINAL AUDIT
# ============================================================
audit(df_clean, "AFTER CLEANING")
print("\nCLEAN DATA:")
print(df_clean[["employee_id","name","age","salary","department",
                 "hire_date","tenure_years","seniority"]].to_string())

# Save clean data
df_clean.to_csv("employees_clean.csv", index=False)
df_clean.to_csv("employees_clean.csv", index=False)
print("\nSaved: employees_clean.csv")

# Cleanup
if os.path.exists("employees_clean.csv"):
    os.remove("employees_clean.csv")
print("Cleaned up output file.")

# ============================================================
# SAMPLE OUTPUT:
# RAW MESSY DATA: (13, 10)
# After cleaning: (12, 14)  — 1 duplicate removed, 4 cols added
# Outlier salary (999999) → fixed with dept median
# Invalid email (grace@) → NaN
# Invalid phone (555-123) → NaN
# ============================================================
