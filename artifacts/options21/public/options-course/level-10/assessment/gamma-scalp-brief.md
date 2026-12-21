# Part B: four-week paper gamma scalp

**Weight:** 35% of the Level 10 assessment. **Time:** four weeks of paper trading, plus about 2 hours to write up.

## Task

1. Choose a liquid US stock or ETF with weekly or monthly options (or an ASX stock with listed options, accepting wider spreads).
2. On day 0, record a **paper purchase** of 1 to 10 at-the-money straddles with about four to six weeks to expiry, at the mid price. Record the implied volatility you paid.
3. Delta-hedge with shares at each close (or with a written delta-band rule you choose in advance) for 20 trading days.
4. Fill in one row per day of the [journal template](gamma-scalp-journal-template.csv): close, log return, position gamma, option P&L, hedge P&L, costs, total, and the identity term ½ΓS²(r² − σ²Δt).
5. At the end, **reconcile**: compare total hedged P&L with the summed identity and with the sign of realised minus implied volatility. Explain the gap.

## What to hand in

- The completed 20-row journal (CSV or spreadsheet).
- A one-page reconciliation: realised volatility over the period, entry implied volatility, total P&L, summed identity, residual, and at least three reasons for the residual.
- A short reflection: what you would change about the hedging rule, and what the exercise showed about path dependence.

## Rules

- Use closing prices from a single, named source. Do not change data after the fact.
- Model costs explicitly: at least US$0.01 per share hedged, or your broker's actual rates.
- Gamma and delta may come from your platform or from Black-Scholes at your entry IV; state which.

See the [worked example](gamma-scalp-model-answer.html) and the rubric in the [model answers](model-answers.html).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
