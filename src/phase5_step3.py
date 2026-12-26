from openpyxl import load_workbook
from openpyxl.styles import Font

wb = load_workbook("financial_model/tmpv_model.xlsx")
if "Margins" not in wb.sheetnames:
    raise SystemExit("Run src/phase5_step2.py first")
if "Sensitivity" in wb.sheetnames:
    del wb["Sensitivity"]
s = wb.create_sheet("Sensitivity")
BLUE, BLACK = Font(name="Arial", color="0000FF"), Font(name="Arial")

s["A1"] = "FY30 EBIT (Rs cr). Price growth follows the scenario in Assumptions!B1"
s["A2"] = "Down: yearly margin improvement. Across: yearly unit growth, FY28-30"
s["A1"].font = s["A2"].font = BLACK

for col, growth in zip("BCDEF", [0.04, 0.07, 0.10, 0.13, 0.16]):
    s[f"{col}3"] = growth
    s[f"{col}3"].font = BLUE
    s[f"{col}3"].number_format = "0%"

for row, step in zip(range(4, 9), [0.010, 0.015, 0.020, 0.025, 0.030]):
    s[f"A{row}"] = step
    s[f"A{row}"].font = BLUE
    s[f"A{row}"].number_format = "0.0%"
    for col in "BCDEF":
        units = f"Revenue!$C$5*(1+{col}$3)^3"
        price = "Revenue!$C$6*(1+INDEX(Assumptions!$B$9:$D$9,Assumptions!$B$1))^3"
        margin = f"(Assumptions!$B$11+3*$A{row}+Assumptions!$B$16)"
        s[f"{col}{row}"] = f"={units}*{price}/100*{margin}"
        s[f"{col}{row}"].font = BLACK
        s[f"{col}{row}"].number_format = "#,##0;(#,##0)"

for col in "ABCDEF":
    s.column_dimensions[col].width = 12
wb.save("financial_model/tmpv_model.xlsx")
print("Sensitivity sheet added")