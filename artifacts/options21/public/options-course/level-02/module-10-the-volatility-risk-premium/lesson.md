# Module 10: The volatility risk premium

*Level 2: Pricing and volatility · Module 10 of 11 · US listed options · about 16 minutes*

Implied versus subsequently realised volatility, measured with ten years of real VIX and SPY data: why option sellers are paid on average, and the tail cost that pays for it.

**Learning objectives.** By the end of this module you will be able to:

- Define the volatility risk premium and measure it with VIX and SPY data
- Explain why the premium exists and persists
- Describe the fat-tailed distribution of short-volatility returns
- Distinguish comparisons with trailing and subsequent realised volatility

**Watch:** [Why option sellers get paid (animated explainer, 61 seconds, MP4)](media/m10-animation.mp4) · [narration script](narration.md)

## Implied volatility is usually higher than what follows

Implied volatility is the market's price for future movement. **Realised volatility** is the movement that actually happens. Compare the two over many years and a pattern appears: implied volatility has usually been **higher** than the volatility subsequently realised. The gap is the **volatility risk premium (VRP)**, and it is one of the most studied facts in options research [1][2].

## Measuring it with real data

Take the VIX on each day as the market's 30-day implied volatility for the S&P 500, and compare it with the volatility SPY actually delivered over the next 21 trading days (about 30 calendar days), measured close to close and annualised [3][4].

> **Worked example (historical data).** Across 2,734 trading days from January 2016 to November 2026:
>
> - The VIX exceeded subsequent 21-day realised volatility on **83.1%** of days.
> - The average gap (VIX minus realised) was **3.71 vol points**, and the median gap **4.70 points**.
> - The worst gap was **−60.65 points**, on 19 February 2020: the VIX was low just before the COVID crash, and the following month's realised volatility exploded.

![VIX versus subsequent realised volatility](images/m10-vrp.png "VIX (gold) against the volatility SPY actually realised over the following 21 trading days (teal), 2016 to 2026 (historical data). Most of the time the gold line sits above the teal; occasionally realised volatility explodes above it.")

The comparison is approximate: the VIX measures S&P 500 index variance from SPX options, while realised volatility here comes from SPY's closes, and the VIX is a variance-based measure that includes the skew, so it tends to sit above at-the-money IV. The broad conclusion matches the academic work, which finds a large negative market variance risk premium using careful methods [1].

## Why option sellers are paid on average

If implied volatility usually exceeds realised, then on average, selling options and hedging the direction should earn money, and buying options should lose a little. Why would such a premium persist?

- **Insurance demand.** Investors with large share portfolios buy index puts for protection and are willing to overpay, as with any insurance.
- **Crash aversion.** Volatility spikes happen when everything else is falling. A position that loses exactly when your portfolio and job are at risk must offer a higher average return to attract sellers [2].
- **Limited risk capital.** Market makers who sell options need capital to survive spikes, and they charge for it.

Bakshi and Kapadia showed that delta-hedged long option positions on the S&P 500 lose money on average, which is direct evidence that volatility itself carries a negative risk premium for buyers [2].

## The tail cost

The average hides the shape. The distribution of the VRP is not symmetric: it is a long run of small gains for sellers punctuated by rare, very large losses.

![Distribution of the volatility risk premium](images/m10-vrp-hist.png "Distribution of VIX minus subsequent 21-day SPY realised volatility, 2016 to 2026 (historical data). Most days show a premium of a few points; the left tail reaches −60 points.")

That shape is the whole story of short-volatility strategies. A seller earns the premium on four days out of five, and then a single episode, such as February to March 2020, can wipe out years of gains. In Levels 6 and 8 you will see this pattern in strategy results such as Cboe's put-writing benchmarks, and in Level 9 you will size positions so that the tail cannot end your trading [5].

> **Warning.** "Options sellers win most of the time" is true and dangerous. The premium is compensation for crash risk, not free money. Without position sizing and defined risk, the tail event eventually arrives.

## When the premium turns negative

The VRP is not always positive in real time. After a sudden shock, realised volatility can run **above** implied volatility for weeks. On 16 December 2026 SPY's trailing 30-day realised volatility was **28.4%** while the VIX stood at **23.77**: the market was pricing *less* movement than it had just experienced. That is typical after a sharp sell-off, when traders expect the storm to pass. Whether it does is exactly the bet an option seller makes at such times.

![Implied versus trailing realised, last 12 months](images/m10-current.png "VIX against SPY's trailing 30-day realised volatility over the 12 months to 16 December 2026 (historical data). The shaded red areas mark periods when realised volatility exceeded the VIX.")

Note the difference between the two comparisons in this module. The first chart compares implied volatility with **subsequent** realised volatility, which is what decides whether an option was cheap or expensive. This chart compares it with **trailing** realised volatility, which is all you can see on the day you trade.

> **Key point.** The practical question is always: is today's implied volatility higher or lower than the volatility I expect over the option's life? Trailing realised volatility, the volatility cone, the term structure and the event calendar all feed that judgement.

> **Try it.** In the implied volatility and expected move calculator, paste 31 recent closes for a stock you follow, compute 30-day realised volatility, and compare it with the at-the-money IV your broker shows. That comparison is the Level 2 assessment's volatility study.

## Summary

- The volatility risk premium is the tendency for implied volatility to exceed subsequently realised volatility.
- From 2016 to 2026, the VIX exceeded SPY's next-21-day realised volatility on 83% of days, by 3.7 points on average.
- Sellers are paid because volatility spikes coincide with market crashes; buyers pay for insurance.
- The premium's distribution has a fat left tail: frequent small gains, rare large losses.
- Compare IV with your forecast of future volatility, not just with trailing realised volatility.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m10-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Implied volatility and expected move calculator](../tools/iv-expected-move.html)

## Sources

1. Peter Carr and Liuren Wu, *Variance Risk Premiums, Review of Financial Studies 22(3), 2009, pp. 1311-1341*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
2. Gurdip Bakshi and Nikunj Kapadia, *Delta-Hedged Gains and the Negative Market Volatility Risk Premium, Review of Financial Studies 16(2), 2003, pp. 527-566*, <https://doi.org/10.1093/rfs/hhg002> (accessed 17 December 2026).
3. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y files)*, <https://www.cboe.com/tradable_products/vix/vix_historical_data/> (accessed 17 December 2026).
4. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for the realised volatility examples)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
5. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)*, <https://www.wiley.com/en-us/shop/general-finance-investments/volatility-trading-website-2nd-edition-p-9781118347133> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
