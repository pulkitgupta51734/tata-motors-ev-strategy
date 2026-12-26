"""Phase 5, step 1: Assumptions and Revenue sheets, built with live Excel formulas."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
a = wb.active
a.title = "Assumptions"
BOLD = Font(name="Arial", bold=True)
INPUT = Font(name="Arial", color="0000FF")   # blue = typed input
CALC = Font(name="Arial", color="000000")    # black = formula
YELLOW = PatternFill("solid", fgColor="FFFF00")

def put(ws, cell, value, font=CALC, fmt=None):
    ws[cell] = value
    ws[cell].font = font
    if fmt:
        ws[cell].number_format = fmt

put(a, "A1", "Scenario (1=Bear, 2=Base, 3=Bull)", BOLD)
put(a, "B1", 2, INPUT)
a["B1"].fill = YELLOW
for cell, text in zip(["A3", "B3", "C3", "D3", "E3"],
                      ["Driver", "Bear", "Base", "Bull", "Why"]):
    put(a, cell, text, BOLD)

rows = [
    (4, "FY26 units (actual)", [641600], "#,##0", "Company wholesales, secondary source"),
    (5, "FY26 revenue, Rs cr (actual)", [58465], "#,##0", "Audited FY26 results"),
    (6, "FY27 unit growth (all cases)", [0.22], "0.0%", "Judgement: Q2 FY27 run-rate is well above FY26"),
    (7, "FY27 revenue per car growth (all cases)", [0.08], "0.0%", "Judgement: Q2 FY27 was about Rs 10.1 lakh per car"),
    (8, "Yearly unit growth, FY28-30", [0.04, 0.10, 0.14], "0.0%", "Scenario assumption"),
    (9, "Yearly revenue per car growth, FY28-30", [0.01, 0.03, 0.04], "0.0%", "Price and mix assumption"),
]
for r, label, values, fmt, why in rows:
    put(a, f"A{r}", label)
    for col, val in zip("BCD", values):
        put(a, f"{col}{r}", val, INPUT, fmt)
    put(a, f"E{r}", why)

s = wb.create_sheet("Revenue")
years = ["FY26A", "FY27E", "FY28E", "FY29E", "FY30E"]
cols = "BCDEF"
put(s, "A1", "India PV + EV business (not EV alone)", BOLD)
for col, y in zip(cols, years):
    put(s, f"{col}2", y, BOLD)
for r, label in enumerate(["Unit growth", "Revenue per car growth", "Units",
                           "Revenue per car (Rs lakh)", "Revenue (Rs cr)"], start=3):
    put(s, f"A{r}", label)

pick = "INDEX(Assumptions!$B${r}:$D${r},Assumptions!$B$1)"
put(s, "B5", "=Assumptions!B4", CALC, "#,##0")
put(s, "B6", "=B7/B5*100", CALC, "0.00")        # crore / units x 100 = lakh
put(s, "B7", "=Assumptions!B5", CALC, "#,##0")
for i, col in enumerate(cols[1:]):
    prev = cols[i]
    g = "=Assumptions!$B$6" if col == "C" else "=" + pick.format(r=8)
    p = "=Assumptions!$B$7" if col == "C" else "=" + pick.format(r=9)
    put(s, f"{col}3", g, CALC, "0.0%")
    put(s, f"{col}4", p, CALC, "0.0%")
    put(s, f"{col}5", f"={prev}5*(1+{col}3)", CALC, "#,##0")
    put(s, f"{col}6", f"={prev}6*(1+{col}4)", CALC, "0.00")
    put(s, f"{col}7", f"={col}5*{col}6/100", CALC, "#,##0")

a.column_dimensions["A"].width = 40
a.column_dimensions["E"].width = 55
for col in "BCD":
    a.column_dimensions[col].width = 12
s.column_dimensions["A"].width = 30
for col in cols:
    s.column_dimensions[col].width = 13

os.makedirs("financial_model", exist_ok=True)
wb.save("financial_model/tmpv_model.xlsx")
print("Model saved")