# Part B worked example: reconciling a paper gamma scalp

This is an illustrative worked example using **simulated prices**, so every figure can be checked from the [worked CSV](gamma-scalp-worked-example.csv). Your own submission must use real closing prices.

**Setup.** Long **5 XYZ 50 straddles** (500 shares per leg) with 28 calendar days to expiry, bought at an implied volatility of **30%** for **US$1,656.95**. Hedged to the nearest share at each close using Black-Scholes deltas at 30%, with costs of US$0.01 per share traded. Each trading day uses 1.4 calendar days of decay (7 calendar days per 5 trading days).

![Cumulative hedged P&L and identity prediction over 20 days](images/scalp-reconciliation.png "The hedged P&L tracks the identity closely. Over the period XYZ realised 34.8% against 30% implied.")

| Day | Close | Return % | Gamma | Option P&L | Hedge P&L | Total (after cost) | Identity | Cumulative |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.11 | +2.20 | 96 | 36.07 | -18.93 | 16.08 | 16.81 | 16.08 |
| 2 | 50.93 | -0.35 | 92 | -62.82 | 22.06 | -40.91 | -39.91 | -24.83 |
| 3 | 49.60 | -2.66 | 96 | -100.25 | 144.21 | 42.61 | 44.75 | 17.78 |
| 4 | 51.04 | +2.87 | 105 | 24.79 | 38.94 | 62.23 | 61.38 | 80.01 |
| 5 | 49.20 | -3.67 | 100 | -95.83 | 226.07 | 128.27 | 130.35 | 208.28 |
| 6 | 48.76 | -0.90 | 111 | -1.40 | -32.79 | -34.73 | -35.30 | 173.55 |
| 7 | 48.85 | +0.18 | 112 | -57.87 | 11.30 | -46.62 | -45.36 | 126.93 |
| 8 | 48.05 | -1.64 | 116 | 91.04 | -97.79 | -7.72 | -10.51 | 119.21 |
| 9 | 47.68 | -0.78 | 109 | 49.13 | -82.09 | -33.45 | -35.77 | 85.76 |
| 10 | 48.42 | +1.53 | 103 | -218.15 | 198.69 | -20.18 | -12.99 | 65.58 |
| 11 | 48.52 | +0.22 | 123 | -71.58 | 20.66 | -50.95 | -48.96 | 14.63 |
| 12 | 51.03 | +5.04 | 129 | -112.20 | 489.31 | 373.55 | 334.94 | 388.18 |
| 13 | 50.80 | -0.45 | 136 | -97.97 | 36.63 | -61.58 | -57.80 | 326.60 |
| 14 | 50.73 | -0.16 | 150 | -80.24 | 10.82 | -69.46 | -66.49 | 257.14 |
| 15 | 52.16 | +2.79 | 163 | 291.27 | -190.90 | 98.19 | 90.98 | 355.33 |
| 16 | 53.45 | +2.45 | 107 | 502.92 | -453.47 | 48.31 | 36.99 | 403.63 |
| 17 | 55.20 | +3.22 | 39 | 847.41 | -813.33 | 33.73 | 38.19 | 437.37 |
| 18 | 54.84 | -0.66 | 2 | -181.80 | 181.01 | -0.79 | -0.87 | 436.58 |
| 19 | 55.69 | +1.54 | 1 | 426.15 | -426.23 | -0.08 | -0.09 | 436.50 |
| 20 | 54.29 | -2.54 | 0 | -699.62 | 699.62 | -0.00 | 0.00 | 436.50 |

## Reconciliation

| Item | Value |
|---|---|
| Entry implied volatility | 30.0% |
| Realised volatility over the 20 days (close to close, annualised) | 34.8% |
| Total hedged P&L after costs | US$436.50 |
| Summed identity prediction | US$400.32 |
| Residual (P&L − identity) | US$36.18 |
| Hedging costs included | US$16.52 |

**Direction check.** Realised (34.8%) was above implied (30%), so the identity predicts a profit, and the hedged P&L agrees in sign.

**Why the residual is not zero.**

1. **Discrete hedging.** Delta is reset once a day; the identity assumes the gamma at the start of each day applies to the whole move.
2. **Higher-order terms.** Large daily moves bring in third-order effects (speed) and changes in gamma during the day.
3. **Costs.** US$16.52 of hedging costs are in the P&L but not in the identity.
4. **Rounding.** Hedges are rounded to whole shares.
5. In real trading: **implied volatility changes** (vega P&L), which the identity at a fixed IV ignores, and bid-ask spreads on the options.

**Reflection points a strong answer makes.** Profit depends on where the moves happen relative to the strike; a delta-band rule would have traded less on quiet days; and the exercise shows why professionals reconcile P&L to Greeks daily.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
