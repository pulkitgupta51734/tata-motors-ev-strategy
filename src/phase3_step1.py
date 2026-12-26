import pandas as pd

df = pd.read_csv("data/raw/phase3_pv_segment.csv")
df["revenue_growth_pct"] = df["revenue_cr"].pct_change() * 100
df["ebit_margin_pct"] = df["ebit_cr"] / df["revenue_cr"] * 100

print(df[["year", "revenue_growth_pct", "ebit_margin_pct"]].round(2))
