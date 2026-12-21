# Module 6: Systematic and quantitative methods

*Level 10: Professional volatility trading and market structure · Module 6 of 7 · US listed options · about 17 minutes*

Backtests and simulations are where professional option strategies are designed and where most of them fail. This module covers data quality, realistic costs, survivorship and look-ahead bias, Monte Carlo and automated Greek risk reports.

**Learning objectives.** By the end of this module you will be able to:

- Identify the main biases in option backtests
- Quantify the effect of bid-ask costs on a systematic option strategy
- Run a Monte Carlo simulation of strategy outcomes under different return models
- Describe an automated daily Greek risk report

**Watch:** [Why most option backtests lie (animated explainer, 59 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Systematic thinking about options

A systematic approach writes a strategy down as rules, tests the rules on history, and then follows them. Options make this harder than for shares: data are messier, costs are larger, and the risk of a strategy is often hidden in rare events [1].

## Option data and its traps

Historical option data has problems that share data does not:

- **Wide spreads.** Many series trade with spreads that are a large share of the price, so the "price" depends on whether you assume the bid, the offer or the mid.
- **Stale quotes.** A closing quote may not have been tradable at the same time as the underlying's close.
- **Gaps.** Strikes and expiries appear and disappear; some days have no quote at all.
- **Corporate actions.** Splits, special dividends and mergers create adjusted contracts with non-standard deliverables.

> **Key point.** A backtest that trades at the mid of the closing quote is testing a market that did not exist. Model the cost of crossing at least part of the spread on every leg.

## Costs decide systematic option strategies

To show how much costs matter, we tested a simple **monthly at-the-money S&P 500 put-write**: sell a one-month ATM put on the first trading day of each month, hold the collateral in Treasury bills, and let the put settle. We priced the puts with Black-Scholes using VIX as the implied volatility and the 3-month Treasury bill rate as the collateral yield, with real Cboe and FRED data from 2007 to 2026 [2] [3].

![Growth of $1 for a modelled put-write at three cost levels against the Cboe PUT index](images/m06-cost-drag.png "With no costs the model earned about 10.4% a year. Costs of 3% and 6% of premium cut that to about 9.5% and 8.6%. The real Cboe PUT index earned about 7.0% a year over the same period.")

- **No costs:** about **10.4%** a year.
- **Costs of 3% of premium:** about **9.5%**.
- **Costs of 6% of premium:** about **8.6%**.
- **Cboe PUT index (real, published):** about **7.0%**.

The gap between the model and the real PUT index is itself a lesson. VIX measures a whole strip of options, weighted towards expensive downside puts, so it sits above at-the-money implied volatility (Module 4). Using it to price an ATM put **overstates the premium collected**. A model with one optimistic input beat the real benchmark by more than three points a year. Always compare a backtest with a published benchmark where one exists.

> **Worked example.** Suppose a strategy collects a premium of 2% of notional a month. Costs of 3% of premium are 0.06% a month, or about 0.7% a year. That looks small, but it is a large share of a strategy whose excess return over cash might be only a few per cent a year.

## Biases that flatter backtests

- **Survivorship bias.** Testing only today's index members ignores companies that failed or were taken over.
- **Look-ahead bias.** Using data that were not available at the time, such as a settlement price before it was published, or a revised index list.
- **Overfitting.** Bailey, Borwein, López de Prado and Zhu show that if you try enough parameter combinations, the best one is likely to look good purely by chance, and to fail out of sample [4]. The more variations you test, the higher the bar a result must clear.

**Defences:**

1. Write the hypothesis before looking at results.
2. Keep an untouched out-of-sample period and test on it once.
3. Report every variation you tried, not just the best.
4. Prefer rules with an economic reason, such as the variance risk premium, over rules found by searching.

## Monte Carlo: the model sets the tail

History is one path. **Monte Carlo simulation** draws thousands of possible paths from a model, so you can see the range of outcomes. The answer depends heavily on the model.

We sold an XYZ 92/108 strangle with 30 days to expiry at 20% implied volatility for about **$42.65** per strangle, then simulated 10,000 outcomes under two models:

![Histograms of strangle P&L under a lognormal model and a model with Merton jumps](images/m06-mc-tails.png "Adding jumps (one a year, averaging −8%) barely changes the win rate but makes the left tail much worse: the 1st percentile loss grows from about $514 to about $807.")

| | Lognormal, vol 18% | With jumps |
|---|---|---|
| Win rate | about 89% | about 86% |
| Average P&L | about +$13 | about −$6 |
| 1st percentile | about −$514 | about −$807 |

The strangle's average profit turns negative once jumps are included, and its 1st percentile loss grows by more than half, while the win rate barely moves. A high win rate says almost nothing about whether a short-option strategy has positive expectancy [5] [6].

## The daily risk report

Professional desks produce the same risk report every day before the open. A minimal version has:

- **Greeks by underlying:** net delta, gamma, vega and theta.
- **Scenario grid:** P&L for a range of price moves and implied volatility changes.
- **Limits:** maximum loss per scenario, vega and margin, with breaches flagged.

![Scenario grid of P&L for a short SPX strangle hedged with long puts](images/m06-risk-report.png "Scenario P&L for 10 short SPX 5,700/6,300 strangles hedged with 10 long 5,400 puts. The worst cell, a 10% fall with volatility up 8 points, loses about US$357,000.")

In our example the worst scenario, a 10% fall with implied volatility up 8 points, loses about **US$357,000**. Seeing that number before the fact is the point of the report: if it is larger than you can bear, the position is too big, whatever its expected return.

> **Australian note.** If you run systematic strategies for clients rather than yourself, that may be a financial service requiring an AFSL or authorisation. Personal backtesting and trading of your own money is not.

> **Try it.** Take one rule-based strategy you trade. List every parameter in it. For each, write down whether you chose it before or after looking at results. Anything chosen afterwards needs out-of-sample testing.

## Summary

- Option data have wide spreads, stale quotes and gaps; model costs on every leg.
- A modelled SPX put-write earned 10.4% a year with no costs, 8.6% with costs of 6% of premium; the real Cboe PUT index earned 7.0%.
- Survivorship, look-ahead and overfitting flatter backtests; test out of sample.
- Monte Carlo results depend on the model; adding jumps worsened a strangle's 1st percentile from about −$514 to about −$807.
- A daily risk report of Greeks, scenarios and limits shows the loss you could face before it happens.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Euan Sinclair, *Positional Option Trading (Wiley, 2020)*, <https://www.wiley.com/en-us/Positional+Option+Trading%3A+An+Advanced+Guide-p-9781119583516> (accessed 17 December 2026).
2. Cboe Global Markets, *VIX and SPX daily index history (CSV downloads)*, <https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe strategy benchmark index history: BXM and PUT (CSV downloads)*, <https://cdn.cboe.com/api/global/us_indices/daily_prices/BXM_History.csv> (accessed 17 December 2026).
4. Bailey, Borwein, Lopez de Prado and Zhu (SSRN), *The Probability of Backtest Overfitting*, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2326253> (accessed 17 December 2026).
5. Robert C. Merton (Journal of Financial Economics, 1976), *Option pricing when underlying stock returns are discontinuous*, <https://doi.org/10.1016/0304-405X(76)90022-2> (accessed 17 December 2026).
6. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/Dynamic+Hedging%3A+Managing+Vanilla+and+Exotic+Options-p-9780471152804> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
