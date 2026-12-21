# Module 2: Trading realised versus implied volatility

*Level 10: Professional volatility trading and market structure · Module 2 of 7 · US listed options · about 17 minutes*

Buying an option and hedging its delta turns it into a bet on realised versus implied volatility. This module derives the gamma scalping P&L identity and shows how hedging frequency, costs and path decide what you actually earn.

**Learning objectives.** By the end of this module you will be able to:

- Derive the gamma scalping P&L identity from a Taylor expansion
- Simulate a delta-hedged long straddle and reconcile its P&L to the identity
- Explain the trade-off between hedging frequency, transaction costs and P&L variance
- Explain path dependency: why where the move happens matters

**Watch:** [Gamma scalping, step by step (animated explainer, 62 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## From direction to movement

A delta-hedged option position is a bet on **how much** the underlying moves, not which way. If you buy options and hedge delta, you profit when the underlying realises more volatility than the implied volatility you paid. If you sell options and hedge, you profit when it realises less [1] [2].

The mechanism is **gamma scalping**. A long straddle starts close to delta neutral. When the price rises, gamma makes delta positive, so you sell shares. When the price falls, delta turns negative, so you buy shares. Each round trip sells high and buys low. Those small gains are what pay for the option's time decay.

## The P&L identity

Over a short time step, the profit of a delta-hedged option position is approximately:

**P&L ≈ ½ × Γ × S² × (σ²realised − σ²implied) × Δt**

- **Γ (gamma)** is the position's gamma in shares per $1 move.
- **S** is the underlying price.
- **σ²realised** is the variance the market actually delivered over the step; **σ²implied** is the variance priced into the option.
- **Δt** is the step in years.

The identity says three things. Profit depends on the **gap between realised and implied variance**, not on direction. It is **scaled by gamma**, so the same move earns more near the strike, where gamma is high. And it accrues **step by step**, so the path matters, not just the end point [1] [3].

> **Worked example.** Long 10 XYZ 100 straddles, XYZ at $100, 21 trading days, implied volatility 20%. Position gamma starts at about 138 shares per $1. If XYZ realises 30%, the identity predicts ½ × 138.1 × 100² × (0.30² − 0.20²) ÷ 252 ≈ **$137 per day** at the start. The straddles cost about **$4,606**.

## Watching it work

We simulated one month of XYZ at 30% volatility, hedged once a day, and compared the actual hedged P&L with the identity's prediction.

![Simulated daily hedged P&L of the long straddle compared with the identity](images/m02-scalp-path.png "Day by day the hedged P&L follows the identity's prediction. On this path XYZ realised about 27% and drifted away from the strike, so gamma and daily profits shrank.")

On this path XYZ realised about 27%. The month's hedged P&L was about **$159** against an identity prediction of about **$202**. The two were close day by day but not identical in total: the gap comes from discrete hedging and from higher-order terms the identity ignores. Notice also how small the total is compared with the starting daily estimate. XYZ moved away from 100, gamma fell, and the profit per unit of variance fell with it. This is **path dependence**: the same realised volatility earns more if the moves happen near the strike.

To check the relationship statistically, we repeated the exercise over 40 simulated months.

![Scatter of daily predicted versus actual hedged P&L across 40 simulated months](images/m02-identity-scatter.png "Across 840 simulated days the predicted and actual daily P&L line up closely, with a fitted slope of about 0.96 and correlation of about 0.98.")

The fitted slope was about **0.96** and the correlation about **0.98**. The identity is not a theory you hope works; it is the arithmetic of the Black-Scholes hedge.

## How often should you hedge?

Hedging more often brings the realised path closer to the theoretical one, but every hedge costs money in commissions and spread.

![Chart of P&L standard deviation and hedging cost against hedges per day](images/m02-hedge-frequency.png "Moving from one hedge every four days to eight a day cuts the spread of monthly outcomes from about $2,528 to about $1,100, while modelled hedging costs rise from about $18 to about $100.")

The noise falls quickly at first and then flattens out: part of the spread of outcomes comes from the randomness of realised volatility itself, which no hedging schedule removes. Costs rise roughly in proportion to the number of hedges. Practitioners therefore use rules such as:

- **Fixed time:** hedge at set times, such as the close.
- **Delta band:** hedge only when net delta leaves a band, for example ±50 deltas.
- **Move-based:** hedge after the underlying moves a set fraction of its expected daily move.

> **Key point.** You cannot hedge your way to profit. Hedging frequency trades variance against cost. The expected profit is set when you buy or sell volatility relative to what the market later realises.

## The evidence on who wins

Across index options the long-run answer has favoured sellers. Bakshi and Kapadia found that delta-hedged long index option positions lose money on average, which implies investors pay a premium for volatility protection [4]. Carr and Wu measured the same **variance risk premium** directly using variance swap rates and found it strongly negative for the S&P 500 [5].

That does not make volatility selling a free lunch. The premium is compensation for losses that arrive suddenly, as in 2008 and March 2020. Sinclair stresses that the trade only makes sense when you size it so those losses are survivable [6].

> **Warning.** A short-volatility book can show a steady equity curve for years. The identity reminds you why: you collect a small amount each day realised stays below implied, and you lose ½ΓS² times a very large variance gap on the day it does not.

## A practical checklist

1. **Forecast realised volatility** for the option's life using historical ranges (Module 7's cone), events and the current regime.
2. **Compare it with implied.** Only trade when the gap is large enough to cover costs.
3. **Choose the structure for gamma.** Straddles and strangles near the money carry the most gamma per dollar; longer-dated options carry more vega.
4. **Set a hedging rule** before you trade and stick to it.
5. **Reconcile.** At the end, compare your P&L with the identity using the realised volatility you actually saw. The assessment includes a template.

> **Australian note.** Single-stock options on the ASX have wider spreads and fewer strikes than US index options, so hedging costs per trade are higher. Equity futures or index ETFs can be cheaper hedge instruments for index option positions, but check the contract sizes match.

> **Try it.** Open the gamma scalping simulator in this level's tools. Set implied 20%, realised 30%, and compare one hedge a day with a delta band. Note how the spread of outcomes changes with each rule.

## Summary

- A delta-hedged option is a bet on realised versus implied volatility.
- Hedged P&L ≈ ½ΓS²(σ²realised − σ²implied)Δt, step by step.
- In our example the identity predicted about $137 a day at the start; simulated daily P&L tracked it with a slope of about 0.96.
- More frequent hedging cuts variance with diminishing returns and rising costs.
- Research finds index volatility has tended to be overpriced on average, but the losses for sellers are sudden and large.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Gamma scalping simulator](../tools/gamma-scalp-simulator.html)

## Sources

1. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley, 2013)* (ISBN 978-1-118-41673-0).
2. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill, 2015)*, <https://www.mheducation.com/highered/product/option-volatility-pricing-advanced-trading-strategies-techniques-2nd-edition-natenberg/9780071818773.html> (accessed 17 December 2026).
3. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/Dynamic+Hedging%3A+Managing+Vanilla+and+Exotic+Options-p-9780471152804> (accessed 17 December 2026).
4. Bakshi and Kapadia (Review of Financial Studies, 2003), *Delta-Hedged Gains and the Negative Market Volatility Risk Premium*, <https://doi.org/10.1093/rfs/hhg002> (accessed 17 December 2026).
5. Carr and Wu (Review of Financial Studies, 2009), *Variance Risk Premiums*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
6. Euan Sinclair, *Positional Option Trading (Wiley, 2020)*, <https://www.wiley.com/en-us/Positional+Option+Trading%3A+An+Advanced+Guide-p-9781119583516> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
