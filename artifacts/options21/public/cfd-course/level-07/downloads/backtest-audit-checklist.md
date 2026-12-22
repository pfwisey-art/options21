# Level 7 Backtest Audit Checklist

## System definition
- [ ] Universe, timeframe and session defined
- [ ] Entry, exit, stop and sizing rules written so another person gets the same trades
- [ ] Number of free parameters recorded (aim for 2–3 or fewer)

## Data
- [ ] At least 5 years of data
- [ ] Includes different regimes (trend, range, high volatility, crisis)
- [ ] Weekend and holiday gaps preserved in the data

## CFD-specific frictions
- [ ] Historical spread applied on entry and exit
- [ ] Variable spreads at rollover, session open and news considered
- [ ] Slippage on stops modelled
- [ ] Overnight financing (long and short) modelled, including swap changes
- [ ] Broker rejections / minimum holding rules checked against the PDS

## Validation
- [ ] Walk-forward or held-out out-of-sample period
- [ ] Parameter sensitivity: neighbouring values also work
- [ ] Trade count sufficient for statistical meaning

## Brutal cost-and-slippage test
- [ ] Re-run with 2x historical spread
- [ ] Re-run with extra 0.5 tick slippage on stops
- [ ] Realistic financing included
- [ ] Gross, net and stressed Sharpe recorded

## Conclusion
- Survives / marginal / fails:
- Why the system works or fails:
- Demo forward-test plan:

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412). It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Financial Services Guide / website disclosure information: https://options21.com.au/about.html#legal*
