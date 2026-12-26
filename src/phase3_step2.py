import pandas as pd

df = pd.read_csv("data/raw/phase3_pv_segment.csv")
df["capital_employed_cr"] = df["segment_assets_cr"] - df["segment_liabilities_cr"]
df["roce_pct"] = df["ebit_cr"] / df["capital_employed_cr"] * 100
df["sales_per_rupee_of_capital"] = df["revenue_cr"] / df["capital_employed_cr"]
print(df[["year", "capital_employed_cr", "roce_pct", "sales_per_rupee_of_capital"]].round(2))

# FY26 standalone balance sheet (Rs crore). Excludes the EV subsidiary.
revenue = 57859
inventory = 3261
receivables = 454
payables = 130 + 9903 + 429   # trade payables + acceptances

working_capital = inventory + receivables - payables
print("\nWorking capital (cr):", working_capital)
print("Inventory days:", round(inventory / revenue * 365, 1))
print("Receivable days:", round(receivables / revenue * 365, 1))
print("Payable days:", round(payables / revenue * 365, 1))
