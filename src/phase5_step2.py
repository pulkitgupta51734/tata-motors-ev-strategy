from openpyxl import load_workbook
from openpyxl.styles import Font

wb = load_workbook("financial_model/tmpv_model.xlsx")
a = wb["Assumptions"]
BLUE, BLACK = Font(name="Arial", color="0000FF"), Font(name="Arial")

def put(ws, cell, value, font=BLACK, fmt=None):
    ws[cell] = value
    ws[cell].font = font
    if fmt:
        ws[cell].number_format = fmt

put(a, "A11", "FY27 EBIT margin without PLI (all cases)")
put(a, "B11", -0.018, BLUE, "0.0%")
put(a, "E11", "Judgement: Q2 FY27 was about -2.8% without PLI")
put(a, "A12", "Yearly margin improvement, FY28-30")
for col, val in zip("BCD", [0.010, 0.020, 0.028]):
    put(a, f"{col}12", val, BLUE, "0.0%")
put(a, "E12", "Price and cost actions")
for r, year, val in [(13, "FY27", 0.023), (14, "FY28", 0.020), (15, "FY29", 0), (16, "FY30", 0)]:
    put(a, f"A{r}", f"PLI as % of revenue, {year}")
    put(a, f"B{r}", val, BLUE, "0.0%")
put(a, "E15", "Assumes PLI ends after FY28 sales: verify")

if "Margins" in wb.sheetnames:
    del wb["Margins"]
m = wb.create_sheet("Margins")
put(m, "A1", "India PV + EV business (not EV alone)")
for r, label in enumerate(["Margin without PLI", "PLI", "EBIT margin",
                           "Revenue (Rs cr)", "EBIT (Rs cr)"], start=3):
    put(m, f"A{r}", label)
for col, year in zip("CDEF", ["FY27E", "FY28E", "FY29E", "FY30E"]):
    put(m, f"{col}2", year)
for i, col in enumerate("CDEF"):
    if col == "C":
        core = "=Assumptions!$B$11"
    else:
        prev = "CDEF"[i - 1]
        core = f"={prev}3+INDEX(Assumptions!$B$12:$D$12,Assumptions!$B$1)"
    put(m, f"{col}3", core, fmt="0.0%")
    put(m, f"{col}4", f"=Assumptions!$B${13 + i}", fmt="0.0%")
    put(m, f"{col}5", f"={col}3+{col}4", fmt="0.0%")
    put(m, f"{col}6", f"=Revenue!{col}7", fmt="#,##0")
    put(m, f"{col}7", f"={col}5*{col}6", fmt="#,##0;(#,##0)")
m.column_dimensions["A"].width = 30

wb.save("financial_model/tmpv_model.xlsx")
print("Margins sheet added")