# Module 4: Relative value volatility

*Level 10: Professional volatility trading and market structure · Module 4 of 7 · US listed options · about 16 minutes*

Professionals rarely ask whether volatility is high or low in isolation. They compare it: implied versus realised, one expiry versus another, the index versus its components, and spot VIX versus its futures.

**Learning objectives.** By the end of this module you will be able to:

- Measure the variance risk premium with real VIX and SPX data
- Explain skew and term structure relative value trades
- Explain dispersion trading and implied correlation
- Describe variance swaps, volatility swaps and VIX futures curve trades

**Watch:** [Comparing volatility, not predicting it (animated explainer, 65 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Trading volatility against volatility

Relative value volatility trading compares one volatility with another: implied against realised, index against its components, one point on the curve against another. The aim is to isolate a spread that is mispriced, rather than to forecast volatility outright [1] [2].

## The variance risk premium in real data

The most persistent relative value relationship is between implied and subsequently realised volatility. We used Cboe's daily VIX and S&P 500 index histories to compare each day's VIX close with the S&P 500's realised volatility over the following 21 trading days [3] [4].

![VIX against subsequent 21-day realised S&P 500 volatility, 1990 to 2026](images/m04-vrp.png "Over 9,283 trading days from January 1990 to November 2026, VIX was above the volatility the S&P 500 went on to realise about 86% of the time, by an average of about 4.1 points.")

Over 9,283 trading days, VIX was above subsequent realised volatility on about **86%** of days, and on average by about **4.1 vol points**. That gap is the **variance risk premium**. Carr and Wu documented it rigorously using synthetic variance swap rates [5].

The other 14% of days matter. The highest 21-day realised volatility in the sample, about **96%**, came in the window starting 6 March 2020. A seller collecting four points a month can give back years of premium in one such window.

> **Key point.** Implied volatility has usually been above realised, but the shortfall is concentrated in crises. A volatility seller is paid for providing insurance against exactly those events.

## Variance swaps

A **variance swap** pays the difference between realised variance over its life and a strike agreed at the start, multiplied by a notional. It gives pure exposure to realised variance with no delta hedging.

Demeterfi, Derman, Kamal and Zou showed that a variance swap can be replicated with a static portfolio of out-of-the-money options across all strikes, each weighted in proportion to **1/K²**, plus a dynamic futures hedge [6]. The same idea underlies the VIX calculation [4].

![Bar chart of option weights in a variance swap replicating strip](images/m04-varswap.png "Each out-of-the-money option is weighted 2ΔK/K². Lower strikes get more weight, and skew makes those puts expensive, so the fair variance strike (about 21.7% in volatility terms) sits above at-the-money implied volatility (20%).")

In our illustrative skewed smile, the fair variance swap strike was about **21.7%** in volatility terms against an at-the-money implied volatility of **20%**. The difference comes from the 1/K² weighting: expensive downside puts count for more. This is why VIX is usually above at-the-money S&P 500 implied volatility.

> **Worked example.** A variance swap with vega notional US$10,000 and a strike of 20 vol has variance notional 10,000 ÷ (2 × 20) = 250 per variance point. If realised volatility is 25, the payoff to the buyer is 250 × (25² − 20²) = 250 × 225 = **US$56,250**. If realised is 15, the buyer pays 250 × (400 − 225) = **US$43,750**. The payoff is convex in volatility.

## Dispersion and correlation

The volatility of an index depends on its components' volatilities and on how correlated they are. For n equally weighted stocks each with volatility σ and average pairwise correlation ρ:

**σ²index = σ² × (ρ + (1 − ρ)/n)**

![Index volatility against average correlation for 10, 50 and 500 equal-weight stocks at 30% volatility](images/m04-dispersion.png "With every stock at 30% volatility, the index's volatility rises from near zero towards 30% as average correlation moves from 0 to 1. Correlation, not stock volatility, sets most of the index level.")

**Implied correlation** is the correlation that makes this formula match index implied volatility given component implied volatilities. Cboe publishes implied correlation indices for the S&P 500 [7].

A **dispersion trade** sells index volatility and buys component volatility. It profits if stocks move more independently than the index options imply, that is if realised correlation comes in below implied correlation. Driessen, Maenhout and Vilkov found that index options are expensive relative to individual stock options because they carry a **correlation risk premium**: correlations rise in crises, and investors pay to hedge that [8].

> **Warning.** Dispersion trades lose heavily when correlations spike, which is exactly when markets fall. They need many option legs, so costs and margin are high. This is an institutional trade; for an individual the lesson is mainly about why index options are priced richly.

## VIX futures and term structure

VIX itself is not tradable. **VIX futures** settle to a special opening quotation of VIX on their expiry date [9]. In calm markets the futures curve is usually in **contango**: longer-dated futures above spot VIX, because VIX is expected to drift back up towards its long-run mean. Long VIX futures positions then lose as futures roll down to spot.

In a crisis the curve flips into **backwardation**: spot VIX above the futures, because the market expects the spike to fade.

- **Term structure trades** sell rich parts of the curve and buy cheap parts, for example a calendar spread between the first and second month.
- **Roll yield** explains why long-volatility ETPs have lost most of their value over long periods.

> **Australian note.** The ASX publishes the S&P/ASX 200 VIX (ticker XVI), but there is no liquid futures market on it. Australian investors seeking volatility exposure usually use US-listed VIX futures or options, which bring the US account, tax and currency issues covered in the US module.

> **Try it.** Find today's VIX close and the first two VIX futures settlement prices on Cboe's website. Is the curve in contango or backwardation? Estimate how much the front future would roll down over the next week if spot VIX stayed unchanged.

## Summary

- Relative value trades compare one volatility with another rather than forecasting volatility outright.
- In Cboe data from 1990 to 2026, VIX exceeded subsequent 21-day realised volatility about 86% of the time, by about 4.1 points on average, with large reversals in crises.
- Variance swaps replicate with options weighted 1/K²; skew lifts the fair strike above at-the-money volatility.
- Index volatility depends heavily on correlation; dispersion trades sell the correlation risk premium.
- VIX futures usually sit in contango in calm markets and backwardation in crises.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew (2014)*, <https://www.amazon.com/Trading-Volatility-Correlation-Term-Structure/dp/1461108756> (accessed 17 December 2026).
2. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley, 2013)* (ISBN 978-1-118-41673-0).
3. Cboe Global Markets, *VIX and SPX daily index history (CSV downloads)*, <https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv> (accessed 17 December 2026).
4. Cboe Global Markets, *Cboe Volatility Index (VIX) Methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf> (accessed 17 December 2026).
5. Carr and Wu (Review of Financial Studies, 2009), *Variance Risk Premiums*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
6. Demeterfi, Derman, Kamal and Zou (Goldman Sachs Quantitative Strategies, 1999), *More Than You Ever Wanted to Know About Volatility Swaps*, <https://emanuelderman.com/wp-content/uploads/1999/02/gs-volatility_swaps.pdf> (accessed 17 December 2026).
7. Cboe Global Markets, *Cboe Implied Correlation Indices*, <https://ww2.cboe.com/us/indices/implied/> (accessed 17 December 2026).
8. Driessen, Maenhout and Vilkov (Journal of Finance, 2009), *The Price of Correlation Risk: Evidence from Equity Options*, <https://doi.org/10.1111/j.1540-6261.2009.01462.x> (accessed 17 December 2026).
9. Cboe Global Markets, *VIX futures (VX) contract specifications*, <https://www.cboe.com/tradable_products/vix/vix_futures/specifications> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
