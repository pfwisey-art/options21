# Module 11: Volatility indices

*Level 2: Pricing and volatility · Module 11 of 11 · US listed options · about 17 minutes*

How the VIX is calculated from a strip of SPX options, what it does and does not tell you, the VIX family and term structure, related indices, and CME CVOL with its skew measures.

**Learning objectives.** By the end of this module you will be able to:

- Explain how the VIX is calculated from out-of-the-money SPX options
- Interpret a VIX level as an expected move and explain why it exceeds at-the-money IV
- Read the VIX term structure using VIX1D to VIX1Y
- Describe CME CVOL and its UpVar, DnVar and Skew measures

**Watch:** [How the VIX is built (animated explainer, 60 seconds, MP4)](media/m11-animation.mp4) · [narration script](narration.md)

## The VIX: the market's 30-day volatility forecast

The **Cboe Volatility Index (VIX)** is the most quoted number in options. It measures the market's expectation of S&P 500 volatility over the next 30 days, derived from SPX option prices. Cboe introduced it in 1993 using at-the-money S&P 100 options, and relaunched it in its current form on 22 September 2003, with history calculated back to January 1990 [1].

A VIX of 23.77, its close on 16 December 2026 [2], says the options market is pricing S&P 500 volatility of about 23.8% a year over the next month. Using the expected-move rule from Module 6, that is a one-standard-deviation 30-day move of about 23.77% × √(30/365) = **6.8%**.

## How the VIX is calculated

The VIX is not an average of implied volatilities, and it does not use Black-Scholes. It uses a formula from the theory of variance swaps that combines the prices of a whole strip of out-of-the-money options [1]:

**σ² = (2/T) × Σ (ΔKᵢ ÷ Kᵢ²) × e^(RT) × Q(Kᵢ) − (1/T) × (F/K₀ − 1)²**

The main steps in Cboe's methodology:

1. **Select two expiries** that bracket 30 days, using standard (AM-settled) SPX and weekly (PM-settled) SPXW options.
2. **Find the forward index level F** from put-call parity at the strike where call and put prices are closest, and set **K₀** as the first strike at or below F.
3. **Take out-of-the-money options only**: puts below K₀, calls above K₀, and the average of both at K₀, using bid-ask mid-prices and dropping options with no bid.
4. **Weight each option by ΔK ÷ K²**, where ΔK is the strike spacing. Lower strikes get more weight per dollar of premium.
5. **Compute a variance for each expiry**, interpolate to exactly 30 days, take the square root and multiply by 100.

The index is recalculated about every 15 seconds during trading hours [1].

> **Worked example (illustrative).** We built a strip of model SPX option prices for a single 30-day expiry with the forward at 6,960, using the illustrative equity skew from Module 9, in which at-the-money IV is **19.7%**. Applying the formula above to 121 out-of-the-money strikes gives a VIX-style value of **20.3**. It is higher than at-the-money IV because the strip includes the expensive downside puts, which supply **55%** of the total variance. This is why the VIX usually sits a little above SPX at-the-money implied volatility.

![Contributions to a VIX-style calculation](images/m11-vix-strip.png "Contribution of each strike to an illustrative single-expiry VIX-style variance calculation (forward 6,960, 30 days, model prices with equity skew). Out-of-the-money puts (teal) below the forward contribute more than calls (gold); the strip gives 20.3 against an at-the-money IV of 19.7.")

## What the VIX is and is not

- **It is a variance measure.** Because it comes from the full strip, it reflects the skew and the tails, not just at-the-money options.
- **It is forward-looking and risk-neutral.** It includes the volatility risk premium (Module 10), so it has historically tended to exceed the volatility that followed.
- **It moves inversely with the market, most of the time.** Falling stocks usually mean rising VIX, and the relationship is asymmetric: falls lift the VIX more than rallies push it down.
- **It is not directly tradable.** You cannot buy the spot VIX. VIX futures and options trade on a forward VIX for their own settlement dates, which can be far from the spot index. Level 7 covers them.

![VIX and SPY in 2026](images/m11-vix-vs-spy.png "SPY closing price (gold, left axis) and the VIX (teal, right axis) through 2026 to 16 December (historical data). Sharp falls in SPY coincide with VIX spikes, such as the late-November 2026 jump to 35.89.")

## The VIX family and term structure

