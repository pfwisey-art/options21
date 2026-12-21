# Module 1: The portfolio objective framework

*Level 8: Options in investment portfolios · Module 1 of 11 · US listed options · about 19 minutes*

Why a portfolio overlay starts with an objective, the five things options can do for a whole portfolio, and how to match an overlay to a mandate, a drawdown tolerance and a tax position.

**Learning objectives.** By the end of this module you will be able to:

- Name the five portfolio uses of options and give a US example of each
- Explain why a portfolio overlay is judged differently from a single trade
- Match an overlay to an investor's mandate, drawdown tolerance and tax position
- Read a risk-return comparison of Cboe strategy benchmarks against the S&P 500

**Watch:** [What is the overlay for? (animated explainer, 92 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## From trades to programs

Levels 4 to 7 judged each strategy on its own: a covered call, a collar or an iron condor either made money or it did not. A **portfolio overlay** is different. It is a set of option positions run continuously, under written rules, on top of an existing portfolio of shares or ETFs. It is judged by what it does to the *whole* portfolio's return, volatility, drawdown and cash flow over years, not by whether this month's calls expired worthless.

That change of view matters because an overlay that loses money on most individual trades can still improve the portfolio (index puts usually expire worthless, yet can cut the worst drawdown), and an overlay that wins on most trades can quietly cost the investor a great deal of return (covered calls in a strong bull market).

> **Key point.** An overlay is a policy, not a trade. Write down the objective, the instruments, the strike and tenor rules, the rolling rules, the risk limits and the benchmark before the first order.

## The five portfolio uses of options

Option uses for portfolios fall into five groups. The same contract can serve different objectives depending on which side you take and what else you hold [1][2].

![Five portfolio uses of options](images/m01-five-uses.png "The five jobs options can do for a portfolio. Each overlay in this level maps to one primary objective; a program that tries to serve all five usually serves none well.")

| Use | What it does | Typical US instrument | Covered in |
|---|---|---|---|
| **Income** | Converts some upside into cash premium now | Covered calls on SPY, QQQ or single stocks | Module 2 |
| **Protection** | Limits losses below a chosen level for a known cost | SPX, XSP or SPY puts; collars | Module 4 |
| **Return enhancement** | Earns the volatility risk premium (implied volatility usually exceeds realised) | Cash-secured put-writes; 30-delta call writing | Modules 2, 3 |
| **Entry and exit pricing** | Sells a put to buy lower, or a call to sell higher, and is paid to wait | Cash-secured puts, covered calls at target prices | Modules 3, 6 |
| **Exposure change** | Raises or lowers market exposure without selling shares | Synthetic futures, index options, deep in-the-money calls | Modules 5, 6 |

The **volatility risk premium** is the tendency for option-implied volatility to exceed the volatility the market later delivers. Option sellers are paid for bearing crash risk, which is why systematic put-writing and call-writing have historically produced competitive risk-adjusted returns, and also why they suffer in sharp sell-offs [3][4].

## Benchmarks: what the published indices show

Cboe calculates a family of **strategy benchmark indices** that apply simple, rules-based option overlays to the S&P 500 using actual SPX option prices [5][6][7]. They are total return indices: dividends are reinvested and collateral earns Treasury bill interest. They are hypothetical, though, so they carry no management fees, taxes or brokerage, and they roll at volume-weighted prices that a retail investor may not achieve.

We downloaded the daily index histories from Cboe and the S&P 500 Total Return Index, and computed every statistic in this level from month-end values [8][9]. The common window starts on 29 August 2008, the first month-end for which the collar index CLL is published, and ends on 30 November 2026: 219 months.

![Return versus risk of Cboe strategy benchmarks](images/m01-risk-return.png "Annualised return against annualised volatility, August 2008 to November 2026. Every option-selling index sits to the left (less volatile) and below (lower return) the S&P 500 Total Return Index over this strong bull-market window.")

| Index | Strategy | Annual return | Volatility | Sharpe ratio | Max drawdown |
|---|---|---|---|---|---|
| S&P 500 TR | Shares only | 12.1% | 15.6% | 0.72 | -41.8% |
| BXM | Buy-write, monthly at-the-money calls | 6.2% | 11.2% | 0.47 | -33.0% |
| BXMD | Buy-write, monthly 30-delta calls | 9.0% | 13.1% | 0.61 | -37.5% |
| PUT | Cash-secured at-the-money put-write | 7.3% | 10.9% | 0.57 | -30.5% |
| PPUT | Shares plus monthly 5% out-of-the-money puts | 9.6% | 12.1% | 0.70 | -23.6% |
| CLL | 95-110 collar | 6.6% | 12.3% | 0.47 | -24.8% |

*Calculated by Options21 from Cboe and S&P Dow Jones Indices data; Sharpe ratio uses the 3-month Treasury bill rate [10]. Hypothetical index results before costs and taxes. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).*

Two lessons stand out. First, every overlay changed the *shape* of returns: lower volatility and shallower drawdowns, bought with lower average return. Second, the result depends heavily on the window. Over the longer period from June 1988, which includes the 2000 to 2002 bear market, the 30-delta buy-write BXMD returned 10.6% a year against 11.2% for the S&P 500, with volatility of 12.4% against 14.6%, giving it a slightly higher Sharpe ratio. Module 11 shows how to measure these trade-offs properly.

> **Warning.** Do not pick an overlay because its backtest looks best. A benchmark tells you what a strategy did in one market history. Choose the overlay that fits the objective, then use the benchmark to check whether your implementation is performing as the strategy should.

## Matching the overlay to the mandate

Three inputs decide which overlay, if any, is suitable.

1. **Mandate.** What is the money for? A retiree drawing 4% a year values steady cash flow; a 35-year-old accumulating for decades values total return and can usually ignore volatility. An investor who must fund a house deposit in 18 months values protection.
2. **Drawdown tolerance.** How large a fall can the investor sit through without selling at the bottom? If the honest answer is 15%, a portfolio of shares alone (the S&P 500 Total Return Index fell 50.9% from peak to trough at month-ends between 2007 and 2009 in our data) is unsuitable without protection or a lower equity weight.
3. **Tax position.** Overlays create frequent taxable events: premiums received, options closed, shares called away. Called-away shares can crystallise a capital gain the investor wanted to defer. For an Australian resident, the timing and character of these gains are worked out under Australian tax law, not US rules; Module 10 gives the general points.

![Matching overlay to mandate](images/m01-mandate-matrix.png "Start with the objective, choose the instrument, and agree in advance what you will give up and how you will measure success.")

> **Worked example.** Margaret, 66, holds a US$800,000 portfolio of US shares and ETFs through a US broker and draws US$32,000 a year. Her stated objectives: income and a smaller worst-case fall. A full at-the-money overwrite would raise cash flow but, on the benchmark evidence, give up a large share of upside. A more suitable policy might write 30-delta SPY calls against **half** the ETF holding, and use part of the premium to buy a quarterly put spread on SPX. Her benchmark is a blend: 50% BXMD and 50% S&P 500 Total Return, with a separate hedge-cost budget. Modules 2 and 4 build each piece.

> **Australian note.** Most readers will run overlays on US holdings in a US-dollar account, while their spending and tax are in Australian dollars. Currency moves can add to or offset overlay results. A US$1,000 premium is worth A$1,538 at AUD/USD 0.65 and A$1,429 at 0.70. Decide in the policy whether the benchmark is measured in US or Australian dollars.

## What a written overlay policy contains

Every program in this level is written up in the same format, which is also the Level 8 assessment:

- **Objective** and the investor's mandate, drawdown tolerance and tax constraints.
- **Instruments**: which underlyings (individual stocks, SPY, SPX, XSP) and why.
- **Strike and tenor rules**: for example, sell 30-delta calls, 30 to 45 days to expiry.
- **Hedge ratio**: how much of the portfolio is covered or protected (Module 4).
- **Rolling rules**: when and how positions are rolled or closed.
- **Risk limits**: portfolio delta, vega and theta budgets (Module 9).
- **Benchmark**: the Cboe index or blend the program will be compared with (Module 11).

> **Try it.** Use the [Cboe benchmark overlay explorer](../tools/overlay-backtester.html) to compare any two of the benchmark indices over the 2008 to 2026 window.

## Summary

- A portfolio overlay is a continuous, rules-based program judged on the whole portfolio, not on individual trades.
- Options serve five portfolio uses: income, protection, return enhancement, entry and exit pricing, and exposure change.
- Cboe strategy benchmarks show that overlays reshape returns: from 2008 to 2026 every option-selling index had lower volatility and lower return than the S&P 500 Total Return Index.
- Match the overlay to the mandate, the drawdown tolerance and the tax position, in that order.
- Write the policy, including the benchmark, before the first trade.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. Lawrence G. McMillan, *Options as a Strategic Investment, 5th edition (Prentice Hall Press, 2012)*, <https://www.optionstrategist.com/products/options-as-a-strategic-investment> (accessed 17 December 2026).
3. Wilshire Analytics for Cboe, *Performance Analysis of Options-Based Benchmark Indexes, June 1986 to December 2018*, <https://cdn.cboe.com/resources/spx/wilshire-options-based-benchmark-indexes-2019.pdf> (accessed 17 December 2026).
4. Roni Israelov and Lars N. Nielsen, Financial Analysts Journal 71(6), *Covered Calls Uncovered (2015)*, <https://doi.org/10.2469/faj.v71.n6.5> (accessed 17 December 2026).
5. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXMD, BXY)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
6. Cboe Global Indices, *Cboe PutWrite Indices methodology (PUT, WPUT)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_PutWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
7. Cboe Global Indices, *Cboe S&P 500 Put Protection Indices methodology (PPUT, PPUT3M)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_SP_500_Put_Protection_Indices_Methodology.pdf> (accessed 17 December 2026).
8. Cboe Global Indices, *Daily index history files (BXM, BXMD, BXY, PUT, CMBO, PPUT, CLL, VXTH, BFLY, RXM, VIX), data to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/bxm/> (accessed 17 December 2026).
9. S&P Dow Jones Indices via Yahoo Finance, *S&P 500 Total Return Index (^SP500TR) daily closes*, <https://finance.yahoo.com/quote/%5ESP500TR/history/> (accessed 17 December 2026).
10. Federal Reserve Bank of St. Louis (FRED), *3-Month Treasury Bill Secondary Market Rate (TB3MS)*, <https://fred.stlouisfed.org/series/TB3MS> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance.
