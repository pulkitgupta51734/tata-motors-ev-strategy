import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/phase2_brands_nov.csv")
df["share"] = df["nov2026_units"] / df["market_units"] * 100
df = df.sort_values("share")

colors = ["#1f4e9c" if b == "Tata" else "#b8b8b8" for b in df["brand"]]

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(df["brand"], df["share"], color=colors)
ax.bar_label(bars, fmt="%.1f%%", padding=3)
ax.set_title("Tata leads electric car registrations by a wide margin")
ax.set_xlabel("Share of EV registrations, November 2026 (%)")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, "Source: Vahan data reported by Autocar India", fontsize=8)
fig.tight_layout(rect=(0, 0.03, 1, 1))

os.makedirs("reports/figures", exist_ok=True)
fig.savefig("reports/figures/ev_share_nov2026.png", dpi=200)
print("Chart saved")