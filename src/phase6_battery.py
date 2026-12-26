import os
from openpyxl import load_workbook
from openpyxl.styles import Font

wb = load_workbook("financial_model/tmpv_model.xlsx")
if "Initiatives" in wb.sheetnames:
    del wb["Initiatives"]
s = wb.create_sheet("Initiatives")
rows = [  # label, value or formula, number format, is typed assumption
    ("Base case only: keep Assumptions!B1 = 2", None, None, False),
    ("Pack saving per EV, 10% cheaper (Rs)", "=40*121*90*10%", "#,##0", True),
    ("Smaller pack, 5% better efficiency (Rs)", "=40*121*90*5%", "#,##0", True),
    ("EV share of Tata units, FY30", 0.25, "0%", True),
    ("Margin points needed, FY28-30", "=3*Assumptions!C12", "0.0%", False),
    ("From battery and efficiency", "=(B2+B3)*B4/(Revenue!F6*100000)", "0.0%", False),
    ("From pricing", 0.015, "0.0%", True),
    ("From scale (fixed costs spread over more cars)", 0.010, "0.0%", True),
    ("Still to be found: other cost and localisation", "=B5-B6-B7-B8", "0.0%", False),
    ("FY30 EBIT from battery and efficiency (Rs cr)", "=B6*Revenue!F7", "#,##0", False),
    ("FY30 EBIT still to be found (Rs cr)", "=B9*Revenue!F7", "#,##0", False),
]
for r, (label, value, fmt, typed) in enumerate(rows, start=1):
    s.cell(r, 1, label).font = Font(name="Arial")
    if value is not None:
        c = s.cell(r, 2, value)
        c.font = Font(name="Arial", color="0000FF" if typed else "000000")
        c.number_format = fmt
s.column_dimensions["A"].width = 50
s.column_dimensions["B"].width = 14
wb.save("financial_model/tmpv_model.xlsx")

report = """# Phase 6: Recommendations

**Answer:** move priority from EV volume to profit per car before PLI ends, while keeping EV leadership.

1. Cost programme: cells, local sourcing, efficiency, shared parts.
2. Add EV capacity in stages, tied to bookings and stock.
3. Improve value: base Nexon EV range, Harrier.ev against BE 6.
4. Protect profitable share, with selective price rises and no broad price cuts.

## Roadmap
| When | Actions | Gate to pass |
|---|---|---|
| Jan-Mar 2027 | Cost per model baseline; confirm PLI rules | Savings ideas sized per car |
| FY28 | Start cost-down; first capacity step; Nexon value fix | Margin without PLI is positive |
| FY29 | PLI assumed gone; localise more; next capacity step | EBIT margin holds at about 2% or better |
| FY30 | Scale platforms; review premium range | EBIT margin about 4% or better |

## Risks
| Risk | Warning sign | Response |
|---|---|---|
| Battery or commodity prices rise | Pack quotes up | Efficiency work, supplier contracts, pricing |
| Rival price war | Rival price cuts, share drop | Defend core models only |
| Too much capacity | EV stock days rising | Pause the next capacity step |
| PLI or tax rules change | Government notices | Rerun the scenarios |
| Savings arrive late | Cost per car flat for two quarters | Slow discretionary spending |

## Targets for FY30 (proposed, base case)
EBIT margin about 4%; EV share at least 35%; free cash flow positive; EV stock days below company average.

## Limits
Savings from pricing and scale are assumptions. Implementation cost is not estimated. No model-level cost data.
"""
os.makedirs("reports", exist_ok=True)
open("reports/phase6_recommendations.md", "w").write(report)
print("Phase 6 files created")