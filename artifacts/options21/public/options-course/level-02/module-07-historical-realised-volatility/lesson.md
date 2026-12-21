# Module 7: Historical (realised) volatility

*Level 2: Pricing and volatility · Module 7 of 11 · US listed options · about 16 minutes*

How to measure the volatility a stock actually delivered: close-to-close, Parkinson, Garman-Klass and Yang-Zhang estimators, annualisation, and volatility cones, worked on real SPY data.

**Learning objectives.** By the end of this module you will be able to:

- Calculate and annualise close-to-close realised volatility
- Compare the Parkinson, Garman-Klass and Yang-Zhang estimators and their blind spots
- Choose a lookback window to match an option's life
- Read a volatility cone and place current volatility in context

**Watch:** [Measuring realised volatility (animated explainer, 62 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Measuring what a stock actually did

**Historical** or **realised volatility** measures how much a price has actually moved over a past window. It is the yardstick for judging implied volatility: if options imply 24% but the stock has been moving at 15%, the options are pricing in more movement than recent history shows, and the question becomes whether that is justified. This module covers the four standard estimators, how to annualise them, and volatility cones.

## Close-to-close volatility

The classic estimator uses daily closing prices only [1]:

1. Compute daily log returns: rₜ = ln(Pₜ ÷ Pₜ₋₁).
2. Take their sample standard deviation over the window (for example the last 20 or 30 trading days).
3. **Annualise** by multiplying by √252, the approximate number of trading days in a US year.

> **Worked example.** Over the 21 trading days to 16 December 2026, SPY's daily log returns had a standard deviation of **1.71%**. Annualised: 1.71% × √252 = **27.2%** [2]. Using the last 30 returns instead gives **28.4%**. Both are historical figures from adjusted daily bars.

Why √252? Volatility scales with the square root of time when returns are independent, so a daily standard deviation becomes an annual one by multiplying by the square root of the number of periods. A one-day move of 1% corresponds to about 16% annualised, a handy rule: **annual vol ÷ 16 ≈ daily move**. Implied volatilities are usually quoted on the same annual basis, so the two can be compared directly.

## Range-based estimators

Closing prices throw away information. A day that swings 3% intraday and closes unchanged shows zero close-to-close movement. **Range estimators** use the high, low and open as well, which makes them statistically more efficient: they need fewer days for the same accuracy [3][4][5].

| Estimator | Uses | Strength | Weakness |
|---|---|---|---|
| Close-to-close | Closes | Simple; matches how options settle | Noisy; ignores intraday range |
| Parkinson (1980) | High, low | About five times more efficient than close-to-close | Ignores overnight gaps and drift |
| Garman-Klass (1980) | Open, high, low, close | More efficient again | Still ignores overnight gaps |
| Yang-Zhang (2000) | Prior close, open, high, low, close | Handles overnight gaps and drift | More complex |

The formulas, each averaged over the window and multiplied by 252 before taking the square root:

- **Parkinson:** σ² = [ln(H/L)]² ÷ (4·ln 2)
- **Garman-Klass:** σ² = 0.5·[ln(H/L)]² − (2·ln 2 − 1)·[ln(C/O)]²
- **Yang-Zhang:** σ² = σ²(overnight) + k·σ²(open-to-close) + (1 − k)·σ²(Rogers-Satchell), with k = 0.34 ÷ (1.34 + (n + 1)/(n − 1))

> **Worked example.** For SPY over the 30 trading days to 16 December 2026: close-to-close **28.4%**, Parkinson **19.2%**, Garman-Klass **17.7%**, Yang-Zhang **25.8%**. The two pure range estimators are much lower because a large part of SPY's recent movement happened **overnight**, in gaps between one day's close and the next day's open, which they cannot see. Yang-Zhang adds the overnight component back and lands close to the close-to-close figure.

![Four volatility estimators for SPY](images/m07-estimators.png "30-day realised volatility of SPY by four estimators, 2024 to 16 December 2026 (adjusted daily bars, historical data). The estimators agree on the big picture but diverge when overnight gaps dominate.")

> **Key point.** No estimator is "right". Choose one, use it consistently, and remember that close-to-close is what an option holder actually experiences at expiry, while overnight gaps are exactly the risk that range estimators miss.

## Choosing a lookback

Short windows (10 to 20 days) react quickly but are noisy; long windows (60 to 252 days) are stable but slow. A sensible habit is to match the window to the option: compare a 30-day option's IV with 20 to 30 day realised volatility, and a six-month option's IV with longer windows.

## Volatility cones

A single realised-volatility number has no context. Is 28% high for SPY? A **volatility cone** answers that by showing, for each lookback length, the historical range of realised volatility: minimum, 25th percentile, median, 75th percentile and maximum [6][7].

![SPY volatility cone](images/m07-vol-cone.png "SPY close-to-close realised volatility by lookback window, January 2016 to 16 December 2026 (historical data). Bands show the min-max and 25th-75th percentile ranges, the line is the median, and gold dots mark the readings on 16 December 2026.")

Read the cone from left to right:

- The cone is **wide at short lookbacks** and **narrow at long ones**: short-window volatility swings from below 4% to over 80%, while one-year volatility stays between about 7% and 33%. Over long periods volatility **mean-reverts**.
- On 16 December 2026, SPY's 30-day realised volatility of **28.4%** sat at the **95th percentile** of all 30-day readings since 2016, far above the median of 12.4%. The 252-day reading of **15.5%** was close to its median of 14.9%.

That combination, short-term volatility far above long-term, is typical after a sharp sell-off. History says short-window volatility tends to fall back towards the median, but it says nothing about when.

> **Warning.** Realised volatility is backward-looking. An earnings report, Fed meeting or index event inside the option's life can make the next month nothing like the last. Always check the calendar before comparing realised and implied volatility.

> **Try it.** The implied volatility and expected move calculator has a realised-volatility panel: paste a column of closing prices (for example from your broker) and it returns close-to-close volatility for your chosen window, ready to compare with IV.

## Summary

- Realised volatility is the annualised standard deviation of past log returns; multiply daily volatility by √252.
- Range estimators (Parkinson, Garman-Klass) are more efficient but miss overnight gaps; Yang-Zhang includes them.
- Match the lookback to the option's life when comparing realised and implied volatility.
- Volatility cones show whether current realised volatility is high or low for each lookback; volatility mean-reverts over long horizons.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Realised volatility calculator (in the IV and expected move tool)](../tools/iv-expected-move.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
2. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for the realised volatility examples)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
3. Michael Parkinson, *The Extreme Value Method for Estimating the Variance of the Rate of Return, Journal of Business 53(1), 1980*, <https://www.jstor.org/stable/2352357> (accessed 17 December 2026).
4. Mark B. Garman and Michael J. Klass, *On the Estimation of Security Price Volatilities from Historical Data, Journal of Business 53(1), 1980*, <https://doi.org/10.1086/296072> (accessed 17 December 2026).
5. Dennis Yang and Qiang Zhang, *Drift-Independent Volatility Estimation Based on High, Low, Open, and Close Prices, Journal of Business 73(3), 2000*, <https://doi.org/10.1086/209650> (accessed 17 December 2026).
6. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
7. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)*, <https://www.wiley.com/en-us/shop/general-finance-investments/volatility-trading-website-2nd-edition-p-9781118347133> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
