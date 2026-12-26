import pandas as pd
import matplotlib.pyplot as plt

# working assumptions, not published forecasts
years = ["FY27", "FY28", "FY29", "FY30", "FY31", "FY32"]
fy32_share = {"Bear": 12, "Base": 18, "Bull": 25}

df = pd.DataFrame(index=years)
for name, end in fy32_share.items():
    values = []
    for n in range(6):
        total_cars = 47.05 * 1.15 * 1.06 ** n      # lakh units
        ev_share = 7 * (end / 7) ** (n / 5)        # percent
        values.append(total_cars * ev_share / 100)
    df[name] = values

print(df.round(1))

ax = df.plot(figsize=(9, 5), marker="o", color=["#999999", "#1f4e9c", "#2e8b57"])
for name in df.columns:
    ax.annotate(f"{df[name].iloc[-1]:.1f}", (5, df[name].iloc[-1]),
                xytext=(8, -3), textcoords="offset points")
ax.set_title("India could sell 9 to 18 lakh electric cars a year by FY32")
ax.set_ylabel("Electric cars sold (lakh)")
ax.set_xlim(-0.2, 5.4)
ax.spines[["top", "right"]].set_visible(False)
plt.figtext(0.01, 0.01, "Scenarios are working assumptions. FY26 base: FADA.", fontsize=8)
plt.tight_layout(rect=(0, 0.04, 1, 1))
plt.savefig("reports/figures/ev_scenarios.png", dpi=200)
print("Chart saved")