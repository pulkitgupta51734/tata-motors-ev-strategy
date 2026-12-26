# Tata Motors Passenger Vehicles: India EV strategy

Independent analysis from public information, December 2026. Not affiliated with Tata Motors.

**Question:** how can Tata keep EV leadership and earn an adequate return without PLI support?

**Answer (a judgement, with open points):** move priority from EV volume to profit per car.
In the base case EBIT margin reaches about 4% in FY30, and 2.0 of the 6 margin points needed are not yet proven.

## Where to look
| Item | Location |
|---|---|
| 15-slide presentation | presentation/tmpv_ev_strategy.pptx |
| Excel model | financial_model/tmpv_model.xlsx |
| Recommendations | reports/phase6_recommendations.md |
| Quality checks and limits | reports/quality_checks.md |
| Sources | research/sources.md, research/phase2_sources.md |
| Dashboard data and specification (dashboard not yet built) | dashboard/ |

## Run
    pip install -r requirements.txt
    python3 src/phase8_checks.py
    python3 src/phase4_step1.py   # charts: steps 1 to 3

Model scripts: phase5_step1, step2, step3, then phase6_all.
Warning: phase5_step1 rebuilds the workbook from scratch and drops the Historical, Market and Competitors sheets.
