# Module 9: Limits of the Greeks

*Level 3: The Greeks · Module 9 of 9 · US listed options · about 18 minutes*

Every Greek is a local, model-dependent derivative: why Black-Scholes deltas drift when the volatility skew moves with spot, how jumps and discrete hedging create real tracking error, and why large moves always require full revaluation.

**Learning objectives.** By the end of this module you will be able to:

- Explain why Greeks are model-dependent and how spot-volatility correlation creates a difference between Black-Scholes delta and minimum-variance delta
- Quantify discrete hedging error using the Boyle-Emanuel and Derman-Kamal framework
- Compare delta-only and second-order Taylor Greek approximations against exact full revaluation under large gaps and IV spikes
- Decide when Greeks are good enough for intraday monitoring and when full revaluation is mandatory

**Watch:** [Where the Greeks break down (animated explainer, 87 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## Why the Greeks have limits

Every Greek in this level is a **partial derivative** of a pricing model—usually Black-Scholes-Merton—at a single point in price, time and volatility [1]. That makes the Greeks extraordinarily useful for small, smooth moves, and dangerously misleading when markets violate the model's assumptions. Knowing where the Greeks stop working is just as important as knowing how to compute them [2].

## Model dependence and skew dynamics

Greeks are only as good as the model that produces them. Black-Scholes-Merton assumes that implied volatility is constant across strikes and stays unchanged when the stock moves [3]. In US equity and index markets, neither is true:

- **Volatility skew** slopes downward to the right (lower strikes trade at higher IV than higher strikes).
- **Spot-volatility correlation** is negative: when SPY drops, VIX usually jumps; when SPY rallies, VIX usually drifts lower.

Because IV moves with spot, a Black-Scholes delta does not give the minimum-variance hedge. Emanuel Derman (1999) distinguished between **sticky-strike** and **sticky-delta** skew regimes [4], and John Hull and Alan White (2017) showed empirically that adding the expected spot-volatility co-movement produces a **minimum-variance (MV) delta** that outperforms Black-Scholes delta on S&P 500 options [5]:

**MV delta ≈ BSM delta + vega × (expected change in IV per +US$1 move in S)**

![Black-Scholes delta versus skew-adjusted (minimum-variance) delta](images/m09-skew-delta.png "60-day XYZ 100 call (IV 25%, r = 4%, illustrative) assuming IV drops 0.35 vol points per +US$1 stock rise. At S = 100, BSM delta is 0.546 while minimum-variance delta is 0.490—because a rally slightly lowers IV, muting the call's gain.")

> **Worked example.** For our reference XYZ 100 call (BSM delta 0.546, vega 0.161), if IV tends to fall by 0.35 vol points whenever XYZ rises US$1, the call's net sensitivity is 0.546 + 0.161 × (−0.35) = **0.490**. Hedging 100 calls with 546 short shares over-hedges by about 56 shares whenever spot and volatility move in their usual opposite directions.

## Jumps and overnight gaps

Black-Scholes assumes share prices follow a continuous path so a hedger can always trade at every price on the way down. Robert Merton (1976) modelled the reality: stock prices **jump** discontinuously on earnings releases, FDA decisions, geopolitical shocks and macroeconomic prints such as US CPI [6].

![Real markets jump: SPY's worst single-day drops (2016–2026)](images/m09-jumps.png "The six largest single-day percentage drops in SPY from January 2016 to December 2026 (adjusted daily closes, consolidated SIP data), compared with a typical 1-day standard deviation of about 1.1%.")

When a stock closes at US$100 at 4:00 pm ET and opens at US$85 at 9:30 am ET the next morning, there is no market at 98, 95 or 90 in which to adjust your delta hedge. Short gamma positions absorb the full curvature loss in one instant, while any stop-loss order fills at the open—far past the intended trigger price [2].

## Discrete hedging error and transaction costs

Even in a world with no jumps, no one can hedge continuously. In 1980, Phelim Boyle and David Emanuel showed that re-hedging a Black-Scholes option at discrete intervals (say once a day) leaves a random hedging profit or loss whose variance depends on realised path [7]. Emanuel Derman and Michael Kamal (1999) derived a clean approximation for the standard deviation of that hedging error over the life of an option hedged N times [8]:

**Hedging error SD ≈ √(π ÷ 4) × vega × σ ÷ √N**

![Discrete hedging error shrinks slowly with hedge frequency](images/m09-discrete-hedging.png "Derman-Kamal hedging error standard deviation for one 60-day XYZ 100 call (premium US$436/contract, illustrative) as the number of re-hedges N increases from 12 (weekly) to 1,000 (intraday).")

| Re-hedges over 60 days (N) | Approximate schedule | Hedging error SD (US$/contract) | Share of US$436 premium |
|---|---|---|---|
| 12 | Roughly weekly | US$103 | 24% |
| 60 | Once per calendar day | US$46 | 11% |
| 240 | 4 times a day | US$23 | 5% |
| 1,000 | Every 25 minutes | US$11 | 3% |

Because the error falls only with **1 ÷ √N**, cutting hedging error in half requires **four times as many trades**. As Hayne Leland (1985) demonstrated, frequent re-hedging runs straight into bid-ask spreads and commissions, effectively raising the realised cost of replication [9]. Retail traders cannot hedge away discrete risk for free; position sizing and defined-risk structures do the heavy lifting instead.

## Why large moves require full revaluation

The Taylor expansion from Module 1—**ΔV ≈ delta·ΔS + ½·gamma·ΔS² + theta·Δt + vega·Δσ + rho·Δr**—drops all third-order and cross-order terms (vanna, volga, speed and beyond). For a small move, it is remarkably accurate. For a large simultaneous move in spot and volatility, it breaks down.

![Greek approximations versus exact full revaluation](images/m09-full-reval.png "Short 10 XYZ 100 puts (60 days, IV 25%, illustrative) subjected to four progressively larger spot and IV shocks. On a −US$2 move, delta + gamma + vega matches exact revaluation to within US$1; on a −US$15 gap with +15 vol points, it overstates the loss by US$1,651 while delta alone understates it by US$5,158.")

| Shock on short 10 XYZ 100 puts | Delta only | Delta + Gamma + Vega | Exact full revaluation | D+G+V error |
|---|---|---|---|---|
| −US$2, 0 IV pts | −US$908 | −US$986 | **−US$987** | −US$1 |
| −US$5, +3 IV pts | −US$2,270 | −US$3,241 | **−US$3,198** | +US$43 |
| −US$10, +8 IV pts | −US$4,540 | −US$7,780 | **−US$7,326** | +US$454 |
| −US$15, +15 IV pts | −US$6,810 | −US$13,619 | **−US$11,968** | +US$1,651 |

Notice why the D+G+V approximation actually overshot the loss on the −15% shock: once the short puts move deep into the money (S = 85), their real **gamma** and **vega** shrink dramatically (negative speed and vanna effects). The fixed-at-entry Taylor formula kept charging full at-the-money gamma and vega all the way down to 85. On other structures—such as short far-OTM options—the error goes the **other** way, with entry Greeks badly *understating* the true loss.

> **Key point.** Use the Greeks to monitor small intraday moves, compare strategies and communicate risk quickly. Whenever you test an earnings move, a ±5% to ±15% gap, a big IV shock or a multi-week time jump, **always use full revaluation**—repricing every leg at the new spot, time and IV.

> **Try it.** Open the [P&L attribution tool](../tools/pnl-attribution.html) and compare the Greek attribution bars against exact full revaluation for a small 1% move versus a −15% gap with +15 vol points. Watch the unexplained residual grow.

## Summary

- Greeks are local partial derivatives of a simplified model; their accuracy fades as moves grow larger.
- Negative spot-volatility correlation means equity options' true minimum-variance hedge ratio differs from Black-Scholes delta.
- Overnight gaps and jumps cannot be delta-hedged; discrete re-hedging leaves random error proportional to 1 ÷ √N that trades off against transaction costs.
- Always use full revaluation—never entry Greeks alone—for earnings events, gap stress tests and multi-factor shocks.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [P&L attribution tool (Greek approximation versus full revaluation)](../tools/pnl-attribution.html)

## Sources

1. Options Industry Council, *Understanding Options Greeks*, <https://www.optionseducation.org/advancedconcepts/understanding-options-greeks> (accessed 17 December 2026).
2. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/shop/general-finance-investments/dynamic-hedging-managing-vanilla-and-exotic-options-p-9780471152804> (accessed 17 December 2026).
3. Fischer Black and Myron Scholes, *The Pricing of Options and Corporate Liabilities, Journal of Political Economy 81(3), 1973, pp. 637-654*, <https://doi.org/10.1086/260062> (accessed 17 December 2026).
4. Emanuel Derman, *Regimes of Volatility, Risk, April 1999*, <https://emanuelderman.com/wp-content/uploads/1999/03/risk-regimes_of_volatility.pdf> (accessed 17 December 2026).
5. John Hull and Alan White, *Optimal Delta Hedging for Options, Journal of Banking and Finance 82, 2017, pp. 180-190*, <https://doi.org/10.1016/j.jbankfin.2017.05.006> (accessed 17 December 2026).
6. Robert C. Merton, *Option Pricing When Underlying Stock Returns Are Discontinuous, Journal of Financial Economics 3(1-2), 1976*, <https://doi.org/10.1016/0304-405X(76)90022-2> (accessed 17 December 2026).
7. Phelim P. Boyle and David Emanuel, *Discretely Adjusted Option Hedges, Journal of Financial Economics 8(3), 1980, pp. 259-282*, <https://doi.org/10.1016/0304-405X(80)90003-3> (accessed 17 December 2026).
8. Emanuel Derman and Michael Kamal, *When You Cannot Hedge Continuously: The Corrections of Black-Scholes, Risk, January 1999*, <https://emanuelderman.com/wp-content/uploads/1998/12/risk-non_continuous_hedge.pdf> (accessed 17 December 2026).
9. Hayne E. Leland, *Option Pricing and Replication with Transactions Costs, Journal of Finance 40(5), 1985*, <https://doi.org/10.1111/j.1540-6261.1985.tb02383.x> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
