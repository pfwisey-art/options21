# Module 3: Volatility surface modelling

*Level 10: Professional volatility trading and market structure · Module 3 of 7 · US listed options · about 16 minutes*

Implied volatility varies by strike and expiry. Professionals parameterise that surface, check it for arbitrage and understand the models behind it: SVI, local volatility, Heston stochastic volatility and jumps.

**Learning objectives.** By the end of this module you will be able to:

- Fit the raw SVI parameterisation to a volatility smile
- Explain local volatility, Heston stochastic volatility and jump models conceptually
- Test a surface for butterfly and calendar arbitrage
- Describe a practical workflow for fitting a surface to SPX quotes

**Watch:** [Building a smile you can trust (animated explainer, 64 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## The surface as the dealer sees it

At Level 6 you met the volatility smile and term structure. Professionals go one step further: they fit a **model** to the quotes so they can price any strike and expiry consistently, compute Greeks off a smooth surface, and spot quotes that are out of line [1].

A good surface model must:

- **Fit** the liquid quotes closely.
- **Interpolate** sensibly between strikes and expiries.
- **Extrapolate** to wings where there are few quotes.
- **Be free of static arbitrage**, so it never implies a negative probability or a calendar spread you could buy for less than nothing.

## Raw SVI: a five-parameter smile

The most widely used practitioner parameterisation is Gatheral's **stochastic volatility inspired (SVI)** form. For one expiry it describes **total implied variance** w = σ²T as a function of log-moneyness k = ln(K/F):

**w(k) = a + b × ( ρ(k − m) + √((k − m)² + σ²) )**

- **a** sets the overall level of variance.
- **b** sets the slope of the wings.
- **ρ** tilts the smile; negative ρ makes the put wing steeper.
- **m** shifts the smile left or right.
- **σ** controls how rounded the bottom of the smile is.

Gatheral and Jacquier show SVI fits equity smiles well and give conditions under which it is free of arbitrage [2].

To show a fit, we generated a 30-day "market" smile from a **Heston** stochastic volatility model, added ±0.2 vol-point noise, and fitted SVI by least squares.

![Fitted raw SVI curve through 30-day implied volatility quotes](images/m03-svi-fit.png "The five-parameter SVI curve passes within about 0.1 vol points of every Heston-generated quote. At-the-money 30-day volatility comes out at about 17.0%.")

The largest error between the fit and the underlying Heston smile was about **0.10 vol points**, and the fitted ρ was close to −1, reflecting a steep put wing.

## Where skew comes from: three model families

**Stochastic volatility (Heston).** Heston lets variance follow its own random, mean-reverting process, correlated with the price [3]. With negative correlation, volatility rises when the price falls, which lifts low-strike implied volatility. The model produces skew that **flattens with expiry**, because variance mean-reverts over longer horizons.

![Heston implied volatility smiles at 30, 91 and 365 days](images/m03-heston-term.png "The same Heston parameters give a steep 30-day smile and a much flatter one-year smile. Real index surfaces show this pattern too.")

**Jumps (Merton).** Merton added sudden jumps to the price process [4]. Jumps steepen **short-dated** smiles sharply, because a single gap matters most when there is little time for diffusion. That matches the steep short-dated put skew in index options, which pure stochastic volatility struggles to reproduce.

**Local volatility (Dupire).** Dupire showed that one volatility function of price and time, σ(S, t), can reproduce every vanilla quote exactly [5]. It is ideal for pricing exotics consistently with vanillas, but its dynamics are unrealistic: it tends to predict that the smile moves the wrong way when spot moves.

> **Key point.** No single model is right. Practitioners fit SVI or similar curves for quoting and risk, use stochastic volatility for how the surface evolves, and add jumps for short-dated wings [1] [6].

## Static arbitrage checks

A fitted surface is only usable if it cannot be arbitraged with vanilla options.

- **Butterfly arbitrage.** The implied risk-neutral density must be non-negative at every strike. Gatheral and Jacquier express this as a function g(k) built from w and its first two derivatives; g(k) must be at least zero.
- **Calendar arbitrage.** Total implied variance w(k, T) must not fall as expiry lengthens at the same k. Otherwise a calendar spread would have negative cost.

![Density test and calendar test applied to the three fitted SVI slices](images/m03-arb-checks.png "Left: g(k) stays above zero for each slice, so the implied densities are valid. Right: total variance rises with expiry at every strike tested, so no calendar arbitrage.")

For our three fitted slices, the minimum g(k) was about **0.37**, comfortably positive, and total variance increased with expiry at every strike tested.

> **Worked example.** At-the-money (k = 0) on the 30-day slice, SVI gives total variance w ≈ 0.00236. Divide by T = 30/365 and take the square root: √(0.00236 ÷ 0.0822) ≈ 0.170, or 17.0% implied volatility.

## Using a surface in practice

- **Relative value.** A quote that sits well off the fitted curve is either a data error or an opportunity. Check the bid-ask spread first: wide quotes often explain the gap.
- **Consistent Greeks.** Greeks computed from a smooth surface avoid jumps between strikes that confuse hedging.
- **Sticky strike versus sticky delta.** How you assume the surface moves when spot moves changes your delta. Index desks often find reality between the two [6].
- **Model risk.** Wings beyond the last liquid strike are pure extrapolation. Treat their prices and Greeks with suspicion.

> **Warning.** Retail platforms often interpolate implied volatility linearly between strikes and expiries. That can create small arbitrage violations and misleading wing prices. If a deep out-of-the-money option looks cheap on screen, check the surface, not just the quote.

> **Australian note.** ASX single-stock option chains often have only a handful of liquid strikes per expiry. Fitting a five-parameter model to four quotes is over-fitting. With sparse data, use simpler shapes (level, slope and curvature) and borrow skew structure from more liquid markets with care.

> **Try it.** Open the SVI smile explorer in this level's tools. Move ρ from −0.3 to −0.9 and watch the put wing steepen. Then increase b until the density test fails and note which parameter combination caused it.

## Summary

- Professionals fit a model surface to price consistently, compute smooth Greeks and spot outliers.
- Raw SVI describes one expiry's total variance with five parameters; our fit matched a Heston smile within about 0.1 vol points.
- Heston produces skew that flattens with expiry; jumps steepen short-dated smiles; local volatility fits every quote but moves unrealistically.
- A usable surface must pass the butterfly (density) and calendar tests.
- Sparse markets call for simpler shapes, not more parameters.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [SVI smile explorer](../tools/svi-smile-explorer.html)

## Sources

1. Jim Gatheral, *The Volatility Surface: A Practitioner's Guide (Wiley, 2006)*, <https://www.wiley.com/en-us/The+Volatility+Surface%3A+A+Practitioner%27s+Guide-p-9780471792512> (accessed 17 December 2026).
2. Gatheral and Jacquier (Quantitative Finance, 2014; arXiv 1204.0646), *Arbitrage-free SVI volatility surfaces*, <https://arxiv.org/abs/1204.0646> (accessed 17 December 2026).
3. Steven L. Heston (Review of Financial Studies, 1993), *A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency Options*, <https://doi.org/10.1093/rfs/6.2.327> (accessed 17 December 2026).
4. Robert C. Merton (Journal of Financial Economics, 1976), *Option pricing when underlying stock returns are discontinuous*, <https://doi.org/10.1016/0304-405X(76)90022-2> (accessed 17 December 2026).
5. Bruno Dupire (Risk, 1994), *Pricing with a Smile*.
6. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew (2014)*, <https://www.amazon.com/Trading-Volatility-Correlation-Term-Structure/dp/1461108756> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