Cboe publishes the same calculation at other horizons, which together trace out the S&P 500 term structure (Module 9) [2][3]:

| Index | Horizon | 16 December 2026 close |
|---|---|---|
| VIX1D | Current trading day (launched 24 April 2023) | 22.95 |
| VIX9D | 9 days | 23.25 |
| VIX | 30 days | 23.77 |
| VIX3M | 3 months | 24.51 |
| VIX6M | 6 months | 25.09 |
| VIX1Y | 1 year | 24.99 |

When the shorter indices are below the longer ones, the curve is in contango, the normal calm-market shape. When VIX9D and VIX rise above VIX3M, the market is pricing near-term stress. Many traders watch the **VIX ÷ VIX3M ratio** for exactly that inversion. On 16 December 2026 it was 23.77 ÷ 24.51 = **0.97**, just below 1.

Related indices apply the method to other underlyings and to volatility itself. On 16 December 2026: **VXN** (Nasdaq-100) closed at 30.50, **RVX** (Russell 2000) at 24.23, **GVZ** (gold ETF) at 29.34, **OVX** (crude oil ETF) at 38.91, and **VVIX**, the volatility of the VIX itself, at 99.89 [2].

![The volatility index family on 16 December 2026](images/m11-family.png "Closing values of Cboe volatility indices on 16 December 2026 (historical data): the S&P 500 term structure from VIX1D to VIX1Y, and the equivalent 30-day measures for the Nasdaq-100, Russell 2000, gold and crude oil.")

## CME CVOL and its skew measures

CME Group publishes **CVOL** indexes for its futures options across interest rates, equities, currencies, energy, metals and agriculture. CVOL uses a "simple variance" method that weights strikes equally across the whole implied-volatility curve and centres on 30 days [4]. Alongside the headline index it publishes:

- **UpVar**: the variance measure using only out-of-the-money calls (doubled to be comparable).
- **DnVar**: the same using only out-of-the-money puts.
- **Skew**: UpVar minus DnVar. Negative values mean puts are priced richer than calls. A second version, the **Skew Ratio**, divides UpVar by DnVar, so a value below 1.0 means puts are richer.
- **ATM** and **Convexity**: at-the-money volatility, and the ratio of CVOL to ATM, a measure of the smile's curvature.

These measures let you compare skew across very different markets, for example the put skew in equity index futures options with the call skew often seen in crude oil or grains (Module 9).

> **Australian note.** The VIX's regular-hours values run from 9:30 am to 4:15 pm ET, which is 10:30 pm to 5:15 am AWST during US standard time (November to March) and 9:30 pm to 4:15 am AWST during US daylight time. Cboe also publishes values in the global trading hours session [1].

> **Try it.** In the volatility surface and skew viewer, apply a steeper put skew to the equity preset and note how the out-of-the-money put wing rises. A VIX-style calculation on that surface would rise even if at-the-money IV stayed the same.

## Summary

- The VIX measures 30-day expected S&P 500 volatility from a strip of out-of-the-money SPX and SPXW options, weighted by ΔK/K².
- It is a variance measure, so it includes skew and tends to sit above at-the-money IV; it is risk-neutral, so it includes the volatility risk premium.
- VIX1D, VIX9D, VIX3M, VIX6M and VIX1Y trace the S&P 500 term structure; VIX ÷ VIX3M above 1 signals near-term stress.
- VXN, RVX, GVZ, OVX and VVIX apply the method to other markets and to the VIX itself.
- CME CVOL publishes UpVar, DnVar and Skew (UpVar − DnVar) to compare skew across futures markets.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m11-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Volatility surface and skew viewer](../tools/vol-surface-viewer.html)

## Sources

1. Cboe Global Markets, *Cboe Volatility Index (VIX) Mathematics Methodology*, <https://cdn.cboe.com/resources/vix/VIX_Methodology.pdf> (accessed 17 December 2026).
2. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y files)*, <https://www.cboe.com/tradable_products/vix/vix_historical_data/> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe Global Markets Launches 1-Day Volatility Index (24 April 2023)*, <https://ir.cboe.com/news/news-details/2023/Cboe-Global-Markets-Launches-1-Day-Volatility-Index-Designed-to-Measure-Volatility-Over-Current-Trading-Day-04-24-2023/default.aspx> (accessed 17 December 2026).
4. CME Group, *CME Group Volatility Indexes (CVOL): FAQ*, <https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
