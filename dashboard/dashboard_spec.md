# Power BI dashboard specification
| Page | Data file | Visuals | Measure (DAX) |
|---|---|---|---|
| Market | market_growth.csv | Columns: EV units by year | EV Units = SUMX(market_growth, [PV retail units]*[EV share]) |
| Competition | ev_market_share.csv | Sorted bar, Tata highlighted | Share = DIVIDE(SUM([Nov 2026 EV units]), MAX([Market units])) |
| Price | price_comparison.csv | Scatter: price vs range; slicer on range basis | Rs per km = DIVIDE(SUM([price_lakh])*100000, SUM([range_km])) |
| Financials | historical_financials.csv | Revenue columns, margin line | EBIT Margin = DIVIDE(SUM([EBIT Rs cr]), SUM([Revenue Rs cr])) |
| Strategy KPIs | strategic_kpis.csv | Cards and scenario bars | Margin Gap to 10% = 0.10 - MAX([fy30_ebit_margin]) |

Competitor positioning is the Price page. Every page states its source and date.
