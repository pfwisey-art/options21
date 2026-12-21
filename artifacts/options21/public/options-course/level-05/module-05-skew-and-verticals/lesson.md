# Module 5: Skew and verticals

*Level 5: Vertical and directional spreads · Module 5 of 8 · US listed options · about 18 minutes*

Why US equity and index options carry a volatility skew, why put credit spreads therefore collect rich premium and call credit spreads collect little, and what that premium is really paying for.

**Learning objectives.** By the end of this module you will be able to:

- Describe the shape of the equity volatility skew and two explanations for it
- Quantify how skew changes the credit of put and call credit spreads
- Explain why a richer credit does not by itself mean a better trade
- Use skew to choose between put and call versions of a vertical

**Watch:** [Skew and the rich put spread (animated explainer, 82 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## One volatility is not enough

Black-Scholes assumes that every option on the same stock and expiry shares one volatility. Real US equity and index option markets do not behave that way. Plot implied volatility against strike and you see a **volatility skew**: lower strikes carry higher implied volatility than higher strikes. Rubinstein (1994) documented that the S&P 500 index option smile turned into a pronounced skew after the October 1987 crash and stayed that way [1].

![The equity volatility skew](images/m05-skew-curve.png "Illustrative skews for a single stock (teal, the Level 5 teaching XYZ) and a steeper index-style curve (gold), against the flat 25% that Black-Scholes assumes. Out-of-the-money puts trade at higher implied volatility than out-of-the-money calls.")

For the Level 5 teaching stock XYZ (US$100, 45 days, 25% at the money) the implied volatilities by strike are:

| Strike | 85 | 90 | 95 | 100 | 105 | 110 | 115 |
|---|---|---|---|---|---|---|---|
| XYZ (stock-style skew) | 32.7% | 29.5% | 27.0% | 25.0% | 23.5% | 22.5% | 21.8% |
| Index-style skew | 36.4% | 31.9% | 28.1% | 25.0% | 22.4% | 20.3% | 18.6% |

Cboe publishes the **SKEW Index**, which measures the risk-neutral skewness of 30-day S&P 500 returns implied by SPX options. It is defined as 100 − 10 × S, where S is that skewness, so a higher SKEW means the market is pricing a fatter left tail; between 1990 and 2010 it ranged from 101 to 147 [2][3].

## Why the skew exists

Two explanations reinforce each other.

**Demand for protection.** Investors buy index puts to hedge portfolios, so market makers end up net short puts and charge more to carry that crash risk. Bollen and Whaley (2004) showed that changes in the shape of the implied volatility function are driven by net buying pressure, and that for S&P 500 options the demand for index puts dominates [4]. Garleanu, Pedersen and Poteshman (2009) model how end-user demand raises option prices when dealers cannot hedge perfectly, and find that it helps explain the expensiveness and skew of index options [5].

**Return behaviour.** Equity markets tend to fall faster than they rise, and volatility tends to rise when prices fall. A distribution with a fat left tail and negative skewness is exactly what a downward-sloping skew prices. Bakshi, Kapadia and Madan (2003) link the skew to the risk-neutral skewness of returns and show that index option skews are much steeper than those of individual stocks [6].

![Why put skew exists](images/m05-why-skew.png "Demand for protective puts leaves dealers short puts and charging for crash risk (top row); crash-prone returns and the tendency of volatility to rise in sell-offs (bottom row) push in the same direction. Both raise implied volatility on low strikes.")

## Where the premium sits: the put wings

Compare the market price of each XYZ option with its value under a **20% realised-volatility forecast** (a lognormal with no skew, the kind of forecast you might build from historical volatility):

| Option | Market price (skewed IV) | Value if XYZ moves at 20% | Market / forecast |
|---|---|---|---|
| 100 put | 3.25 | 2.56 | 1.3× |
| 95 put | 1.57 | 0.82 | 1.9× |
| 90 put | 0.72 | 0.17 | 4.3× |
| 110 call | 0.52 | 0.34 | 1.5× |
| 115 call | 0.13 | 0.08 | 1.6× |

The markup is largest on the out-of-the-money puts, which is where demand for protection is concentrated. That is the sense in which **equity put premium is "rich"**: if the realised outcome resembles your forecast, put sellers are paid well for it. Coval and Shumway (2001) found that buying index puts produced strongly negative average returns, consistent with that premium [7].

## What skew does to a vertical

A vertical sells one strike and buys another, so it captures the **difference** in richness between them. Two effects follow.

**At fixed strikes, a put credit spread collects slightly less than a flat model suggests,** because the wing you buy is even richer than the strike you sell. The 95/90 bull put spread collects 0.85 with the skew against 0.94 under a flat 25%. Call credit spreads lose credit for the opposite reason: the strike you sell has lower IV than at the money, so the 110/115 bear call spread collects 0.39 against 0.47.

![Which leg is rich](images/m05-legs-on-skew.png "In the 95/90 bull put spread you sell the 95 put at 27.0% IV and buy the 90 put at 29.5%. In the 105/110 bear call spread you sell the 105 call at 23.5% and buy the 110 call at 22.5%.")

**Against your own forecast, the spread is still priced above fair value,** because both put legs carry the volatility premium. Under the 20% forecast:

| Spread (XYZ) | Market credit | Value at 20% forecast | Markup |
|---|---|---|---|
| Bull put 95/90 | 0.85 | 0.65 | 1.3× |
| Bull put 100/90 | 2.53 | 2.39 | 1.1× |
| Bear call 105/110 | 1.07 | 0.82 | 1.3× |
| Bear call 110/115 | 0.39 | 0.26 | 1.5× |

![Credit versus your fair value](images/m05-credits.png "Each credit spread's market credit (gold) against its value if XYZ moves at 20% volatility (teal). All are priced above the forecast value; the percentage markup grows further out of the money, but the dollar amounts on the call side are small.")

> **Key point.** "Rich" premium is not free money. The market charges more for out-of-the-money puts because it assigns more probability to a sharp fall. If that fall arrives, a put credit spread loses its full width. The extra credit is payment for carrying tail risk.

## Using the skew in practice

- **Selling the rich side.** If you are neutral to bullish and believe implied volatility exceeds what will be realised, put credit spreads let you sell the expensive put side while capping the tail with the long wing. A short put alone captures more of the premium (1.9× on the 95 put) but with far larger tail risk.
- **Buying the cheap side.** Bullish debit spreads with calls buy relatively low upside volatility. The Module 1 bull call spread 100/110 pays 25.0% IV for the long call and receives 22.5% for the short call.
- **Bearish trades.** A bear put spread buys the richer higher strike and sells an even richer lower strike, so the skew partly finances it: the 100/90 bear put spread costs 2.53 with the skew against 2.84 at a flat 25% (the same strikes as the 100/90 bull put spread, reversed).
- **Index versus single stock.** Index skews are steeper than single-stock skews [6], so these effects are stronger in SPX, XSP and SPY options than in most individual stocks. Single stocks can even show a smile or a call skew around takeover speculation or meme-stock rallies.
- **Skew moves.** Skew typically steepens when markets sell off and demand for protection jumps. A put credit spread can lose money from a steepening skew even before the short strike is reached.

> **Warning.** Size every put credit spread for a gap. US markets can open well below the previous close after weekend news, and an Australian trader asleep during the US session cannot react. Assume the full width can be lost and size so that this loss is acceptable.

> **Try it.** In the Vertical spread analyser, set the skew slope to zero, price the 95/90 bull put spread, then restore the skew and compare credits. Then set your forecast volatility to 20% and compare the expected value.

## Summary

- US equity and index options show a downward-sloping volatility skew: lower strikes carry higher implied volatility, steepest in index options [1][6].
- Demand for protective puts (net buying pressure) and crash-prone returns both create the skew [4][5].
- The volatility premium is concentrated in out-of-the-money puts, which is why put sellers are said to collect rich premium; index put buyers have historically earned negative average returns [7].
- At fixed strikes, skew slightly reduces the credit of both put and call credit spreads, but against a lower realised-volatility forecast every credit spread is still priced above fair value.
- Rich premium is payment for tail risk: size put credit spreads for a gap that takes the full width.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Vertical spread analyser](../tools/vertical-spread-analyser.html)

## Sources

1. Rubinstein, M., *Implied Binomial Trees, Journal of Finance 49(3), 1994*, <https://doi.org/10.1111/j.1540-6261.1994.tb00079.x> (accessed 17 December 2026).
2. Cboe Global Markets, *The Cboe SKEW Index (white paper)*, <https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf> (accessed 17 December 2026).
3. Cboe Global Markets, *SKEW Index dashboard*, <https://www.cboe.com/us/indices/dashboard/SKEW/> (accessed 17 December 2026).
4. Bollen, N. and Whaley, R., *Does Net Buying Pressure Affect the Shape of Implied Volatility Functions? Journal of Finance 59(2), 2004*, <https://doi.org/10.1111/j.1540-6261.2004.00647.x> (accessed 17 December 2026).
5. Garleanu, N., Pedersen, L. H. and Poteshman, A., *Demand-Based Option Pricing, Review of Financial Studies 22(10), 2009*, <https://doi.org/10.1093/rfs/hhp005> (accessed 17 December 2026).
6. Bakshi, G., Kapadia, N. and Madan, D., *Stock Return Characteristics, Skew Laws, and the Differential Pricing of Individual Equity Options, Review of Financial Studies 16(1), 2003*, <https://doi.org/10.1093/rfs/16.1.0101> (accessed 17 December 2026).
7. Coval, J. and Shumway, T., *Expected Option Returns, Journal of Finance 56(3), 2001*, <https://doi.org/10.1111/0022-1082.00352> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
