# Module 11: Measuring results

*Level 8: Options in investment portfolios · Module 11 of 11 · US listed options · about 18 minutes*

How to judge an overlay properly: annualised return, volatility, Sharpe and Sortino ratios, maximum drawdown, and upside and downside capture against the plain index and the matching Cboe benchmark.

**Learning objectives.** By the end of this module you will be able to:

- Calculate annualised return, volatility, Sharpe and Sortino ratios from monthly returns
- Measure maximum drawdown and upside and downside capture
- Compare an overlay with both the plain index and its matching Cboe benchmark
- Explain why overlays must be judged over a full market cycle and after costs

**Watch:** [Did the overlay work? (animated explainer, 70 seconds, MP4)](media/m11-animation.mp4) · [narration script](narration.md)

## Three questions before any number

"The overlay made 7% last year" tells you almost nothing. To judge an overlay you need three things decided **before** the program starts, and written into the overlay policy:

1. **Compared with what?** Use two benchmarks: the plain underlying (what you would have earned without the overlay) and the matching Cboe strategy index (what a rules-based version of the same overlay earned). A covered-call program on the S&P 500 is compared with the S&P 500 Total Return index and with BXM, or with BXMD or BXY if it sells out-of-the-money calls [1].
2. **Over what period?** Long enough to include a market fall and a strong rally.
3. **Measured how?** On total return after fees, trading costs and tax, with the six measures below.

![Six measures for an overlay](images/m11-measures.png "The six measures used in this module and how each is calculated from monthly returns.")

## The six measures

All of these are calculated here from **month-end** index values. The figures quoted in this module cover August 2008 to November 2026 (219 months), with three-month US Treasury bill rates from FRED used as the risk-free rate [2]. Index histories are from Cboe and S&P Dow Jones Indices [1][3].

- **Annualised return.** The constant yearly rate that turns the starting value into the ending value: (ending value ÷ starting value)^(12 ÷ months) − 1.
- **Volatility.** The standard deviation of monthly returns multiplied by √12.
- **Sharpe ratio.** Annualised return above Treasury bills divided by volatility: return per unit of total risk [4].
- **Sortino ratio.** The same excess return, divided only by **downside** deviation (here, the variability of returns below the Treasury bill rate). It does not penalise upside variation, which matters for strategies whose returns are skewed [5].
- **Maximum drawdown.** The largest percentage fall from a previous peak to a subsequent low.
- **Upside and downside capture.** The strategy's annualised return in the months the index rose, as a percentage of the index's annualised return in those months; and the same for the months the index fell. An overlay that keeps 75% of the upside while taking 80% of the downside has a less favourable shape than one keeping 70% up and 66% down.

## The Cboe benchmarks, measured

| Index | Annual return | Volatility | Sharpe | Sortino | Max drawdown | Up capture | Down capture |
|---|---|---|---|---|---|---|---|
| S&P 500 TR | 12.1% | 15.6% | 0.72 | 1.10 | −41.8% | 100% | 100% |
| BXM | 6.2% | 11.2% | 0.47 | 0.63 | −33.0% | 53% | 68% |
| BXMD | 9.0% | 13.1% | 0.61 | 0.87 | −37.5% | 74% | 84% |
| PUT | 7.3% | 10.9% | 0.57 | 0.76 | −30.5% | 54% | 63% |
| PPUT | 9.6% | 12.1% | 0.70 | 1.09 | −23.6% | 74% | 80% |
| CLL | 6.6% | 12.3% | 0.47 | 0.65 | −24.8% | 64% | 82% |
| VXTH | 11.0% | 17.8% | 0.59 | 1.21 | −28.2% | 69% | 66% |
| RXM | 7.3% | 9.4% | 0.65 | 0.87 | −22.0% | 46% | 50% |

*Monthly data, August 2008 to November 2026. Calculated for this course from Cboe and S&P Dow Jones Indices data and FRED Treasury bill rates. Index returns exclude fees and costs. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).*

Some readings from the table:

- Over this period, **no overlay index beat the S&P 500's Sharpe ratio**, a period dominated by a long bull market. PPUT came closest (0.70 against 0.72) with a much smaller maximum drawdown.
- **Sortino ranks differently.** VXTH, the index that buys VIX calls as tail protection, has the highest Sortino ratio (1.21) despite the highest volatility, because much of its volatility came from large *gains* in crises [6]. Its best month was +52%.
- **BXM kept 53% of the upside but took 68% of the downside**, which shows the drawback of at-the-money overwriting in a rising market [1]. Note also that BXM's 68% downside capture is far more than the "income cushion" story suggests.
- **CLL**, the collar index, had a low drawdown but captured 82% of down months: its protection only pays when falls exceed the put strike within a quarter [7].

