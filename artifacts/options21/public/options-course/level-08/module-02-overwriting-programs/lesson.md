# Module 2: Overwriting programs

*Level 8: Options in investment portfolios · Module 2 of 11 · US listed options · about 18 minutes*

How to run a covered call program on a portfolio: single-stock versus index overwriting, choosing strikes by delta or percentage, monthly versus weekly tenors, partial and conditional overwriting, and what the investor gives up.

**Learning objectives.** By the end of this module you will be able to:

- Compare single-stock and index overwriting for a diversified portfolio
- Choose a strike by delta or percentage out of the money and explain the trade-off
- Design a partial or conditional overwrite rule
- Explain capped upside, path dependency and assignment of core holdings using BXM, BXY and BXMD data

**Watch:** [Running an overwrite (animated explainer, 73 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## What an overwrite is

An **overwriting program** sells call options, month after month, against shares the investor already owns and intends to keep. Each call is a **covered call**: if it is assigned, the shares are delivered, so there is no extra loss from the call itself [1][2]. The investor gives up gains above the strike for the life of the call in exchange for premium received now.

Level 4 covered the single covered call. This module is about running it as a *program*: which holdings to write on, which strikes and tenors to use, how much of the holding to cover, and how to judge the results against Cboe's buy-write benchmarks.

## Single-stock versus index overwriting

| | Single-stock overwriting | Index overwriting |
|---|---|---|
| **Example** | Calls on each of AAPL, MSFT, NVDA held | Calls on SPY, or SPX/XSP against a diversified portfolio |
| **Premium** | Higher (single stocks are more volatile) | Lower |
| **Basis risk** | None: the call is on the shares you hold | The portfolio and the index can diverge |
| **Assignment** | American-style: shares can be called away early | SPX and XSP are European-style and cash-settled; no shares are called away [3][4] |
| **Workload** | One position per holding | One or a few positions |
| **Event risk** | Earnings and takeovers move single stocks sharply | Diversified |

Writing **SPX or XSP** calls against a portfolio of US shares is not a true covered call for margin purposes: the shares do not cover a cash-settled index call, so a broker treats the calls as uncovered and requires margin, unless the account uses portfolio margin (Level 9) [5]. Writing **SPY** calls against SPY shares is covered. For most individual investors, index overwriting is done with the ETF they actually hold.

## Choosing the strike

There are two common ways to set the strike:

- **Percentage out of the money**, as in Cboe's BXY index, which sells a one-month call 2% above the S&P 500 each month [6].
- **By delta**, as in BXMD, which sells the out-of-the-money call with a delta closest to 0.30 [6]. Delta-based strikes adapt automatically: when volatility is high, a 30-delta call sits further out of the money.

The original benchmark, **BXM**, sells the at-the-money call: the nearest strike at or above the index value [6].

> **Worked example.** SPY trades at US$680 (illustrative, not market data). With 30 days to expiry, implied volatility 15%, a 3.9% interest rate and a 1.1% dividend yield, Black-Scholes gives these premiums for one call (100 shares):
>
> | Call written | Premium | Premium per contract | Maximum profit (shares + call) | Break-even |
> |---|---|---|---|---|
> | 680 (at the money, delta 0.53) | 12.44 | US$1,244 | US$1,244 | US$667.56 |
> | 694 (2% out of the money) | 6.59 | US$659 | US$2,059 | US$673.41 |
> | 698 (delta 0.30) | 5.37 | US$537 | US$2,337 | US$674.63 |
>
> The at-the-money call pays more than twice as much as the 30-delta call, but every dollar SPY rises above 680 goes to the call buyer. The 30-delta call leaves US$18 a share of upside before the cap.

![Three covered calls on SPY](images/m02-strike-choice.png "Expiry profit and loss of 100 SPY shares bought at 680 with an at-the-money, a 2% out-of-the-money and a 30-delta call written against them. Higher premium buys a lower cap.")

## Monthly versus weekly tenor

Time value grows roughly with the square root of time, so short-dated options collect more premium per day. In the example above, a 7-day at-the-money call is worth 5.82. Written 52 times a year that is about 302.6 per share of gross premium, compared with 12.44 × 12 = 149.3 for monthly calls. But weekly writing means four or five times the trades and bid-ask costs, more frequent assignment decisions, and maximum **gamma** exposure: a sharp rally in the last days before expiry caps the portfolio again and again. Cboe also publishes a weekly buy-write index (BXMW) for comparison. Most portfolio programs use 30 to 45-day calls.

## What the benchmarks show

![Buy-write benchmarks since 2002](images/m02-buywrite-growth.png "Growth of US$100 from June 2002 to November 2026 (log scale). The at-the-money BXM grew to US$456, the 2% OTM BXY to US$725 and the 30-delta BXMD to US$789, against US$1,174 for the S&P 500 Total Return Index.")

From 28 June 2002 to 30 November 2026, US$100 in the S&P 500 Total Return Index grew to about US$1,174. BXM grew to US$456, BXY to US$725 and BXMD to US$789 [7][8]. Over this strongly rising period, selling calls further out of the money kept much more of the market's return. Earlier research on BXM, over a period with more sideways markets, found returns close to the index with about two-thirds of the volatility [9], and a later study by Israelov and Nielsen showed that a covered call is mostly a passive equity position plus a short volatility position, with the equity exposure falling just when the market rallies [10].

## Partial and conditional overwriting

Few portfolio managers overwrite 100% of a holding. Common refinements:

- **Partial overwrites.** Write calls on 25% to 50% of the shares. The portfolio keeps full participation on the uncovered part.
- **Conditional overwrites.** Write only when implied volatility is high relative to its own history (for example, **IV rank** above 50, where IV rank places today's implied volatility within its 52-week range). The investor collects premium when it is richest and leaves the upside open when it is cheap.
- **Event filters.** Skip single-stock calls that span an earnings date, or write further out of the money across one.

> **Worked example.** An investor owns 1,000 SPY shares bought at 680 and writes five 698 calls (half the holding) for 5.37, receiving US$2,685. If SPY finishes at 740, the shares gain US$60,000 and the five calls lose (740 − 698 − 5.37) × 500 = US$18,315, a net gain of US$41,685. With all ten contracts written, the gain is capped at (698 − 680 + 5.37) × 1,000 = US$23,370.

![Partial overwriting](images/m02-partial.png "Profit and loss on 1,000 SPY shares with 0%, 50% and 100% of the holding overwritten with 30-delta calls. The half-written position keeps half the upside above the strike.")

## What the investor gives up

1. **Capped upside.** Gains above the strike belong to the call buyer. In strong years the gap to the index is large.
2. **Path dependency.** A covered call keeps almost the full downside of the shares. After a fall, the next call is written at a lower strike; if the market then rallies sharply, the portfolio is capped below where it started. The investor can lose on the way down and miss the recovery.
3. **Assignment of core holdings.** American-style calls on stocks and ETFs can be assigned before expiry, especially just before an ex-dividend date (Level 9, Module 4). A long-held share with a large unrealised gain can be called away, creating a tax event the investor did not plan.

> **Australian note.** If shares bought years ago are called away, the sale is a disposal for Australian capital gains tax purposes, with the timing set by when the contract to sell is formed. Rolling calls up and out to avoid assignment has its own costs. Model these outcomes with a registered tax agent before overwriting long-held positions.

> **Try it.** Compare BXM, BXY and BXMD over any start date in the [Cboe benchmark overlay explorer](../tools/overlay-backtester.html).

## Summary

- An overwriting program sells calls continuously against shares held, trading upside for premium.
- Index overwriting with SPY is covered; SPX or XSP calls against a share portfolio are treated as uncovered unless the account uses portfolio margin.
- Strikes set by delta (BXMD) or percentage (BXY) kept far more of the 2002 to 2026 bull market than at-the-money writing (BXM).
- Partial and conditional overwrites keep some upside and collect premium when it is richest.
- The costs are capped upside, path dependency and possible assignment of core holdings.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Options Industry Council, *Covered Call (Buy-Write) strategy*, <https://www.optionseducation.org/strategies/all-strategies/covered-call-buy-write> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
3. Cboe Global Markets, *SPX Index Options fact sheet (comparison of S&P 500 option products)*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).
4. Cboe Global Markets, *XSP Index Options fact sheet*, <https://cdn.cboe.com/resources/xsp/XSP_Options_Fact_Sheet.pdf> (accessed 17 December 2026).
5. Cboe Global Markets, *Strategy-based Margin (Cboe Rule 10.3 summary)*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
6. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXMD, BXY)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
7. Cboe Global Indices, *Daily index history files (BXM, BXMD, BXY, PUT, CMBO, PPUT, CLL, VXTH, BFLY, RXM, VIX), data to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/bxm/> (accessed 17 December 2026).
8. S&P Dow Jones Indices via Yahoo Finance, *S&P 500 Total Return Index (^SP500TR) daily closes*, <https://finance.yahoo.com/quote/%5ESP500TR/history/> (accessed 17 December 2026).
9. Robert E. Whaley, Journal of Derivatives 10(2), *Return and Risk of CBOE Buy Write Monthly Index (2002)*, <https://doi.org/10.3905/jod.2002.319194> (accessed 17 December 2026).
10. Roni Israelov and Lars N. Nielsen, Financial Analysts Journal 71(6), *Covered Calls Uncovered (2015)*, <https://doi.org/10.2469/faj.v71.n6.5> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
