# Module 4: Vega

*Level 3: The Greeks · Module 4 of 9 · US listed options · about 17 minutes*

Vega measures sensitivity to implied volatility: why longer-dated options carry far more vega than short-dated ones, how spreads cancel or concentrate vega, and why term-structure-weighted vega stops calendar traders getting blindsided when front-month IV moves more than back-month IV.

**Learning objectives.** By the end of this module you will be able to:

- Calculate option P&L from a change in implied volatility using vega
- Explain why vega peaks at the money and grows with the square root of time to expiry
- Analyse net vega in vertical spreads, straddles, calendars and diagonals
- Compute term-structure-weighted vega and explain why front-month IV moves more than back-month IV

**Watch:** [Vega across strikes and expiries (animated explainer, 73 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## What vega measures

**Vega** is the change in an option's value for a one-percentage-point (1 vol point) rise in implied volatility, for instance from 25% to 26% [1]. (Vega is not actually a Greek letter, though it sits with the Greeks and is often written as ν.) Under Black-Scholes-Merton, **vega = S·e^(−qT)·N′(d1)·√T ÷ 100**. Because the formula does not depend on whether the option is a call or a put, a call and a put at the same strike and expiry have identical vega [2].

Long options always have **positive vega** (higher IV helps the holder); short options always have **negative vega** (higher IV hurts the writer). Shares have zero vega.

> **Worked example.** The reference XYZ 100 call (stock 100, 60 days, IV 25%, r = 4%, illustrative) has vega **0.161** per share, or **US$16.07 per contract**. If IV jumps from 25% to 30% (+5 vol points) with the stock unchanged, vega estimates a gain of 5 × 0.161 = US$0.80 per share (US$80 per contract). Full revaluation gives 5.17 − 4.36 = US$0.803, almost identical because at-the-money options are nearly linear in volatility.

## Why longer-dated options carry more vega

Gamma and theta concentrate in short-dated options. **Vega does the opposite**: at the money it grows roughly with **√T**, the square root of time to expiry [3].

![Vega peaks at the money and grows with time](images/m04-vega-curves.png "Vega of XYZ 100 options across share prices for four expiries. Vega peaks near the strike for every expiry, and the 365-day curve towers over the 7-day curve.")

![ATM vega scales roughly with the square root of time](images/m04-vega-by-time.png "At-the-money vega of an XYZ 100 option from 1 to 365 days. A one-year option carries more than three times the vega of a 30-day option and nearly seven times that of a 7-day option.")

| Days to expiry | ATM vega (US$/share) | Per contract (US$ per +1 vol pt) |
|---|---|---|
| 7 | 0.055 | US$5.52 |
| 30 | 0.114 | US$11.40 |
| 60 | 0.161 | US$16.07 |
| 90 | 0.196 | US$19.61 |
| 180 | 0.275 | US$27.46 |
| 365 | 0.383 | US$38.31 |

The intuition is straightforward: volatility is a rate of movement per year. Raising that rate by one point changes the range of possible ending prices far more over a whole year than over a single week. That is why 0DTE options are almost pure gamma-theta trades with tiny vega, whereas LEAPS (options expiring more than a year out) are heavily exposed to shifts in long-term implied volatility.

## Vega in spreads, calendars and diagonals

Combining legs changes a position's vega dramatically:

![Net vega in vertical and calendar spreads](images/m04-spread-vega.png "Left: a 60-day XYZ 100/105 bull call spread has almost zero vega around the midpoint, slightly positive below 100 and slightly negative above 105. Right: a long 100-strike calendar spread (short 30 days, long 90 days) has positive raw vega peaking at the strike.")

- **Vertical spreads.** Buying the 60-day 100 call (vega 0.161) and selling the 105 call (vega 0.158) leaves net vega of just +0.003 per share (US$0.30 per contract) with the stock at 100. Vertical spreads are largely insulated from parallel IV shifts, though net vega flips sign as the stock moves from the long strike to the short strike.
- **Straddles and strangles.** Buying both a call and a put doubles vega; selling them doubles negative vega. A short 60-day XYZ 100 straddle has −US$32.13 of vega per straddle.
- **Calendar spreads.** Selling a 30-day 100 call (vega −0.114) and buying a 90-day 100 call (vega +0.196) gives **+US$8.21** of raw net vega per contract. Traders therefore call long calendars "long vega" trades.
- **Diagonal spreads.** A diagonal combines different strikes and different expiries (for example, long a 90-day 95 call and short a 30-day 105 call). Its net vega is usually positive like a calendar, but skewed towards the back-month strike.

## Term-structure-weighted vega

Raw vega has a serious blind spot when a position spans more than one expiry: it adds a 30-day vega dollar and a 90-day vega dollar as if both implied volatilities move by the same number of points. In real markets they do not [3][4].

Short-dated implied volatility reacts far more violently to news and sell-offs than long-dated implied volatility, because a one-week shock is averaged over 30 days in a front-month option and over 180 days in a six-month option. You can see this in Cboe's own volatility indices from January 2016 to December 2026 [5]: the daily standard deviation of changes was **3.12 vol points** for VIX9D (9-day), **1.97** for VIX (30-day), and **1.32** for VIX3M (3-month).

![Front-month IV moves more: raw versus weighted vega](images/m04-weighted-vega.png "Left: standard deviation of daily vol-point changes in VIX9D, VIX and VIX3M from 2016 to 2026 (Cboe data). Right: a 30d/90d XYZ 100 calendar looks +US$8.21 long on raw vega, but is essentially flat (−US$0.08) once weighted by √(30 ÷ DTE).")

To compare vega across expiries on an equal footing, traders compute **term-structure-weighted vega**, usually anchored to a 30-day reference expiry [4]:

**Weighted vega = raw vega × √(30 ÷ DTE)**

| Leg | DTE | Raw vega (US$) | Weight √(30 ÷ DTE) | Weighted vega (US$) |
|---|---|---|---|---|
| Short 30-day 100 call | 30 | −11.40 | 1.000 | −11.40 |
| Long 90-day 100 call | 90 | +19.61 | 0.577 | +11.32 |
| **Net calendar** | — | **+8.21** | — | **−0.08** |

> **Worked example.** Suppose volatility spikes in a realistic term-structure pattern: 30-day IV rises +5 vol points (to 30%) while 90-day IV rises only +2.5 vol points (to 27.5%). Despite its +US$8.21 raw vega, the calendar actually **loses about US$8 per contract** (the short 30-day call loses US$57 while the long 90-day call gains only US$49). Under a flat +3-point parallel move, it would gain US$25. Weighted vega warned you in advance that the spread had almost no true net exposure to a typical volatility shock.

The √(30 ÷ DTE) formula is a rule of thumb rather than a law of nature—earnings events create sharp kinks in front-month IV that move far more than any smooth rule predicts—but weighting vega by expiry is essential whenever you run calendars, diagonals or a book with mixed tenors [3].

> **Try it.** Open the [Greeks explorer](../tools/greeks-explorer.html), select **vega**, and chart it against days to expiry and against share price.

## Summary

- Vega is the change in option value per +1 vol point in IV; calls and puts at the same strike and expiry have identical vega.
- At the money, vega grows roughly with √T, so LEAPS carry heavy vega while 0DTE options carry very little.
- Vertical spreads largely cancel vega; straddles double it; long calendars are long raw vega.
- Front-month IV moves more than back-month IV, as real VIX9D, VIX and VIX3M data confirm.
- Weight vega by √(30 ÷ DTE) when comparing or hedging positions across different expiries.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer (vega by time and vol)](../tools/greeks-explorer.html)

## Sources

1. Options Industry Council, *Volatility and the Greeks*, <https://www.optionseducation.org/advancedconcepts/volatility-the-greeks> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
3. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
4. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)* (ISBN 978-1-118-41673-0).
5. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX9D, VIX3M, VIX6M)*, <https://www.cboe.com/tradable-products/vix/vix-historical-data/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
