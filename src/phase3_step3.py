# Domestic PV + EV business, April to September 2026 (Rs crore, rounded by management)
h1_fcf = 2000
h1_capex = 2700
cash_before_capex = h1_fcf + h1_capex   # approximate
print("Cash generated before capex:", cash_before_capex)
print("Share spent on capex %:", round(h1_capex / cash_before_capex * 100))

# FY26 standalone company: shown as a warning, not for use in the model
cfo, property_plant, intangibles = 2991, 2085, 1936
print("FY26 standalone FCF:", cfo - property_plant - intangibles)
