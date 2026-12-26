"""Independent checks: recompute headline numbers and compare with saved files."""
import pandas as pd
from openpyxl import load_workbook

wb = load_workbook("financial_model/tmpv_model.xlsx")
a = wb["Assumptions"]
kpi = pd.read_csv("dashboard/data/strategic_kpis.csv").set_index("scenario")
failed = 0

def check(label, ok):
    global failed
    failed += not ok
    print("PASS" if ok else "FAIL", label)

for name, col in [("Bear", "B"), ("Base", "C"), ("Bull", "D")]:
    units = a["B4"].value * (1 + a["B6"].value) * (1 + a[f"{col}8"].value) ** 3
    per_car = a["B5"].value / a["B4"].value * (1 + a["B7"].value) * (1 + a[f"{col}9"].value) ** 3
    margin = a["B11"].value + 3 * a[f"{col}12"].value + a["B16"].value
    ebit = units * per_car * margin
    check(f"{name} FY30 EBIT {ebit:,.0f} cr", abs(ebit - kpi.loc[name, "fy30_ebit_cr"]) < 2)

share = pd.read_csv("dashboard/data/ev_market_share.csv")
raw = pd.read_csv("data/raw/phase2_brands_nov.csv")
check("Brand units match raw data", list(share.iloc[:, 1]) == list(raw.nov2026_units))
for sheet in ["Assumptions", "Revenue", "Margins", "Sensitivity", "Initiatives",
              "Historical", "Market", "Competitors"]:
    check(f"Sheet {sheet} present", sheet in wb.sheetnames)
print("Failures:", failed)
