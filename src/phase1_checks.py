"""Phase 1: reproduce every derived number from data/raw/phase1_inputs.csv."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = pd.read_csv(ROOT / "data/raw/phase1_inputs.csv")
v = {(r.metric, r.period): r.value for r in raw.itertuples()}
out = []

def add(name, value, formula, status="calculated"):
    out.append({"metric": name, "value": round(value, 2), "formula": formula, "status": status})

add("FY26 domestic PV revenue growth %", (v["pv_revenue","FY26"]/v["pv_revenue","FY25"]-1)*100, "FY26/FY25 - 1")
add("FY26 Tata EV mix %", v["tata_ev_units","FY26"]/v["tata_pv_units","FY26"]*100, "EV units / PV units")

# Margin without the government incentive (PLI)
q2fy26_rev = v["pv_revenue","Q2FY27"]/(1+v["pv_revenue_growth_yoy","Q2FY27"]/100)
for p, rev in [("FY26", v["pv_revenue","FY26"]), ("Q2FY26", q2fy26_rev), ("Q2FY27", v["pv_revenue","Q2FY27"])]:
    pli_pct = v["pli_accrual",p]/rev*100
    add(f"{p} PLI as % of revenue", pli_pct, "PLI / revenue", "estimate")
    add(f"{p} EBITDA margin excluding PLI %", v["pv_ebitda_margin",p]-pli_pct, "reported margin - PLI %", "estimate")

# EV market size implied by FADA penetration
ev25 = v["pv_industry_retail","FY25"]*v["ev_share_of_pv","FY25"]/100
ev26 = v["pv_industry_retail","FY26"]*v["ev_share_of_pv","FY26"]/100
add("FY25 EV PV retail units", ev25, "PV retail x EV share", "estimate (rounded share)")
add("FY26 EV PV retail units", ev26, "PV retail x EV share", "estimate (rounded share)")
add("FY26 EV market growth % (check vs 83.63)", (ev26/ev25-1)*100, "FY26/FY25 - 1")

# Back-solved prior share: mixes Vahan share with FADA growth rates
prior = v["tata_ev_vahan_share","FY26"]*(1+v["ev_market_growth","FY26"]/100)/(1+v["tata_ev_retail_growth","FY26"]/100)
add("FY25 implied Tata EV share %", prior, "FY26 share x (1+mkt g) / (1+Tata g)", "rough estimate, mixed sources")

# Single-month share shift
m25, m26 = v["ev_market_units","Nov25"], v["ev_market_units","Nov26"]
t25 = v["tata_ev_units_retail","Nov26"]/(1+v["tata_ev_growth_yoy","Nov26"]/100)
mg25 = v["mg_ev_units","Nov26"]/(1+v["mg_ev_growth_yoy","Nov26"]/100)
for who, a, b in [("Tata", t25, v["tata_ev_units_retail","Nov26"]),
                  ("Mahindra", v["mahindra_ev_units","Nov25"], v["mahindra_ev_units","Nov26"]),
                  ("MG", mg25, v["mg_ev_units","Nov26"])]:
    add(f"{who} EV share Nov25 %", a/m25*100, "brand / market")
    add(f"{who} EV share Nov26 %", b/m26*100, "brand / market")

# How much more revenue an EV brings than a non-EV (lower bound)
s, q = v["ev_revenue_share_floor","Q2FY27"]/100, v["ev_volume_mix","Q2FY27"]/100
add("EV / non-EV revenue per unit (at least)", (s/(1-s))/(q/(1-q)), "(rev share odds)/(volume share odds)", "estimate")

df = pd.DataFrame(out)
df.to_csv(ROOT / "data/processed/phase1_derived.csv", index=False)
print(df.to_string(index=False))
