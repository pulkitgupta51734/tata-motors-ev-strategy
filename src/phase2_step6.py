"""Premium price per km, and the FY31 check against Tata's Investor Day view."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
(ROOT / "data/processed").mkdir(exist_ok=True)
p = pd.read_csv(ROOT / "data/raw/phase2_premium.csv")
p["rupees_per_km"] = (p.entry_price_lakh * 1e5 / p.entry_realworld_km).round(0)
p.to_csv(ROOT / "data/processed/phase2_premium_value.csv", index=False)

# Assumed path: FY27 penetration 7%, constant relative growth to the FY32 value
pv_fy31 = 47.05 * 1.15 * 1.06 ** 4  # lakh units
rows = []
for name, fy32 in [("bear", 12), ("base", 18), ("bull", 25)]:
    fy31 = 7 * (fy32 / 7) ** 0.8
    rows.append((name, round(fy31, 1), round(pv_fy31 * fy31 / 100, 1)))
f = pd.DataFrame(rows, columns=["scenario", "penetration_fy31_pct", "ev_fy31_lakh"])
f.to_csv(ROOT / "data/processed/phase2_fy31_check.csv", index=False)
print(p.to_string(index=False)); print(f.to_string(index=False))
# Tata's implied share of the market it expects (3.5-4.0 lakh of 10-11 lakh)
print("implied Tata share %:", round(3.5/11*100), "to", round(4.0/10*100))
