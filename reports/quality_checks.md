# Quality checks

## Verified
- Scenario EBIT in the dashboard data matches an independent recalculation (src/phase8_checks.py).
- PLI: performance years end FY2027-28, paid the following year; vehicle incentive covers battery and fuel-cell EVs.
  Source: https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=1996790&reg=48&lang=2
  and https://www.autocarpro.in/news/budget-fy27-allocation-estimates-for-pli-auto-at-rs-5940-crore-130898

## Still to verify
- PLI amounts (secondary), the 10% EBIT target (secondary), model prices, exchange rate of Rs 90 per dollar.

## Known limits
- Only two comparable years of history. No reported EV profit.
- No projected free cash flow or working capital in the model.
- No model-level sales or cost data. Implementation cost of actions not estimated.
- The presentation and three added workbook sheets have no generator script in this repository.
- Phase 1 and 2 reports are dated drafts; later files supersede their open items.
