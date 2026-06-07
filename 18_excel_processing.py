# ============================================================
# 18_excel_processing.py
# Topic: Read/write Excel — single sheet, multi-sheet, styled
# ============================================================

import pandas as pd
import numpy as np
import os

print("=" * 55)
print("  Excel Processing — read_excel() & to_excel()")
print("=" * 55)

# Requires: pip install openpyxl
# openpyxl is the engine for .xlsx files

df  = pd.read_csv("sales_data.csv", parse_dates=["date"])
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
emp = pd.read_csv("employee_data.csv", parse_dates=["hire_date"])

# ============================================================
#  1. Write to Excel — Single Sheet
# ============================================================
print("\n--- Writing Single Sheet Excel ---")

df.to_excel("sales_data.xlsx",
            sheet_name="Sales",
            index=False)   # don't write row numbers
print("Saved: sales_data.xlsx")

# ============================================================
#  2. Read from Excel
# ============================================================
print("\n--- Reading Excel ---")

df_xl = pd.read_excel("sales_data.xlsx", sheet_name="Sales")
print(f"Loaded from Excel: {df_xl.shape}")
print(df_xl.head(3))

# ============================================================
#  3. Multi-Sheet Excel (ExcelWriter)
# ============================================================
print("\n--- Multi-Sheet Excel Workbook ---")

# Prepare sheets
summary_by_region = df.groupby("region")["revenue"].agg(
    Total="sum", Average="mean", Count="count"
).round(2).reset_index()

summary_by_product = df.groupby("product")["revenue"].agg(
    Total="sum", Units_Sold="sum", Orders="count"
).round(2).reset_index()
summary_by_product["Units_Sold"] = df.groupby("product")["quantity"].sum().values

monthly = (
    df.groupby(df["date"].dt.strftime("%b"))["revenue"]
    .agg(Total="sum", Orders="count", Avg="mean")
    .round(2)
)

# Write multiple sheets to one file
with pd.ExcelWriter("sales_report.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer,             sheet_name="Raw Data",    index=False)
    summary_by_region.to_excel(writer,  sheet_name="By Region",   index=False)
    summary_by_product.to_excel(writer, sheet_name="By Product",  index=False)
    monthly.to_excel(writer,            sheet_name="Monthly",      index=True)
    emp.to_excel(writer,                sheet_name="Employees",    index=False)

print("Saved: sales_report.xlsx (5 sheets)")

# ============================================================
#  4. Read Specific Sheet or All Sheets
# ============================================================
print("\n--- Reading Specific Sheets ---")

# Read one specific sheet
region_df = pd.read_excel("sales_report.xlsx", sheet_name="By Region")
print("By Region sheet:")
print(region_df)

# Read all sheets at once (returns dict)
all_sheets = pd.read_excel("sales_report.xlsx", sheet_name=None)
print(f"\nAll sheet names: {list(all_sheets.keys())}")
for name, sheet_df in all_sheets.items():
    print(f"  {name}: {sheet_df.shape}")

# ============================================================
#  5. Read with Options
# ============================================================
print("\n--- read_excel() Options ---")

# Skip rows, select columns, set index
filtered = pd.read_excel(
    "sales_report.xlsx",
    sheet_name = "Raw Data",
    usecols    = ["date","region","salesperson","product","revenue"],
    parse_dates= ["date"]
)
print(f"Filtered columns: {filtered.columns.tolist()}")
print(filtered.head(3))

# ============================================================
#  6. Styled Excel with Formatting
# ============================================================
print("\n--- Styled Excel (with openpyxl formatting) ---")
from openpyxl import load_workbook
from openpyxl.styles import (PatternFill, Font, Alignment,
                               Border, Side, numbers)
from openpyxl.utils import get_column_letter

# Write a clean summary
summary_data = df.groupby("salesperson").agg(
    Orders  = ("order_id", "count"),
    Revenue = ("revenue",  "sum"),
    Avg     = ("revenue",  "mean"),
    Top_Product = ("product", lambda x: x.mode()[0])
).round(2).reset_index()
summary_data = summary_data.sort_values("Revenue", ascending=False)

summary_data.to_excel("styled_report.xlsx",
                       sheet_name="Leaderboard", index=False)

# Load and style with openpyxl
wb = load_workbook("styled_report.xlsx")
ws = wb["Leaderboard"]

# Style header row
header_fill   = PatternFill("solid", fgColor="1F4E79")  # dark blue
header_font   = Font(color="FFFFFF", bold=True, size=11)
center_align  = Alignment(horizontal="center", vertical="center")
border_side   = Side(style="thin", color="CCCCCC")
thin_border   = Border(bottom=border_side)

for cell in ws[1]:   # first row = header
    cell.fill      = header_fill
    cell.font      = header_font
    cell.alignment = center_align

# Alternating row colors
light_blue = PatternFill("solid", fgColor="EBF5FB")
white      = PatternFill("solid", fgColor="FFFFFF")
for i, row in enumerate(ws.iter_rows(min_row=2, max_row=ws.max_row), start=2):
    fill = light_blue if i % 2 == 0 else white
    for cell in row:
        cell.fill      = fill
        cell.alignment = center_align
        cell.border    = thin_border

# Format Revenue and Avg as currency
for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=3, max_col=4):
    for cell in row:
        cell.number_format = '"$"#,##0.00'

# Auto-fit column widths
for col in ws.columns:
    max_len = max(len(str(cell.value or "")) for cell in col)
    ws.column_dimensions[get_column_letter(col[0].column)].width = max_len + 4

# Freeze the header row
ws.freeze_panes = "A2"

wb.save("styled_report.xlsx")
print("Saved: styled_report.xlsx (with formatting!)")

# ============================================================
#  7. Append to Existing Excel (without overwriting)
# ============================================================
print("\n--- Appending a New Sheet ---")

from openpyxl import load_workbook

# Load existing workbook
wb2 = load_workbook("sales_report.xlsx")
print(f"Existing sheets: {wb2.sheetnames}")

# Add a new sheet with new data using pandas
with pd.ExcelWriter("sales_report.xlsx", engine="openpyxl",
                     mode="a", if_sheet_exists="replace") as writer:
    summary_data.to_excel(writer, sheet_name="Leaderboard", index=False)

wb2 = load_workbook("sales_report.xlsx")
print(f"After append: {wb2.sheetnames}")

# Cleanup
for f in ["sales_data.xlsx","sales_report.xlsx","styled_report.xlsx"]:
    if os.path.exists(f): os.remove(f)
print("\nExcel files cleaned up.")

# ============================================================
# SAMPLE OUTPUT:
# Saved: sales_data.xlsx
# Saved: sales_report.xlsx (5 sheets)
# All sheets: ['Raw Data', 'By Region', 'By Product', 'Monthly', 'Employees']
# Styled report with dark blue header, alternating rows, currency format
# ============================================================
