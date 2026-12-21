# Module 7: Integrating technical analysis with volatility

*Level 10: Professional volatility trading and market structure · Module 7 of 7 · US listed options · about 16 minutes*

Price structure tells you where; volatility tells you how far and how expensive. Combining support, resistance and trend with volatility regimes gives better strike and expiry choices than either alone.

**Learning objectives.** By the end of this module you will be able to:

- Use support, resistance and trend structure to choose strikes and expiries
- Build a realised volatility cone and compute IV rank and IV percentile
- Use ATR and expected move to size distances to strikes
- Combine regime filters with price-pattern signals in a written rule

**Watch:** [Where, how far and how expensive (animated explainer, 62 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Two questions, two toolkits

Technical analysis and volatility analysis answer different questions.

- **Technical analysis** answers **where**: where support, resistance and the trend sit.
- **Volatility analysis** answers **how far** and **how expensive**: how far price is likely to travel, and whether options are cheap or dear.

Combining them turns a chart view into an options trade plan with a strike, an expiry and a structure chosen for the volatility regime [1].

## The expected move

The one-standard-deviation expected move over a period is:

**Expected move = S × σ × √(days ÷ 365)**

where S is the price and σ the implied volatility. It is the move the options market is pricing, under a normal approximation, roughly 68% of the time.

> **Worked example.** XYZ at $100 with 30-day implied volatility of 22%: 100 × 0.22 × √(30 ÷ 365) = **$6.31**. The one-standard-deviation range is about $93.69 to $106.31.

![Price chart with expected-move cone and hypothetical support and resistance](images/m07-expected-move.png "The 30-day one-standard-deviation band reaches $93.69. Hypothetical support at $92 sits below it, so a put sold under support has both a structural and a statistical cushion.")

**Combining the two.** Here hypothetical support sits at **$92**, below the lower edge of the expected move at **$93.69**. A short put struck at or below $92 has:

- a **statistical cushion**: it is more than one standard deviation away;
- a **structural cushion**: buyers have previously defended that level.

If support instead sat at $96, inside the expected move, the market would be pricing a meaningful chance of testing it, and the trade would need more premium or a different structure.

## The volatility cone

Burghardt and Lane introduced the **volatility cone**: the range of historical realised volatility at each horizon [2]. It tells you whether today's implied volatility is high or low compared with what the underlying has actually delivered.

![S&P 500 realised volatility cone for horizons from 10 to 252 trading days](images/m07-vol-cone.png "Since 1990, S&P 500 21-day realised volatility had a median of about 13% and a 90th percentile of about 25%. VIX at 23.77 on 16 December 2026 sat near the top of that range.")

Using Cboe SPX data from 1990, the 21-day realised volatility had a median of about **13%** and a 90th percentile of about **25%** [3]. Short horizons have much wider ranges than long ones, which gives the cone its shape.

On 16 December 2026, VIX closed at **23.77**, near the 90th percentile of 21-day realised volatility, and the latest 21-day realised volatility was about **27.3%**. By the cone, options were expensive relative to typical history, but recent realised volatility was even higher. Both comparisons matter.

## IV rank and IV percentile

Two measures place today's implied volatility within its recent range.

- **IV rank** = (current − 1-year low) ÷ (1-year high − 1-year low).
- **IV percentile** = the share of days in the past year when implied volatility was below today's level.

![VIX over the year to 16 December 2026 with IV rank and percentile](images/m07-iv-rank.png "VIX at 23.77 had an IV rank of about 46%, within a one-year range of 13.47 to 35.89, but an IV percentile of about 87%. One spike compresses the rank; the percentile shows today's level is high for most of the year.")

On 16 December 2026, VIX had a one-year range of 13.47 to 35.89, giving an IV rank of about **46%**. Its IV percentile was about **87%**: VIX had been lower than today on 87% of days in the past year. One short spike to 35.89 compressed the rank. Use both, and look at the chart.

> **Key point.** IV rank is sensitive to a single extreme day. IV percentile is more robust. Neither tells you whether implied volatility is high relative to the realised volatility it must cover; the cone does that.

## Building a regime filter

A simple framework combines trend with volatility level:

| | IV percentile high | IV percentile low |
|---|---|---|
| **Uptrend** | Sell puts or put spreads below support | Buy calls or call spreads |
| **Downtrend** | Sell call spreads above resistance; or buy put spreads, accepting higher cost | Buy puts or put spreads |
| **Range** | Iron condors with short strikes outside the expected move and beyond structure | Calendars or stay flat |

Define the trend with a rule you already use, such as price above a rising 50-day moving average, or Wilder's ADX above 25 for trend strength [4]. Define the volatility level with IV percentile or the cone.

> **Warning.** "Sell premium when IV is high" is not a complete rule. Implied volatility is often high because realised volatility is high. Selling options in a falling market with realised volatility above implied loses money, as Module 2's identity shows.

## From setup to trade plan

1. **Chart:** mark trend, support and resistance.
2. **Expected move:** compute the one-standard-deviation range for your intended expiry.
3. **Volatility level:** check IV percentile and the cone.
4. **Structure:** choose from the regime table; place strikes beyond both structure and the expected move where possible.
5. **Size and exit:** set maximum loss, profit target and adjustment triggers before entry.
6. **Journal:** record the setup, the volatility readings and the result. The capstone's journal template has fields for each.

> **Australian note.** ASX options cover a limited set of stocks and the S&P/ASX 200 (XJO). For ASX stocks without liquid options, the expected-move and cone techniques still help set stop distances and position sizes for share trades.

> **Try it.** Use the expected-move and IV rank calculator in this level's tools. Enter a stock you follow, its implied volatility and its one-year high and low. Mark the expected move on your chart and compare it with your nearest support level.

## Summary

- Technical analysis answers where; volatility answers how far and how expensive.
- Expected move = S × σ × √(days/365); for XYZ at $100 and 22% that is $6.31 over 30 days.
- The volatility cone shows realised volatility ranges by horizon; S&P 500 21-day median since 1990 is about 13%.
- On 16 December 2026 VIX was 23.77: IV rank about 46%, IV percentile about 87%.
- Combine trend and volatility level in written rules, then journal every trade.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Expected move and IV rank calculator](../tools/expected-move-ivrank.html)

## Sources

1. Euan Sinclair, *Positional Option Trading (Wiley, 2020)*, <https://www.wiley.com/en-us/Positional+Option+Trading%3A+An+Advanced+Guide-p-9781119583516> (accessed 17 December 2026).
2. Burghardt and Lane (Journal of Portfolio Management, 1990), *How to tell if options are cheap*, <https://doi.org/10.3905/jpm.1990.409259> (accessed 17 December 2026).
3. Cboe Global Markets, *VIX and SPX daily index history (CSV downloads)*, <https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv> (accessed 17 December 2026).
4. J. Welles Wilder Jr., *New Concepts in Technical Trading Systems (Trend Research, 1978), average true range*, <https://www.worldcat.org/search?q=New+Concepts+in+Technical+Trading+Systems> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