![Upside and downside capture](images/m11-capture.png "Upside and downside capture of each Cboe benchmark against the S&P 500 Total Return index, August 2008 to November 2026.")

> **Key point.** An overlay changes the *shape* of returns. A single number such as annual return or Sharpe ratio cannot describe a shape. Report all six measures, side by side with both benchmarks.

## Judge over a full cycle

![Rolling three-year results](images/m11-rolling.png "The rolling 36-month annualised return of BXMD and PPUT less that of the S&P 500 Total Return index.")

Rolling three-year results show why a short review period misleads. BXMD's rolling three-year return ranged from 9.2 percentage points a year **behind** the index to 3.7 points ahead, and was behind in 93% of the windows. PPUT ranged from 10.0 points behind to 5.7 ahead, and was ahead mainly in the windows that contained the 2020 fall.

A protective overlay is expected to lag in most three-year periods. If the policy says it exists to limit drawdowns, then judging it on return during a bull market will lead to dropping it at the wrong time, often just before it is needed.

**Worked example.** An investor's program sold 30-delta SPY calls monthly on a US$1 million portfolio. Over five years it returned 8.4% a year after costs, against 13.0% for the S&P 500 TR and 9.1% for BXY over the same five years (illustrative figures). Against the plain index the program looks poor; against its matching benchmark it lagged by 0.7% a year, which is likely to reflect trading costs, timing and strike choices. The question for the review is whether the investor still wants the shape of BXY, not whether a bull market made the index the better choice.

## Costs and practical adjustments

Cboe indices are calculated without commissions, bid-ask spreads, fees or taxes [1]. A real program has all of these, and they are proportionally larger for strategies that trade often, such as weekly overwriting. When comparing:

- deduct trading costs and fees from the program, not from the benchmark, and report the gap;
- use total return (dividends reinvested) for both;
- measure in the investor's currency, and say which one (see the previous module);
- record cash flows, so that additions and withdrawals do not distort returns.

> **Warning.** Back-tests and index histories show what *would* have happened under fixed rules, without the investor's real decisions. A program's own record, after costs, is the only real test.

**Try it.** Open the Cboe benchmark overlay explorer, choose a start and end date, and compare annual return, volatility, Sharpe, maximum drawdown and capture for any of the benchmark indices against the S&P 500 TR. Then try a start date just before 2008 and one just after March 2009, and see how the ranking changes.

> **Australian note.** For investors in Australia, the same measures apply to an overlay on Australian shares, with the S&P/ASX 200 Accumulation Index as the plain benchmark. Fund product disclosure statements often quote returns but not drawdown or capture; ask for them.

## Summary

- Decide the benchmarks, review period and measures in the overlay policy before the program starts.
- Use six measures: annualised return, volatility, Sharpe, Sortino, maximum drawdown and upside and downside capture.
- From August 2008 to November 2026 no Cboe overlay index beat the S&P 500's Sharpe ratio, but several had much smaller drawdowns.
- Judge an overlay over a full cycle; protective overlays lag in most rolling three-year periods.
- Compare after fees, costs and tax, in the investor's currency, against both the plain index and the matching Cboe benchmark.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m11-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXMD, BXY)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
2. Federal Reserve Bank of St. Louis (FRED), *3-Month Treasury Bill Secondary Market Rate (TB3MS)*, <https://fred.stlouisfed.org/series/TB3MS> (accessed 17 December 2026).
3. S&P Dow Jones Indices via Yahoo Finance, *S&P 500 Total Return Index (^SP500TR) daily closes*, <https://finance.yahoo.com/quote/%5ESP500TR/history/> (accessed 17 December 2026).
4. William F. Sharpe, Journal of Portfolio Management 21(1), *The Sharpe Ratio (1994)*, <https://doi.org/10.3905/jpm.1994.409501> (accessed 17 December 2026).
5. Frank A. Sortino and Lee N. Price, Journal of Investing 3(3), *Performance Measurement in a Downside Risk Framework (1994)*, <https://doi.org/10.3905/joi.3.3.59> (accessed 17 December 2026).
6. Cboe Global Indices, *Cboe VIX Tail Hedge Index methodology (VXTH)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_VIX_Tail_Hedge_Index_Methodology.pdf> (accessed 17 December 2026).
7. Cboe, *Cboe S&P 500 95-110 Collar Index (CLL) description*, <https://cdn.cboe.com/resources/indices/documents/newcollardescriptionoct1909.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance.
