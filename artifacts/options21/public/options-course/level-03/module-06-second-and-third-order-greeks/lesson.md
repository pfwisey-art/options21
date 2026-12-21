# Module 6: Second and third order Greeks

*Level 3: The Greeks · Module 6 of 9 · US listed options · about 19 minutes*

How delta, gamma and vega themselves change as volatility and time move: vanna, volga (vomma), charm and veta—their role in volatility smiles and dealer hedging flows—plus when a retail trader can safely ignore speed, colour, zomma and ultima.

**Learning objectives.** By the end of this module you will be able to:

- Interpret vanna, volga (vomma), charm and veta and know where each peaks across strikes
- Explain why positive volga makes out-of-the-money wings worth more under stochastic volatility than flat-vol models predict
- Describe how dealer vanna and charm hedging flows can reinforce market moves near expiry
- Define speed, colour, zomma and ultima and judge when a retail trader needs them

**Watch:** [Vanna, volga and charm (animated explainer, 88 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Why second and third order Greeks exist

Delta, gamma, theta and vega assume only one input moves at a time. In real markets, share price, implied volatility and time move together: a sharp sell-off usually brings a spike in IV, and every passing day reshapes the delta and vega curves. **Second-order** and **third-order Greeks** measure how the primary Greeks themselves change when another input moves [1][2].

You do not need to memorise their formulas to trade well, but knowing what **vanna**, **volga** and **charm** do explains two phenomena every US options trader sees on screen: why out-of-the-money wings trade above flat-volatility prices, and why dealer hedging flows can accelerate or dampen moves near expiry.

## Vanna: skew trades and dealer hedging flows

**Vanna** is a cross-derivative with two identical readings: the change in **delta** per +1 vol point rise in IV (∂delta/∂σ), and the change in **vega** per US$1 rise in the share price (∂vega/∂S) [1]. Calls and puts at the same strike have the same vanna.

![Vanna peaks on out-of-the-money wings](images/m06-vanna.png "Vanna of an XYZ 100 option across share prices at 14, 60 and 180 days. It is near zero at the money and peaks on the out-of-the-money and in-the-money wings around 20–30 delta.")

> **Worked example.** A 60-day XYZ 110 call (stock 100, IV 25%, r = 4%, illustrative) has delta **0.205** and vanna **+0.0105** per vol point. If IV jumps +10 vol points from 25% to 35% with the stock unchanged, full revaluation lifts delta to **0.290**—about a 8-share-per-contract jump in directional exposure without the stock moving a cent.

Vanna matters in two practical ways:

- **Skew trades.** A risk reversal (long an OTM call, short an OTM put) has opposite-sign vanna on the two wings, so its vega changes as the stock moves: it gains vega on a rally and loses vega on a sell-off. Market makers price equity skew partly to compensate for the cost of managing vanna when spot and volatility are negatively correlated [3].
- **Dealer hedging flows.** Suppose customers buy downside SPY or SPX puts, leaving dealers short those puts. When the market falls and VIX rises together, higher IV pushes OTM put deltas closer to −0.50 (vanna) at the same time the price drop does (gamma). Dealers must sell extra shares or futures to stay delta neutral, which can add selling pressure. When volatility later subsides during a calm rally, vanna shrinks those put deltas back towards zero, prompting dealers to buy back hedges [2].

## Volga (vomma): why wing options trade above flat-vol prices

**Volga** (also called **vomma**) is the change in vega for a +1 vol point rise in IV (∂vega/∂σ = ∂²V/∂σ²) [1]. Long options have positive volga; short options have negative volga. Like vanna, volga is near zero at the money (where option price is almost linear in IV) and peaks on the out-of-the-money wings.

![Volga (vomma): why wing options are convex in volatility](images/m06-volga.png "Left: volga of a 60-day XYZ 100 option peaks on the wings and vanishes at the money. Right: the 115 call's value curves upward against IV. Averaging its value at 15% and 35% IV gives US$0.72—far above its US$0.48 value at a flat 25% IV.")

> **Worked example.** Take the 60-day XYZ 115 call (15% out of the money, illustrative). At a flat 25% IV it is worth **US$0.48** per share. Now suppose volatility is uncertain—equally likely to be 15% (value US$0.03) or 35% (value US$1.42), still averaging 25%. The average value is **US$0.72**, a **51% premium** over the flat-vol price. That bonus comes directly from positive volga (convexity in volatility).

This is why real volatility surfaces curve upward at both wings—creating the smile you studied in Level 2. Because future volatility is itself volatile ("vol of vol"), a flat-vol Black-Scholes model underprices wing options. The **vanna-volga** method used on FX and equity desks adds explicit vanna and volga charges to flat-vol prices to match market smiles [3]. Conversely, traders who sell cheap far-OTM wings (such as wide iron condors) are **short volga**: if IV spikes, their negative vega grows larger right when volatility is moving against them.

## Charm (delta decay) and veta (vega decay)

Two second-order time Greeks track how delta and vega drift simply because another day has passed [1]:

- **Charm** (delta decay, ∂delta/∂t) is the change in delta per calendar day. As expiry nears, out-of-the-money deltas bleed towards 0 and in-the-money deltas pull towards ±1. Charm is modest with 60 days left, then spikes in the final week just in or out of the money: on a 7-day XYZ 105 call (stock 100), charm is **−0.016** per day, meaning 100 contracts lose 160 shares of delta overnight even if XYZ never moves.
- **Veta** (vega decay, ∂vega/∂t) is the change in vega per calendar day. Because ATM vega scales with √T, veta is negative for long options and grows more negative as expiry approaches.

![Charm (delta decay) and veta (vega decay)](images/m06-charm-veta.png "Left: charm of an XYZ 100 call peaks sharply just above and below the strike at 7 days to expiry. Right: veta is most negative at the money and near expiry, where vega is shrinking fastest.")

On monthly and daily SPX expirations, charm drives steady mechanical re-hedging by dealers as near-the-money options decay towards 0 or 1 delta—one reason quiet expiration afternoons often drift gently around heavily traded strikes ("pinning") unless new news hits the tape [2].

## Third-order Greeks: speed, colour, zomma and ultima

Four **third-order Greeks** measure how gamma and volga themselves change [1]:

| Greek | Measures | Peaks where | When it matters |
|---|---|---|---|
| **Speed** | Change in gamma per US$1 move (∂gamma/∂S) | Near expiry, just off the strike | High-gamma 0DTE books where gamma shifts rapidly as price moves |
| **Colour** | Change in gamma per day (∂gamma/∂t) | At the money, near expiry | Managing gamma explosion heading into the final week |
| **Zomma** | Change in gamma per +1 vol point (∂gamma/∂σ) | At the money (negative) and wings (positive) | Long-gamma traders checking whether an IV drop will boost ATM gamma |
| **Ultima** | Change in volga per +1 vol point (∂volga/∂σ) | Far OTM wings | Exotic and vol-of-vol trading desks |

![Third-order Greeks on a 30-day XYZ 100 call](images/m06-third-order.png "Speed, colour, zomma and ultima for a 30-day XYZ 100 call across share prices (illustrative). All four oscillate sharply around the strike and shrink quickly further out in time.")

### When a retail trader can safely ignore them

For a retail trader running defined-risk spreads, covered calls, collars or modest multi-leg portfolios, **you do not need to track speed, colour, zomma or ultima on a daily dashboard** [4]. Here is why:

1. They are local approximations designed for institutional market makers who hedge thousands of strikes continuously.
2. If you want to know how your portfolio's delta, gamma or P&L will behave after a 5% drop and a 10-point IV jump, **full revaluation** (Module 7 and Module 9) gives the exact answer in one click, automatically capturing every second-order, third-order and higher-order term without approximation error.

Learn **vanna**, **volga** and **charm** so you understand why wing options behave the way they do and why dealer flows matter. Leave the third-order zoo to market-making software and rely on scenario revaluation for your own book.

> **Try it.** Open the [Greeks explorer](../tools/greeks-explorer.html) and inspect **vanna**, **volga**, **charm**, **veta**, **speed**, **colour**, **zomma** and **ultima** across share prices and expiries.

## Summary

- **Vanna** (∂delta/∂σ = ∂vega/∂S) peaks on OTM wings and explains how IV shifts alter delta and drive dealer hedging flows.
- **Volga** (∂vega/∂σ) peaks on OTM wings; because wing values are convex in IV, uncertain volatility raises wing prices above flat-vol Black-Scholes.
- **Charm** (∂delta/∂t) accelerates near expiry just off the strike, driving mechanical hedge unwinds; **veta** tracks daily vega decay.
- **Speed, colour, zomma and ultima** are third-order derivatives of gamma and volga; retail traders should understand their names but rely on full revaluation for scenario risk.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer (second and third order)](../tools/greeks-explorer.html)

## Sources

1. Espen Gaarder Haug, *The Complete Guide to Option Pricing Formulas, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/the-complete-guide-to-option-pricing-formulas-9780071389976-usa> (accessed 17 December 2026).
2. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/shop/general-finance-investments/dynamic-hedging-managing-vanilla-and-exotic-options-p-9780471152804> (accessed 17 December 2026).
3. Antonio Castagna and Fabio Mercurio, *The Vanna-Volga Method for Implied Volatilities, Risk, January 2007*, <https://www.deriscope.com/docs/The_Vanna_Volga_method_for_implied_volatilities_Castagna_Mercurio_2007.pdf> (accessed 17 December 2026).
4. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)* (ISBN 978-1-118-41673-0).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
