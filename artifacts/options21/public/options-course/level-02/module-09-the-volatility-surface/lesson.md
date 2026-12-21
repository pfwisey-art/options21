# Module 9: The volatility surface

*Level 2: Pricing and volatility · Module 9 of 11 · US listed options · about 17 minutes*

Skew across strikes and term structure across expiries: equity put skew, commodity call skew and FX smiles; contango, backwardation and event kinks; and sticky-strike versus sticky-delta behaviour.

**Learning objectives.** By the end of this module you will be able to:

- Describe the volatility surface and its two cross-sections
- Explain equity put skew, commodity call skew and the FX smile
- Read term structure in contango and backwardation, and price an earnings kink
- Contrast sticky-strike and sticky-delta behaviour as the underlying moves

**Watch:** [Reading the volatility surface (animated explainer, 65 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## One number per option, a surface per underlying

If Black-Scholes were literally true, every option on the same stock would show the same implied volatility. In practice IV differs by **strike** and by **expiry**. Plot IV against both and you get the **volatility surface**. Its two cross-sections have their own names: the **skew** (or smile) across strikes for one expiry, and the **term structure** across expiries for one moneyness [1][2]. Reading the surface is how professionals see what the market fears.

![An illustrative equity index volatility surface](images/m09-surface.png "Illustrative volatility surface for an equity index: implied volatility by moneyness (strike as a percentage of the forward) and days to expiry. Low strikes (downside puts) carry higher IV, and the skew is steepest in short-dated options. Illustrative, not market data.")

## Skew: three shapes

| Market | Typical shape | Why |
|---|---|---|
| Equity indices and most stocks | **Put skew (smirk)**: IV rises steadily for lower strikes, flattens or dips for higher strikes | Crashes happen faster than rallies; investors pay up for downside protection; volatility rises when prices fall |
| Commodities such as crude oil, natural gas, grains | **Call skew**: higher IV for upside strikes | Supply shocks cause price spikes; consumers and hedgers buy calls |
| Major currency pairs | **Smile**: higher IV in both wings, roughly symmetric | Either currency can move sharply; neither direction is "the crash" |

The equity smirk has been a permanent feature of US index options since the 1987 crash; before then, index smiles were much flatter [3]. You can see it in the fat left tail of SPY's real return distribution (Module 5): the market prices downside jumps that Black-Scholes would call nearly impossible.

![Three skew shapes](images/m09-skew-shapes.png "Illustrative 30-day skews: equity index put skew, commodity call skew and a currency smile, plotted against moneyness. All three are flat in the Black-Scholes world.")

Two indices summarise skew for traders. Cboe's **SKEW index** measures the perceived tail risk of the S&P 500 from the prices of out-of-the-money SPX options; it closed at **139.52** on 16 December 2026 [4][5]. CME's **CVOL** indexes publish **UpVar** (from out-of-the-money calls) and **DnVar** (from puts), and a **Skew** measure, UpVar minus DnVar, that is negative when puts are richer than calls (Module 11) [6].

> **Key point.** Skew means out-of-the-money puts on equities cost more, in volatility terms, than at-the-money options. Selling them collects that premium; buying them for protection pays it. Neither is free.

## Term structure: contango, backwardation and event kinks

Across expiries, IV usually rises gently with time in calm markets, a shape called **contango** (borrowed from futures). In a crisis the curve inverts into **backwardation**: near-term IV jumps far above long-term IV because the danger is now [7].

The VIX family gives a real-world view of the S&P 500 term structure [5]:

| Date | VIX1D | VIX9D | VIX (30 days) | VIX3M | VIX6M | VIX1Y | Shape |
|---|---|---|---|---|---|---|---|
| 16 March 2020 | n/a | 106.66 | 82.69 | 67.70 | 55.40 | 41.47 | Steep backwardation |
| 20 November 2026 | 51.34 | 40.72 | 35.89 | 30.94 | 29.54 | 27.57 | Backwardation |
| 16 December 2026 | 22.95 | 23.25 | 23.77 | 24.51 | 25.09 | 24.99 | Mild contango |

![Real VIX term structures](images/m09-term-structure.png "S&P 500 implied volatility term structure from the Cboe VIX family on three dates (historical data). Calm markets slope upward; stressed markets invert, with near-term volatility far above long-term.")

**Event kinks** appear when a known event sits inside some expiries but not others. Earnings are the classic case. Model the event as a one-off move added to normal daily variance: total variance = σ²·T + (event move)².

> **Worked example.** XYZ normally trades at 30% volatility, and the market expects a 6% move on earnings next week. An option expiring just after the report, 7 days out, must cover that 6% move inside a single week, so its IV is √[(0.30² × 7/365 + 0.06²) ÷ (7/365)] = **52.7%**. The same event spread over a 30-day option adds less: **36.6%**; over 60 days, **33.5%**. After the report, the event variance disappears and IV "crushes" back towards 30% (illustrative).

Macro events produce the same kink in index options: expiries spanning a Fed decision, a CPI release or a payrolls report carry extra variance. With daily SPX expiries, you can often see the event day priced directly in the 0DTE and 1DTE options [8].

## How the surface moves: sticky strike versus sticky delta

When the underlying moves, what happens to each option's IV? Two simple rules of thumb bracket reality [9]:

- **Sticky strike.** Each strike keeps its IV. If the index falls 5%, the option that was 5% out of the money is now at the money, and it brings its higher IV with it, so at-the-money IV rises.
- **Sticky delta (sticky moneyness).** The whole smile shifts with the underlying. Options at the same moneyness (same delta) keep their IV, so at-the-money IV stays the same after the fall.

Derman's study of S&P 500 options found that markets switch between regimes: sticky strike in range-bound markets, and behaviour closer to sticky delta, or even steeper, in trending or panicky markets [9]. In equity sell-offs, at-the-money IV usually rises **more** than sticky strike would predict, which is the spot-volatility correlation behind the smirk.

![Sticky strike versus sticky delta](images/m09-sticky.png "Illustrative equity skew before (grey) and after a 5% fall in the index. Under sticky strike (gold) each strike keeps its IV, so at-the-money IV rises; under sticky delta (teal) the smile slides left and at-the-money IV is unchanged.")

Why it matters: a delta-hedged position's profit depends on which rule holds. A trader short downside puts may be hedged for the price move but still lose as the whole surface lifts. Level 3 calls this **vanna** risk, and Level 7 trades it.

> **Try it.** The volatility surface and skew viewer lets you switch between equity, commodity, FX and earnings presets, slice the surface by strike or expiry, and shift the underlying to compare sticky-strike and sticky-delta behaviour.

## Summary

- Implied volatility varies by strike (skew or smile) and by expiry (term structure); together they form the volatility surface.
- Equity indices show a put skew, commodities a call skew and currencies a smile.
- Term structure is usually in contango in calm markets and inverts into backwardation in crises; known events create kinks and post-event IV crush.
- Sticky strike and sticky delta are two models of how the surface moves with the underlying; equity sell-offs usually lift at-the-money IV.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Volatility surface and skew viewer](../tools/vol-surface-viewer.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
2. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
3. Mark Rubinstein, *Implied Binomial Trees, Journal of Finance 49(3), 1994, pp. 771-818*, <https://doi.org/10.1111/j.1540-6261.1994.tb00079.x> (accessed 17 December 2026).
4. Cboe Global Markets, *The Cboe SKEW Index (white paper)*, <https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf> (accessed 17 December 2026).
5. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y files)*, <https://www.cboe.com/tradable_products/vix/vix_historical_data/> (accessed 17 December 2026).
6. CME Group, *CME Group Volatility Indexes (CVOL): FAQ*, <https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html> (accessed 17 December 2026).
7. Cboe Global Markets, *VIX Term Structure*, <https://www.cboe.com/tradable_products/vix/term_structure/> (accessed 17 December 2026).
8. Cboe Global Markets, *Market Metrics That Matter: Derivatives July 2026 Volume Highlights*, <https://www.cboe.com/insights/posts/market-metrics-that-matter-derivatives-july-2026-volume-highlights/> (accessed 17 December 2026).
9. Emanuel Derman, *Regimes of Volatility, Risk, April 1999*, <https://emanuelderman.com/wp-content/uploads/1999/03/risk-regimes_of_volatility.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
