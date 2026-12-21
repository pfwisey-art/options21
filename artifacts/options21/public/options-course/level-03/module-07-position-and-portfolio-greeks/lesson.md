# Module 7: Position and portfolio Greeks

*Level 3: The Greeks · Module 7 of 9 · US listed options · about 17 minutes*

How individual leg Greeks add up across a multi-leg strategy and across a whole portfolio, how to read risk graphs at T+0, mid-life and expiry, and how to stress-test your book against gaps, volatility spikes and earnings crushes.

**Learning objectives.** By the end of this module you will be able to:

- Aggregate delta, gamma, theta, vega and rho across legs of a multi-leg position and across underlyings
- Interpret risk graphs at entry (T+0), mid-life and expiry alongside what-if IV scenarios
- Run standard portfolio stress tests for price gaps, IV spikes, IV crushes and FINRA 4210(g) shock points
- Identify hidden offsetting risks where net Greeks look calm while individual legs carry large exposure

**Watch:** [From leg Greeks to portfolio stress tests (animated explainer, 71 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Aggregating Greeks across legs and underlyings

A key reason the Greeks are so useful is **additivity**: for any combination of options and shares on the **same underlying**, the position's delta, gamma, theta, vega and rho are simply the sums of the individual legs (each multiplied by its contract count and 100-share multiplier) [1][2].

| Leg (XYZ at 100, 45 days, illustrative) | Contracts | Delta (sh) | Gamma | Theta (US$/d) | Vega (US$/pt) |
|---|---|---|---|---|---|
| Long 90 put (28% IV) | +5 | −60.4 | +10.2 | −10.3 | +35.3 |
| Short 95 put (26% IV) | −5 | +127.1 | −17.6 | +14.8 | −56.3 |
| Short 105 call (24% IV) | −5 | −158.1 | −21.1 | +18.3 | −62.5 |
| Long 110 call (23% IV) | +5 | +70.2 | +13.8 | −10.7 | +39.1 |
| **Net iron condor** | — | **−21.3** | **−14.6** | **+12.1** | **−44.3** |

![How leg Greeks add up in an iron condor](images/m07-leg-aggregation.png "The four legs of a 5-contract XYZ 90/95/105/110 iron condor (45 days, illustrative). The short 95 put and short 105 call dominate theta (+US$12/day net) and vega (−US$44/vol pt net), while the long 90 and 110 wings dampen the net numbers and cap maximum loss.")

Across **different underlyings**, you cannot add raw deltas or gammas directly because a US$1 move in NVDA is not the same as a US$1 move in MSFT. Instead, convert each underlying to common units before summing:

- **Delta:** sum **beta-weighted SPY-equivalent shares** (Module 1).
- **Gamma:** sum **dollar gamma per 1% index move** (Module 2).
- **Theta:** sum **dollars per calendar day** directly.
- **Vega:** sum **term-structure-weighted vega** (Module 4), keeping in mind that an individual stock's earnings IV does not move in lockstep with VIX.

> **Warning.** Calm net portfolio Greeks can hide large offsetting bets. Being +US$50,000 delta long in tech stocks and −US$50,000 delta short in SPY gives zero net delta, but a tech-specific sell-off will still hurt. Always inspect Greeks both **by underlying** and **at portfolio level**.

## Risk graphs at T+0, mid-life and expiry

Every options platform plots an **expiry payoff diagram** (the sharp-cornered tent), yet almost no trader holds every spread to the final minute. What matters day to day is the **T+0 risk graph** (today's theoretical P&L across share prices) and how it evolves through **mid-life** towards expiry [3].

![Risk graphs at T+0, mid-life and expiry](images/m07-risk-graphs.png "P&L of the 5-contract XYZ iron condor opened for a US$969 credit (illustrative). At entry (violet dashed), the curve is smooth and shallow. Halfway through life (teal, 22 days elapsed), it has climbed +US$371 at S = 100. At expiry (gold), maximum profit is US$969 between 95 and 105 and maximum loss is US$1,531 outside 90 and 110.")

Notice three features of the T+0 curve:

1. Its **slope** at the current price is position delta (−21 shares, nearly flat).
2. Its **curvature** is position gamma (−14.6, bowing downward like a frown because the iron condor is short gamma near 100).
3. Its **vertical climb** from T+0 to mid-life is position theta (+US$12.10/day at entry, accelerating as the short strikes approach expiry).

## What-if scenarios on price, time and implied volatility

A risk graph drawn at one fixed IV hides half the story. Before placing a multi-leg trade, shift the IV slider up and down to see how the T+0 curve moves.

![What-if IV scenarios on the T+0 risk graph](images/m07-whatif-iv.png "Same 5-contract XYZ iron condor at T+0 (illustrative). A +10 vol point IV spike drops the curve by US$350 at S = 100; a −15 vol point post-earnings IV crush lifts it by US$859 immediately, capturing nearly 89% of maximum profit in one day.")

> **Worked example.** Suppose XYZ reports earnings overnight and opens unchanged at US$100 while IV crushes by 15 vol points. The short vega of the iron condor generates **+US$859** on the opening bell—almost the entire US$969 maximum profit—with 44 days still to go. Waiting another 44 days just to squeeze out the final US$110 while keeping US$1,531 of capital at risk makes little sense, which is why experienced traders close winners early when a volatility crush delivers most of the gain [2].

## Portfolio stress tests

Single-Greek rules break when price and volatility move together (Module 9). A **stress test** revalues every leg of the book across a grid of simultaneous price shocks and IV shocks—such as ±10% spot gaps combined with +10 vol point spikes or −15 vol point crushes [1].

![Stress-test P&L matrix (price shock × IV shock)](images/m07-stress-matrix.png "Full revaluation P&L (US$) of the 5-contract XYZ iron condor at T+0 across spot shocks from −15% to +15% and IV shocks from −15 to +15 vol points (illustrative). Notice how the worst instant shock (−15% spot, −15 pts IV) approaches the expiry maximum loss because low IV strips away remaining wing time value.")

Institutional clearing houses and US portfolio margin rules use the exact same idea. Under **FINRA Rule 4210(g)**, US portfolio margin computes worst-case theoretical loss across a set of valuation points: **+6% / −8%** for high-capitalisation broad-based indices such as SPX, **±10%** for other broad-based indices, and **±15%** for individual equities and narrow-based indices [4]. Even if you trade in a standard Reg T account, running a ±10% to ±15% spot shock combined with a +10 vol point IV spike tells you immediately whether a bad morning could force a margin call or blow past your risk limit.

> **Try it.** Open the [P&L attribution tool](../tools/pnl-attribution.html), load the **Iron condor** preset, and test a −10% move with +10 vol points against a post-earnings −15 vol point crush.

## Summary

- Greeks on the same underlying add linearly across legs; across different underlyings, convert to beta-weighted delta, dollar gamma and weighted vega.
- Always inspect Greeks by underlying as well as at portfolio level so offsetting bets do not mask concentration risk.
- Read T+0 and mid-life risk graphs alongside expiry payoffs: the slope is delta, curvature is gamma and upward drift is theta.
- Run a two-dimensional stress matrix (spot × IV) using realistic shocks such as ±10% to ±15% and +10/−15 vol points, mirroring FINRA 4210(g) portfolio margin logic.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [P&L attribution tool (multi-leg position Greeks)](../tools/pnl-attribution.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
2. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
3. Options Industry Council, *Volatility and the Greeks*, <https://www.optionseducation.org/advancedconcepts/volatility-the-greeks> (accessed 17 December 2026).
4. FINRA, *Rule 4210, Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
