"""Phase 2: market shares, entry price per km, FY32 EV volume scenarios."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "data/raw", ROOT / "data/processed"
OUT.mkdir(exist_ok=True)

b = pd.read_csv(RAW / "phase2_brands_nov.csv")
b["share_pct"] = (b.nov2026_units / b.market_units * 100).round(1)

p = pd.read_csv(RAW / "phase2_prices.csv")
# Assumes the entry price goes with the smallest battery
p["rupees_per_claimed_km"] = (p.entry_price_lakh * 1e5 / p.entry_range_km).round(0)

# Working assumptions, NOT published forecasts
PV_FY26 = 47.05  # lakh units (FADA)
pv_fy27 = PV_FY26 * 1.15
pv_fy32 = pv_fy27 * 1.06 ** 5
ev_fy27 = pv_fy27 * 0.07
s = pd.DataFrame({"scenario": ["bear", "base", "bull"], "penetration": [0.12, 0.18, 0.25]})
s["ev_fy32_lakh"] = (pv_fy32 * s.penetration).round(1)
s["ev_cagr_pct"] = (((pv_fy32 * s.penetration / ev_fy27) ** 0.2 - 1) * 100).round(1)

for name, df in [("brand_share", b), ("price_range", p), ("scenarios", s)]:
    df.to_csv(OUT / f"phase2_{name}.csv", index=False)
    print(df.to_string(index=False), "\n")
