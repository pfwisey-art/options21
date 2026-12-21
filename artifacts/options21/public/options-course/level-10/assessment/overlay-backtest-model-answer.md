# Part C model answer: ten-year overlay backtest

Computed from Cboe index histories (downloaded 17 December 2026) and FRED DTB3, monthly closes 2016-12 to 2026-11 (120 monthly returns).

![Growth of $1 for SPX price index, BXM, PUT and PPUT](images/overlay-backtest.png "Over the decade all three overlays lagged the S&P 500 price index. The protective put came closest, while buy-write and put-write lagged by about five points a year.")

| Series | Annual return | Annual volatility | Max drawdown | Sharpe | Growth of $1 |
|---|---|---|---|---|---|
| SPX | 12.82% | 15.38% | -24.8% | 0.70 | 3.34 |
| BXM | 7.23% | 10.48% | -22.2% | 0.49 | 2.01 |
| PUT | 7.98% | 9.76% | -20.7% | 0.59 | 2.16 |
| PPUT | 11.84% | 12.40% | -20.8% | 0.77 | 3.06 |
| BXM after 0.75% costs | 6.43% | 10.48% | -22.4% | 0.41 | 1.86 |

**Sharpe** uses monthly excess returns over the prior month's 3-month T-bill rate, annualised.

## Answers

**1. Results.** See the table. All three overlays had lower volatility than the index and smaller maximum drawdowns, but lower returns over a strong decade for US equities. BXM and PUT gave up about five points a year by capping upside. PPUT lagged by only about one point a year and had the highest Sharpe ratio, helped by its smaller loss in early 2020. Note that PPUT still pays for protection every month; its result depends heavily on the timing of sharp falls in this particular decade.

**2. The price-index bias.** BXM, PUT and PPUT include dividends (and for PUT, T-bill interest on collateral); the SPX price index excludes dividends of roughly 1.3% to 2% a year over this period. The comparison therefore **flatters the overlays** relative to holding the index. The fix is an S&P 500 total-return series (SPXT), or adding a dividend yield series to SPX.

**3. Costs.** Taking 0.75% a year from BXM cut its annual return from 7.23% to 6.43%. Real implementation costs (spreads, commissions, slippage at the roll) vary; the benchmark indices assume trading at set reference prices.

**4. Recommendation (what a strong answer says).** Over this decade the overlays traded upside for lower volatility. A buy-write or put-write can suit an investor who values income and lower volatility and accepts lagging in strong rallies; the protective put cost less than its reputation suggests over this decade, but a single period with well-timed crashes flatters insurance strategies. The evidence is one ten-year period of index data with no taxes and stylised costs, so it should be checked over other periods (such as 2007 to 2016) and out of sample before relying on it.

## Part C rubric (30 marks)

| Criterion | Marks | Full marks require |
|---|---|---|
| Correct statistics for all four series | 10 | Within 0.2 points of the model, method shown |
| Price-index bias explained | 6 | Direction (flatters overlays), size (dividends), fix (total-return series) |
| Cost analysis | 4 | Correct adjusted return and comment on realism |
| Recommendation | 8 | Linked to objectives and evidence; acknowledges limits |
| Data sources and reproducibility | 2 | Source, date and method stated |

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
