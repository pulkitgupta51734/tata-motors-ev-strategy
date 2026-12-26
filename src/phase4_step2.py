import pandas as pd
import matplotlib.pyplot as plt

raw = pd.read_csv("data/raw/phase1_inputs.csv")
v = {(r.metric, r.period): r.value for r in raw.itertuples()}

# last year's quarter revenue, worked back from the growth rate
q2fy27 = v["pv_revenue", "Q2FY27"]
q2fy26 = q2fy27 / (1 + v["pv_revenue_growth_yoy", "Q2FY27"] / 100)
revenue = {"FY26": v["pv_revenue", "FY26"], "Q2FY26": q2fy26, "Q2FY27": q2fy27}

periods = list(revenue)
reported = [v["pv_ebitda_margin", p] for p in periods]
without = [v["pv_ebitda_margin", p] - v["pli_accrual", p] / revenue[p] * 100
           for p in periods]

df = pd.DataFrame(
    {"Reported": reported, "Without PLI (estimate)": without},
    index=["Full year FY26", "Jul-Sep 2025", "Jul-Sep 2026"],
)
print(df.round(2))

ax = df.plot(kind="bar", figsize=(9, 5), color=["#b8b8b8", "#1f4e9c"], rot=0)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
ax.set_title("Without PLI, the EBITDA margin was about 1.5% last quarter")
ax.set_ylabel("EBITDA margin (%)")
ax.set_ylim(0, 8.5)
ax.spines[["top", "right"]].set_visible(False)
plt.figtext(0.01, 0.01, "Tata PV incl. EVs. PLI from secondary sources; may include earlier periods.", fontsize=8)
plt.tight_layout(rect=(0, 0.04, 1, 1))
plt.savefig("reports/figures/margin_pli.png", dpi=200)
print("Chart saved")