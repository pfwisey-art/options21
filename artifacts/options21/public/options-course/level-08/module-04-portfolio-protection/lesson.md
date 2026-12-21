# Module 4: Portfolio protection

*Level 8: Options in investment portfolios · Module 4 of 11 · US listed options · about 19 minutes*

Protecting a whole portfolio with index options: the beta-weighted hedge ratio, put spreads, collars and fences to cut cost, rolling schedules, tail hedges with VIX calls, the cost of carry, and monetising a hedge after a fall.

**Learning objectives.** By the end of this module you will be able to:

- Calculate a beta-weighted hedge ratio in SPX, XSP or SPY contracts
- Compare the cost and payoff of puts, put spreads and collars on a portfolio
- Measure the annual cost of carry of a rolling hedge and compare it with PPUT, CLL and VXTH
- Plan how to monetise or roll a hedge after a market fall

**Watch:** [Insuring a portfolio (animated explainer, 78 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Single-stock or whole-portfolio protection

A **protective put** on each holding protects against everything that can go wrong with that share: a market fall, a profit warning, a fraud. But a portfolio of 25 holdings needs 25 sets of puts, and single-stock puts are expensive because single stocks are volatile [1]. **Index puts** on SPX, XSP or SPY protect a diversified portfolio against the one risk diversification cannot remove: a fall in the whole market. They are cheaper per dollar protected and need one position, but they leave **basis risk**: if the portfolio falls more than the index, or for reasons of its own, the hedge does not cover the difference.

| Product | Multiplier | Notional at SPX 6,974.08 | Style and settlement |
|---|---|---|---|
| SPX | US$100 x index | US$697,408 | European, cash-settled |
| XSP (Mini-SPX) | US$100 x (index / 10) | US$69,741 | European, cash-settled |
| SPY (ETF) | 100 shares | about US$69,500 | American, physical delivery of ETF shares |

SPX and XSP are European-style and cash-settled, so there is no early assignment and no shares change hands [2][3]. XSP's smaller size makes it practical for portfolios under a few million dollars.

## The beta-weighted hedge ratio

A portfolio with a **beta** of 1.15 has historically moved about 1.15% for each 1% move in the S&P 500. To hedge its market exposure, protect the beta-weighted value, not the face value:

**Contracts = portfolio value × beta ÷ (index level × multiplier)**

> **Worked example.** A US$1,000,000 portfolio of US shares with a beta of 1.15. The S&P 500 closed at 6,974.08 on 16 December 2026 [4].
>
> - Beta-weighted exposure: 1,000,000 × 1.15 = **US$1,150,000**
> - One XSP contract: 697.408 × 100 = **US$69,741**
> - Contracts: 1,150,000 ÷ 69,741 = **16.49**, so 16 XSP puts (a 97% hedge), or 2 SPX puts (a 121% hedge)

![The beta-weighted hedge ratio](images/m04-hedge-ratio.png "Size an index hedge on the beta-weighted exposure, then divide by the notional value of one contract.")

Beta is an estimate from past data and changes over time; a hedge ratio is only as good as the beta behind it. Recalculate it at each roll.

> **Try it.** The [beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html) works out contracts for SPX, XSP and SPY and prices puts, put spreads and collars.

## Cutting the cost: put spreads, collars and fences

We priced three-month hedges for the same portfolio with Black-Scholes, using a higher implied volatility for lower strikes to reflect the index **volatility skew** (illustrative, not market data): 19% for the 95% put, 25% for the 85% put and 13% for the 105% call, with r 3.9% and a 1.2% dividend yield.

| Hedge (16 XSP contracts, 91 days) | Cost | % of portfolio | Portfolio P&L if SPX falls 20% | If SPX falls 10% | If SPX rises 10% |
|---|---|---|---|---|---|
| None | 0 | 0 | −US$230,000 | −US$115,000 | +US$115,000 |
| Buy 662.5 puts (95%) at 10.59 | US$16,944 | 1.7% | −US$79,626 | −US$76,212 | +US$98,056 |
| Put spread: buy 662.5, sell 592.5 (85%) | US$11,840 | 1.2% | −US$129,840 | −US$71,108 | +US$103,160 |
| Collar: buy 662.5 put, sell 732.5 call (105%) | US$5,536 | 0.6% | −US$68,218 | −US$64,804 | +US$54,026 |

*Results assume the portfolio moves exactly 1.15 times the index; real portfolios will differ.*

![Hedging a US$1 million portfolio](images/m04-hedge-choices.png "Three-month profit and loss of the portfolio with and without each hedge. The put caps the loss; the put spread protects only between the two strikes; the collar is cheapest because it gives up gains above the call strike.")

- A **put spread** sells a lower-strike put to cut the cost. Protection stops at the lower strike, which is exactly where a crash hedge is most needed.
- A **collar** sells an out-of-the-money call to finance the put, capping gains above the call strike [5].
- A **fence** (put spread collar) combines both: buy a put, sell a lower put and sell a call, often for zero net premium.

> **Key point.** Every way to make protection cheaper gives something up: crash protection (put spread), upside (collar), or both (fence). Decide which risk you can live with before choosing.

## Rolling schedules and the cost of carry

A hedge must be renewed as it expires. Common schedules are **monthly** (like Cboe's PPUT, which buys a one-month 5% out-of-the-money SPX put every month) and **quarterly** (like the put leg of the CLL collar index, which buys three-month 5% out-of-the-money puts and sells one-month 10% out-of-the-money calls) [6][7]. Quarterly puts cost less per year than monthly puts at the same moneyness, because time value grows more slowly than time.

The **cost of carry** of a hedge is the premium spent per year as a percentage of the portfolio. The 95% put above costs 1.7% a quarter; rolled four times a year at similar prices, that is about **6.8% a year**, more than half of the S&P 500's long-run average return. That is why permanent full put protection is rare, and why most programs use spreads, collars, partial hedge ratios or hedge only when a specific risk is in view.

![Drawdowns of protected benchmarks](images/m04-drawdowns.png "Drawdown from the previous month-end peak, August 2008 to November 2026. PPUT, CLL and VXTH all had much shallower worst drawdowns than the S&P 500 Total Return Index's −41.8%.")

From August 2008 to November 2026, PPUT's worst month-end drawdown was −23.6% and CLL's −24.8%, against −41.8% for the S&P 500 Total Return Index; PPUT returned 9.6% a year against 12.1% [4][8].

## Tail hedging with deep OTM puts or VIX calls

A **tail hedge** protects only against extreme falls, using deep out-of-the-money puts or calls on volatility. Cboe's **VXTH** index adds one-month 30-delta VIX calls to an S&P 500 portfolio each month, with the weight in calls varying according to the level of VIX futures [9]. VIX tends to jump when the market falls sharply, so VIX calls can pay off many times their cost in a crisis. They also expire worthless in most months, and VIX options settle on a special opening quotation, not on the spot VIX you see on screen. In our 2008 to 2026 data, VXTH returned 11.0% a year with a worst drawdown of −28.2%, but with volatility of 17.8%, higher than the index itself.

## Monetising a hedge after a fall

Suppose the S&P 500 falls 15% in the first six weeks of the three-month hedge and put implied volatility jumps from 19% to 30%. The portfolio has lost about **US$172,500**. Each 662.5 XSP put, now well in the money with 49 days left, is worth about **73.15**, so the 16 puts are worth about **US$117,040**, against the US$16,944 paid (illustrative Black-Scholes values). The choices are:

1. **Hold.** Keep full protection. The puts lose value quickly if the market rebounds or volatility falls.
2. **Sell and bank the gain.** Lock in the hedge profit, leaving the portfolio unhedged after the fall.
3. **Roll down.** Sell the deep in-the-money puts and buy new puts at a lower strike (for example 95% of the new index level), banking most of the gain while keeping protection.

Professionals usually write the rule in advance, for example "roll down when the hedge has gained more than five times its cost", because decisions made during a crash are rarely calm ones.

> **Australian note.** A US-dollar hedge protects US-dollar losses. For an Australian investor, the Australian dollar has historically tended to fall in global sell-offs, which can partly cushion US share losses in Australian-dollar terms. That is a historical tendency, not a rule; do not count it as a hedge.

## Summary

- Index puts hedge market risk cheaply; single-stock puts also cover stock-specific risk.
- Contracts = portfolio value × beta ÷ (index level × multiplier): 16 XSP puts for US$1 million at beta 1.15.
- Put spreads, collars and fences cut cost by giving up crash protection, upside, or both.
- A rolling 5% out-of-the-money put hedge can cost several per cent a year; PPUT and CLL show the reward was much shallower drawdowns.
- Decide in advance how to hold, sell or roll down a hedge after a fall.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Options Industry Council, *Protective Put strategy*, <https://www.optionseducation.org/strategies/all-strategies/protective-put-married-put> (accessed 17 December 2026).
2. Cboe Global Markets, *SPX Index Options fact sheet (comparison of S&P 500 option products)*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).
3. Cboe Global Markets, *XSP Index Options fact sheet*, <https://cdn.cboe.com/resources/xsp/XSP_Options_Fact_Sheet.pdf> (accessed 17 December 2026).
4. Cboe Global Indices, *Daily index history files (BXM, BXMD, BXY, PUT, CMBO, PPUT, CLL, VXTH, BFLY, RXM, VIX), data to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/bxm/> (accessed 17 December 2026).
5. Options Industry Council, *Collar strategy*, <https://www.optionseducation.org/strategies/all-strategies/collar-protective-collar> (accessed 17 December 2026).
6. Cboe Global Indices, *Cboe S&P 500 Put Protection Indices methodology (PPUT, PPUT3M)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_SP_500_Put_Protection_Indices_Methodology.pdf> (accessed 17 December 2026).
7. Cboe, *Cboe S&P 500 95-110 Collar Index (CLL) description*, <https://cdn.cboe.com/resources/indices/documents/newcollardescriptionoct1909.pdf> (accessed 17 December 2026).
8. Cboe, *Benchmark Indices Series: Hedging Downside Exposure with PPUT, CLL and CLLZ Indices*, <https://www.cboe.com/insights/posts/benchmark-indices-series-hedging-downside-exposure-with-pput-cll-and-cllz-indices> (accessed 17 December 2026).
9. Cboe Global Indices, *Cboe VIX Tail Hedge Index methodology (VXTH)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_VIX_Tail_Hedge_Index_Methodology.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
