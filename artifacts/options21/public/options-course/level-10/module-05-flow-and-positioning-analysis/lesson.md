# Module 5: Flow and positioning analysis

*Level 10: Professional volatility trading and market structure · Module 5 of 7 · US listed options · about 17 minutes*

Open interest, volume and dealer hedging leave footprints in the market. This module separates what the evidence supports, such as pinning and the dampening effect of dealer long gamma, from popular folklore.

**Learning objectives.** By the end of this module you will be able to:

- Read an open interest map and a put/call ratio critically
- Calculate dealer gamma exposure (GEX) under stated assumptions
- Explain vanna and charm flows into expiry
- Evaluate max pain, pinning and 0DTE impact against the evidence

**Watch:** [Reading the footprints of dealer hedging (animated explainer, 60 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## Reading the positioning behind prices

Option open interest and volume describe where risk sits in the market. Because market makers hedge that risk, positioning can create predictable flows in the underlying, especially around expiry. This module covers the tools traders use to read those flows, and how strong the evidence is for each [1].

## Open interest and volume

**Open interest** is the number of contracts outstanding at the end of a day. **Volume** is the number traded during the day. Rising open interest with high volume means new positions are being opened; falling open interest means positions are being closed.

![Open interest by strike for a hypothetical SPX expiry](images/m05-oi-map.png "Open interest clusters at round strikes. Here call interest peaks at 6,000 and put interest is spread across lower strikes, with a put/call open interest ratio of about 1.06.")

On an open interest map, look for:

- **Clusters at round strikes.** These are where the largest hedges sit and where expiry-day flows concentrate.
- **Put walls and call walls.** Large put interest below the market and call interest above are often described as support and resistance. Treat that as a hypothesis, not a fact.
- **Put/call ratios.** Cboe publishes daily put/call volume ratios [2]. They are noisy and best read as an extreme-sentiment gauge rather than a timing signal.

> **Warning.** Open interest does not show who is long and who is short. A large position at one strike might be customers long, customers short, or both sides of a spread.

## Gamma exposure (GEX)

**Gamma exposure** estimates the dollar amount of the underlying that dealers would need to buy or sell to stay hedged after a 1% move. For each strike:

**GEX = Γ × open interest × 100 × S² × 1%**

summed across strikes, with a sign that depends on whether dealers are assumed to be long or short each option. The common convention, popularised by SqueezeMetrics, assumes customers **sell calls** (so dealers are long calls) and **buy puts** (so dealers are short puts) [3].

![Dealer GEX profile across index levels for a hypothetical SPX expiry](images/m05-gex-profile.png "Under the usual assumptions, dealer gamma is positive above about 5,975 and negative below it. With the index at 6,000, estimated GEX is about +US$0.66 billion per 1% move.")

In this hypothetical book, GEX is positive above the **zero-gamma level** of about **5,975** and negative below it. At 6,000 the estimate is about **+US$0.66 billion per 1% move**: a 1% rally would require dealers to sell about that much, and a 1% fall to buy about that much.

**Why it might matter.**

- **Positive GEX:** dealers hedge against the move, which tends to dampen volatility.
- **Negative GEX:** dealers hedge with the move, which can amplify it.

Barbon and Buraschi found that when dealer gamma is negative, intraday momentum and volatility tend to be higher, consistent with hedging amplifying moves [4]. Baltussen and co-authors found that hedging demand from options and leveraged ETFs predicts end-of-day momentum across many markets [5].

> **Key point.** GEX is a model output built on an assumption about who holds what. It can be a useful context variable for volatility. It is not a precise level where the market must turn.

## Charm and vanna flows

Two second-order Greeks drive hedging flows into expiry.

- **Charm** is the change in delta as time passes. Out-of-the-money option deltas shrink towards zero and in-the-money deltas move towards one as expiry approaches, even if price does not move.
- **Vanna** is the change in delta when implied volatility changes. When implied volatility falls, out-of-the-money option deltas fall.

![Delta of an SPX 6,050 call at 20, 10, 3 and 1 days to expiry](images/m05-charm.png "As expiry nears, the call's delta curve steepens: below the strike delta falls towards zero, above it delta rises towards one. Dealers who hedged those deltas must unwind as time passes.")

> **Worked example.** Dealers are short customer-bought SPX puts, hedged by being short futures. Over the final week, if the index stays put and implied volatility drifts lower, both charm and vanna shrink the puts' deltas. Dealers then buy back futures. That is one explanation offered for the tendency of markets to drift higher into some monthly expiries. The effect is debated and should be tested, not assumed.

## Pinning and max pain

**Pinning** is the tendency of a stock to close near a heavily traded strike on expiry. Ni, Pearson and Poteshman found that optionable stocks' closing prices cluster at strike prices on expiry dates, with the effect linked to hedge rebalancing by delta-hedged positions and to possible manipulation by option writers [6].

**Max pain** is the strike at which option holders' total payoff would be smallest. Retail sites often present it as a price magnet. The research support for max pain as a forecasting tool is far weaker than for pinning itself, and the two should not be confused.

> **Warning.** Pinning is a small effect concentrated in the last hours before expiry in stocks with large open interest. It is not a reason to expect a stock to travel to a given strike over days.

## Zero-days-to-expiry (0DTE) options

0DTE options now dominate SPX trading. Cboe reported that 0DTE options made up **66.2%** of SPX options volume in July 2026 [7].

Many commentators warned that 0DTE hedging could destabilise the index. Cboe's own analysis of customer 0DTE flow found it broadly balanced between buying and selling, leaving market makers with a net gamma position estimated at about **US$170 million to US$670 million**, or roughly **0.04% to 0.17%** of daily S&P 500 futures liquidity [8]. Dim, Eraker and Vilkov likewise found no evidence that 0DTE trading increased volatility on average [9].

> **Australian note.** Positioning data for ASX options is far sparser than for US index options, and the market is small enough that a single institution's position can dominate a strike. GEX-style analysis built for SPX does not translate directly to the ASX.

> **Try it.** Open the GEX calculator in this level's tools. Enter open interest for five strikes, then flip the dealer-side assumption for calls. Note how far the zero-gamma level moves. That sensitivity is the main thing to remember about GEX.

## Summary

- Open interest shows where positions sit; it does not show who is long or short.
- GEX estimates dealer hedging per 1% move; in our hypothetical book it was about +US$0.66 billion at 6,000, with zero gamma near 5,975.
- Negative dealer gamma is associated with stronger intraday momentum and volatility in research, but GEX levels are model-dependent.
- Charm and vanna create hedging flows into expiry; pinning near large strikes is documented, max pain much less so.
- 0DTE options were 66.2% of SPX volume in July 2026, but Cboe's analysis finds small net market-maker gamma.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Dealer gamma (GEX) calculator](../tools/gex-calculator.html)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew (2014)*, <https://www.amazon.com/Trading-Volatility-Correlation-Term-Structure/dp/1461108756> (accessed 17 December 2026).
2. Cboe Global Markets, *US Options Market Statistics (volume and put/call ratios)*, <https://www.cboe.com/markets/us/options/market-statistics> (accessed 17 December 2026).
3. SqueezeMetrics Research, *Gamma Exposure (GEX): Quantifying hedge rebalancing in SPX options (2016, revised 2017)*, <https://squeezemetrics.com/download/white_paper.pdf> (accessed 17 December 2026).
4. Barbon and Buraschi (SSRN working paper), *Gamma Fragility*, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3725454> (accessed 17 December 2026).
5. Baltussen, Da, Lammers and Martens (Journal of Financial Economics, 2021), *Hedging demand and market intraday momentum*, <https://doi.org/10.1016/j.jfineco.2021.04.029> (accessed 17 December 2026).
6. Ni, Pearson and Poteshman (Journal of Financial Economics, 2005), *Stock price clustering on option expiration dates*, <https://doi.org/10.1016/j.jfineco.2004.08.005> (accessed 17 December 2026).
7. Cboe Global Markets, *Market Metrics That Matter: Derivatives July 2026 Volume Highlights*, <https://www.cboe.com/insights/posts/market-metrics-that-matter-derivatives-july-2026-volume-highlights/> (accessed 17 December 2026).
8. Cboe Global Markets, *Volatility Insights: Much Ado About 0DTEs, Evaluating the Market Impact of SPX 0DTE Options*, <https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options/> (accessed 17 December 2026).
9. Dim, Eraker and Vilkov (SSRN working paper), *0DTEs: Trading, Gamma Risk and Volatility Propagation*, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4692190> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
