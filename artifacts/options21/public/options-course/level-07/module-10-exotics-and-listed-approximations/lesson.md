# Module 10: Exotics and their listed approximations

*Level 7: Advanced and specialist structures · Module 10 of 10 · US listed options · about 16 minutes*

How institutional exotics — digitals, barriers, variance swaps and dispersion trades — work, and how listed US option spreads and strips replicate or approximate them.

**Learning objectives.** By the end of this module you will be able to:

- Approximate a cash-or-nothing digital option with a tight vertical spread and explain its pin/gamma risk
- Explain knock-in and knock-out barrier options and why their delta jumps near the barrier
- Describe how a 1/K²-weighted strip of listed OTM options replicates a variance swap (Demeterfi et al. 1999)
- Explain dispersion and correlation trading: why index implied volatility is lower than average component volatility

**Watch:** [Exotics, variance strips and dispersion (animated explainer, 99 seconds, MP4)](media/m10-animation.mp4) · [narration script](narration.md)

## Why study exotic options?

Over-the-counter exotic options — digitals, barriers, variance swaps and correlation swaps — are mostly traded between banks and hedge funds. Yet almost every exotic can be **understood, priced or approximated** using listed US options, and one of them (the variance-swap strip) is literally the formula that calculates the Cboe VIX [1] [2].

## Digitals (binaries) and tight vertical spreads

A **cash-or-nothing digital call** pays a fixed sum (say $200) if the underlying finishes above strike K at expiry, and $0 if it finishes below.

You can approximate a $200 digital at SPY 600 on any US options exchange with a **tight vertical call spread**: buy the 599 call and sell the 601 call (2-point width = $200 maximum payout).

![Approximating a digital option with a tight vertical spread](images/m10-digital-approx.png "Tightening the spread width turns a smooth vertical spread into a sharp step function — and makes gamma explosive right at 600.")

Notice two practical properties:

1. **Implied probability.** Ignoring discounting, the cost of a tight vertical spread divided by its width is approximately the **risk-neutral probability** of finishing above the midpoint strike (here about $103 ÷ $200 ≈ 51%).
2. **Pin and slippage risk.** Because the payout flips from $0 to $200 across just $2, bid-ask spreads and commissions absorb a large share of the return, and on physically settled SPY a close between 599 and 601 creates physical assignment risk. On European cash-settled SPX or XSP, settlement is clean.

## Barrier options

**Barrier options** add a path-dependent trigger level to a vanilla option:

- **Knock-out** (up-and-out, down-and-out): the option ceases to exist if the underlying touches the barrier before expiry. Because it can die early, it is cheaper than a vanilla option.
- **Knock-in** (up-and-in, down-and-in): the option only comes alive if the barrier is touched. Notice that **Knock-in + Knock-out = Vanilla option** at the same strike and barrier.

Listed traders encounter barriers inside structured notes, FX options and some leveraged certificates. The core risk lesson is **discontinuous hedging**: right next to a knock-out barrier, delta and gamma can flip violently as the option is one tick away from vanishing.

## Variance swaps and the 1/K² option strip

A **variance swap** is a forward contract on realised variance: at maturity it pays **(Realised Variance − Strike Variance) × Notional**, giving pure volatility exposure without the path-dependent delta-hedging error of a single straddle.

In a landmark 1999 paper, **Demeterfi, Derman, Kamal and Zou** proved that a variance swap can be **statically replicated** using a portfolio of listed out-of-the-money puts and calls across all strikes, weighted inversely by the **square of the strike (1 / K²)** [3] [2].

![Static replication of a variance swap: 1/K² strike weighting](images/m10-var-strip.png "Weighting OTM options by 1/K² keeps dollar gamma constant regardless of where the index moves — and gives downside puts much higher weight than upside calls.")

Because lower strikes receive larger 1/K² weight — and equity puts already trade at higher implied volatility (skew) — variance swap strikes trade above ATM implied volatility. **Cboe's VIX formula** is directly built on this 1/K² replication strip applied to 30-day SPX options [2].

## Dispersion and correlation trading

An equity index is a weighted basket of individual stocks. Its variance depends on two things: the **average volatility of its component stocks** and the **average pairwise correlation (ρ)** between them.

![Dispersion: how correlation links stock volatility to index volatility](images/m10-dispersion.png "When stock correlation is 0.35, 30%-volatility stocks combine into an 18%-volatility index; in a crash, correlation jumps toward 1 and index volatility catches up.")

Empirical research by **Driessen, Maenhout and Vilkov (2009)** documented a significant **correlation risk premium**: index implied volatility tends to price in higher average correlation than subsequently realised, because investors pay up for index puts as crash insurance.

Institutional **dispersion trades** harvest that gap by **selling index volatility** (SPX straddles or variance swaps) and **buying single-stock volatility** on a basket of the index's largest components. It performs well when stocks move independently (for example, during earnings season), and suffers severely during systemic panics when correlations suddenly spike toward 1.0.

## Summary

- A **tight vertical spread** approximates a digital option; its price divided by width gives the approximate risk-neutral probability of finishing in the money.
- **Barrier options** (knock-in + knock-out = vanilla) cut premium at the cost of discontinuous delta risk near the barrier.
- A **variance swap** is statically replicated by a **1/K²-weighted strip** of listed OTM puts and calls — the mathematical foundation of Cboe VIX.
- **Dispersion trading** sells rich index implied correlation against single-stock volatility, with severe tail risk when crash correlations surge toward 1.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m10-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Tight-vertical digital approximation](card-tight-vertical-digital.html)
- [Skew stress tool](../tools/skew-stress-tool.html)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
2. Cboe Global Indices, *Cboe Volatility Index (VIX) Methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf> (accessed 17 December 2026).
3. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
