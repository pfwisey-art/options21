# Module 2: Gamma

*Level 3: The Greeks · Module 2 of 9 · US listed options · about 18 minutes*

Gamma is the rate at which delta changes: the source of convexity that lets long options gain on big moves either way, the spike at the money into expiry that makes 0DTE and weekly options so jumpy, and the difference between running a long gamma and a short gamma book.

**Learning objectives.** By the end of this module you will be able to:

- Explain gamma as the change in delta per US$1 move and as convexity
- Describe how gamma concentrates at the money as expiry approaches, including 0DTE and weekly options
- Calculate dollar gamma and the gamma P&L of a move
- Compare long gamma and short gamma positions and outline gamma scalping

**Watch:** [Gamma: the curve in the line (animated explainer, 65 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Gamma: the rate of change of delta

**Gamma** is the change in an option's delta for a US$1 move in the underlying. If delta is the slope of the option's value curve, gamma is its curvature [1]. Under Black-Scholes-Merton, gamma = e^(−qT)·N′(d1) ÷ (S·σ·√T), where N′ is the standard normal density. Calls and puts with the same strike and expiry have the same gamma, because their deltas differ by a constant [2].

> **Worked example.** The reference XYZ 100 call (stock 100, 60 days, IV 25%, r = 4%) has delta 0.546 and gamma 0.0391. If XYZ rises to 101, delta becomes about 0.546 + 0.039 = 0.585 (the full model gives 0.5846). If XYZ falls to 99, delta drops to about 0.507. One contract's share-equivalent exposure moves from 55 shares to 58 or 51 shares as the stock moves a dollar.

Long options (calls or puts) always have **positive gamma**; short options have **negative gamma**. Shares have zero gamma: their delta is always 1.

## Convexity: why long options gain on big moves either way

Gamma is what makes an option's payoff curved. Because a long call's delta rises as the stock rises and falls as it falls, the position gets longer when it is winning and shorter when it is losing. Over a move ΔS, the gain beyond the delta estimate is about **½·gamma·ΔS²**, and because ΔS is squared that term is positive whichever way the stock moves.

![Convexity: long gamma versus short gamma](images/m02-convexity.png "Left: a long XYZ 100 call gains more than the delta-only line on a rise and loses less on a fall; the shaded gap is the gamma effect. Right: the short call is the mirror image, losing more than delta predicts in both directions.")

> **Worked example.** For one reference contract, the gamma P&L of a US$1 move is ½ × 0.0391 × 1² × 100 = **US$1.96**; for a US$5 move it is ½ × 0.0391 × 25 × 100 = **US$48.87**. Gamma P&L grows with the square of the move: five times the move gives 25 times the gamma P&L.

Nothing comes free. The same model that gives long options positive gamma charges for it through time decay. Module 3 shows that, for an option hedged to delta neutral, theta and gamma are two sides of one trade.

## The gamma spike at the money into expiry

Gamma is concentrated around the strike. Far in or out of the money, delta is already near 1 or 0 and barely changes. At the money, delta is most sensitive, and that sensitivity grows as expiry approaches, roughly with 1 ÷ √T.

![Gamma lives at the money, and grows into expiry](images/m02-gamma-curves.png "Gamma of XYZ 100 options at four times to expiry. With 90 days left gamma is low and spread out; with one day left it is a tall spike within a few dollars of the strike. Near expiry, small moves around the strike swing delta violently.")

![The gamma spike at the money](images/m02-gamma-spike.png "ATM gamma of the XYZ 100 option by days to expiry. It is 0.039 at 60 days, 0.055 at 30, 0.115 at 7 and 0.305 with one day left, about eight times the 60-day value.")

| Days to expiry | ATM gamma | Delta change on a US$1 move |
|---|---|---|
| 365 | 0.015 | 1.5 shares per contract |
| 90 | 0.032 | 3.2 shares |
| 30 | 0.055 | 5.5 shares |
| 7 | 0.115 | 11.5 shares |
| 1 | 0.305 | 30.5 shares |

This matters because short-dated trading now dominates US index options. Zero-days-to-expiry (**0DTE**) options made up a record 66.2% of SPX options volume in July 2026 [3]. Cboe lists SPX expiries every trading day, and weekly options on many stocks and ETFs, so very high-gamma options are always available.

High gamma cuts both ways. A long 0DTE option can multiply in value on a modest move; a short one can turn from a small profit into a large loss within minutes. Market commentary often blames dealers' 0DTE gamma hedging for intraday swings. Cboe's own 2023 analysis found customer 0DTE flow was fairly balanced, leaving market makers with net gamma of roughly US$170 million to US$670 million through the day, about 0.04% to 0.17% of daily S&P 500 futures liquidity [4]. Positioning can change, so treat any single headline estimate of "dealer gamma" with caution.

## Dollar gamma

Gamma per US$1 does not compare well across products: a US$1 move means a lot more for a US$100 stock than for SPY at nearly US$700. Traders therefore restate gamma for a 1% move:

- **Delta change per 1% move** (shares per contract) = gamma × (1% × S) × 100.
- **Gamma P&L of a 1% move** (US$ per contract) = ½ × gamma × (1% × S)² × 100.

![What gamma means in dollars on SPY](images/m02-spy-dollar-gamma.png "One SPY 700 call at four expiries, with SPY at its 16 December 2026 close of 696.15 and an illustrative 20% IV. Left: how many shares delta changes by on a 1% move. Right: the gamma P&L of a 1% move against one day of theta.")

> **Worked example.** With SPY at 696.15 [5], a 1% move is US$6.96. An SPY 700 call with one day left and 20% IV (illustrative) has gamma 0.048, so its delta changes by 0.048 × 6.96 × 100 = **33 shares per contract** on a 1% move, and the gamma P&L of that move is about **US$116**. Its theta is about −US$130 a day. The 30-day call changes by only 7 shares and earns US$24 from the same move, while costing US$30 a day.

In every case the day's theta is close to the gamma P&L of a 1% move, because SPY's daily standard deviation at 20% IV is 20% ÷ √365 ≈ 1.05%. That is not a coincidence, and Module 3 explains why.

## Long gamma and short gamma books

A **book** is a trader's whole collection of positions. Its net gamma describes how it behaves when markets move.

| | Long gamma book | Short gamma book |
|---|---|---|
| Built from | Bought options (long straddles, long calls or puts, backspreads) | Sold options (short straddles, iron condors, covered calls, cash-secured puts) |
| Big move | Gains, and delta grows in the winning direction | Loses, and delta grows in the losing direction |
| Quiet market | Loses theta every day | Earns theta every day |
| Hedging flow | Sells rallies and buys dips to stay neutral | Buys rallies and sells dips to stay neutral |
| Main danger | Paying more theta than the market's movement repays | Gaps and fast markets, where losses accelerate |

The hedging row matters for markets as a whole. A long gamma hedger trades against the move and tends to dampen it; a short gamma hedger trades with the move and can add to it [6]. For a retail trader the practical lesson is simpler: short gamma positions need size limits and exit rules decided before the trade, because losses grow faster than the move.

## Gamma scalping, in brief

**Gamma scalping** is running a long gamma position (for example a long straddle) hedged to delta neutral, and re-hedging as the stock moves: selling shares after a rise, buying after a fall. Each re-hedge locks in part of the gamma P&L. The trade profits if the movement actually realised exceeds what the option's implied volatility charged in theta, and loses otherwise [7]. Level 10 covers the mechanics, hedge frequency and costs in full; Module 9 of this level explains the hedging error that comes from re-hedging only at intervals [8].

> **Try it.** In the [Greeks explorer](../tools/greeks-explorer.html), chart **gamma** against days to expiry and against share price, then switch to the 1-day setting to see the spike.

## Summary

- Gamma is the change in delta per US$1 move; long options have positive gamma, short options negative.
- The gamma P&L of a move is about ½·gamma·ΔS², positive for long options either way.
- Gamma peaks at the money and rises sharply into expiry; a one-day ATM option has about eight times the gamma of a 60-day one.
- Restate gamma per 1% move (dollar gamma) to compare products such as SPY and individual stocks.
- Long gamma books gain from movement and pay theta; short gamma books earn theta and lose on fast moves.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer (gamma by strike and time)](../tools/greeks-explorer.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
2. Options Industry Council, *Volatility and the Greeks*, <https://www.optionseducation.org/advancedconcepts/volatility-the-greeks> (accessed 17 December 2026).
3. Cboe Global Markets, *Market Metrics That Matter: Derivatives July 2026 Volume Highlights*, <https://www.cboe.com/insights/posts/market-metrics-that-matter-derivatives-july-2026-volume-highlights/> (accessed 17 December 2026).
4. Cboe Global Markets (Mandy Xu), *Volatility Insights: Much Ado About 0DTEs, Evaluating the Market Impact of SPX 0DTE Options (8 September 2023)*, <https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options> (accessed 17 December 2026).
5. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for prices and betas)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
6. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/shop/general-finance-investments/dynamic-hedging-managing-vanilla-and-exotic-options-p-9780471152804> (accessed 17 December 2026).
7. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)* (ISBN 978-1-118-41673-0).
8. Phelim P. Boyle and David Emanuel, *Discretely Adjusted Option Hedges, Journal of Financial Economics 8(3), 1980, pp. 259-282*, <https://doi.org/10.1016/0304-405X(80)90003-3> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
