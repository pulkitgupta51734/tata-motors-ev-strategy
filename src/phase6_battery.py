pack_cost = 40 * 121 * 90            # kWh x $/kWh x Rs/$ (40 and 90 are assumptions)
pli_per_ev = 516e7 / (15700 * 3)     # quarterly PLI / quarterly EVs

print("Battery pack per car:", round(pack_cost))
print("PLI per EV:", round(pli_per_ev))
for cut in [0.04, 0.10, 0.20]:
    print(f"Saving at {cut:.0%} cheaper:", round(pack_cost * cut))
print("Price cut needed to replace PLI:", f"{pli_per_ev / pack_cost:.0%}")