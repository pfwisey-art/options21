# Module 6: Ratio spreads, backspreads, ladders and broken-wing butterflies

*Level 5: Vertical and directional spreads · Module 6 of 8 · US listed options · about 21 minutes*

Ratio spreads, backspreads, ladders and broken-wing butterflies: structures that buy and sell unequal numbers of options, where the payoff, the danger zone, the volatility exposure and the margin all change.

**Learning objectives.** By the end of this module you will be able to:

- Construct 1x2 ratio spreads, backspreads, ladders and broken-wing butterflies and draw their payoffs
- Identify each structure's danger zone and maximum loss
- Relate each structure's vega and theta to a volatility view
- Calculate the Reg T requirement when short options exceed long options

**Watch:** [Unbalanced spreads (animated explainer, 78 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Unbalancing the legs

A vertical buys one option and sells one. This module removes that balance. A **ratio spread** sells more options than it buys, usually two for one (a **1x2**). A **backspread** does the reverse: it sells one and buys two further out of the money. A **ladder** (sometimes called a Christmas tree) sells options at two different strikes against one bought option. A **broken-wing butterfly** is a butterfly whose two wings have different widths, so its risk sits on one side only.

Each of these reshapes the payoff in a different way, and three of them (ratios and ladders) leave a short option **uncovered**, so their risk is no longer defined. The OIC describes the 1x2 call ratio spread as "a bull call spread and a naked call", and the call backspread as "a bear call spread and a long call" [1][2].

![Seven unbalanced structures](images/m06-seven-structures.png "Expiry P&L for seven structures on XYZ at US$100, 45 days (illustrative prices). Ratios and ladders have an open loss beyond the short strikes; backspreads profit from large moves in one direction; the broken-wing butterfly caps its loss on both sides but not equally.")

All examples use the Level 5 teaching stock, XYZ at US$100, 45 days, skewed implied volatility (illustrative, not market data).

## The 1x2 call ratio spread

Buy 1 XYZ 100 call at 3.74 and sell 2 XYZ 110 calls at 0.52 each. Net debit = 3.74 − 1.04 = **2.70** (US$270).

| XYZ at expiry | P&L per spread |
|---|---|
| 100 or below | −US$270 |
| 105 | +US$230 |
| 110 | **+US$730** (maximum) |
| 117.30 | US$0 (upper break-even) |
| 125 | −US$770 |

- Break-evens: lower = 100 + 2.70 = **US$102.70**; upper = 110 + (10 − 2.70) = **US$117.30**
- Maximum profit **US$730** at US$110; maximum loss below US$100 is the US$270 debit; above US$117.30 the loss is **unlimited**

![The ratio spread's danger zone](images/m06-danger-zone.png "The 100/110 call ratio spread peaks at US$110. Above the upper break-even of US$117.30 (the danger zone) the uncovered short call loses US$100 for every US$1 XYZ rises. The T+0 curve is much flatter, which can hide the risk early in the trade.")

The position suits a view that XYZ will rise slowly to about US$110 and stall. The OIC says the trader "is ideally hoping for a slow rally up to the strike where they have sold two calls or a sharp fall in implied volatility" [1]. At entry the position is long delta (+27), short vega (−1.27 per IV point) and slightly negative theta, so time helps only once XYZ moves towards 110.

> **Warning.** The **danger zone** is beyond the upper break-even. Because the T+0 curve is flat, a fast rally early in the trade loses much less than the expiry line suggests, and traders sometimes wait too long to act. Decide your exit before you enter, for example "close or hedge if XYZ closes above 115".

## The put ratio spread

Buy 1 XYZ 100 put at 3.25 and sell 2 XYZ 90 puts at 0.72. Net debit **1.81** (US$181). Maximum profit (10 − 1.81) × 100 = **US$819** at US$90; break-evens **US$98.19** and **US$81.81**; below US$81.81 the loss grows by US$100 for each US$1 fall, up to **US$8,181** if XYZ went to zero. The skew (Module 5) makes the 90 puts relatively expensive, so put ratio spreads are often cheap to open. It also means the extra short put is sold into the part of the curve that steepens when markets fall.

## Backspreads: the ratio reversed

Sell 1 XYZ 100 call at 3.74 and buy 2 XYZ 110 calls at 0.52: a **credit of 2.70**. This is exactly the opposite of the ratio spread, so its P&L is the ratio spread's P&L turned upside down.

| XYZ at expiry | Call backspread P&L |
|---|---|
| 100 or below | +US$270 (keep the credit) |
| 110 | **−US$730** (maximum loss) |
| 117.30 | US$0 |
| 125 | +US$770 |

A backspread wants a **big move** in its direction or a **rise in implied volatility**: at entry the call backspread is long vega (+1.27), the opposite of the ratio spread. The OIC notes that the initial cost "is rather low, and may even earn a credit, but the upside potential is unlimited" [2]. The cost is the **valley** between the strikes: if XYZ drifts slowly to 110, the backspread loses its maximum.

The **put backspread** sells 1 XYZ 100 put at 3.25 and buys 2 XYZ 90 puts at 0.72, a credit of **1.81**. Maximum loss **US$819** at US$90; break-evens US$98.19 and US$81.81; it profits from a sharp fall. Because the credit is kept if XYZ rises, a put backspread is often used as a low-cost crash hedge, a use developed in Level 8.

## Ladders

A **call ladder** buys 1 XYZ 100 call (3.74), sells 1 XYZ 105 call (1.59) and sells 1 XYZ 110 call (0.52): net debit **1.63**. Think of it as a bull call spread 100/105 funded partly by selling the 110 call.

- Maximum profit (5 − 1.63) × 100 = **US$337**, anywhere between US$105 and US$110
- Break-evens **US$101.63** and **US$113.37**
- Above US$113.37 the uncovered 110 call loses US$100 per US$1 rise, without limit

Compared with the 1x2 ratio spread, the ladder has a **flat top** across a range instead of a single peak, but a smaller maximum profit. The **put ladder** is the mirror image: buy the 100 put (3.25), sell the 95 put (1.57) and sell the 90 put (0.72), a net **credit of 0.96**. It keeps US$96 if XYZ is above US$100, makes up to **US$404** between US$90 and US$95, breaks even at US$99.04 and US$85.96, and loses heavily below US$85.96 (up to US$8,596).

## The broken-wing butterfly

A call butterfly buys one lower call, sells two middle calls and buys one upper call, with equal wing widths. Move the upper wing further out and you have a **broken-wing butterfly**: buy 1 XYZ 100 call (3.74), sell 2 XYZ 105 calls (1.59 each), buy 1 XYZ 115 call (0.13). Net debit **0.69**.

| XYZ at expiry | P&L |
|---|---|
| 100 or below | −US$69 (the debit) |
| 105 | **+US$431** (maximum) |
| 109.31 | US$0 (upper break-even) |
| 115 or above | **−US$569** (maximum loss = extra 5 points of width + debit) |

Unlike the ratio spread and ladder, the broken-wing butterfly has **no uncovered option**: the 115 call caps the upside loss. It gives a cheap, directional target trade with risk on one side only, and it is short vega (−7.74) and earns theta (+1.91 a day) while XYZ is near 105.

## Greeks and volatility

![Greeks at entry](images/m06-greeks.png "Position Greeks per structure at XYZ US$100. Ratio spreads and ladders are short vega and (mostly) collect theta; backspreads are long vega and pay theta; the broken-wing butterfly is the most short-vega of the group.")

- **Short volatility:** ratio spreads, ladders and broken-wing butterflies profit when implied volatility falls and (once the price is in the profit zone) from time passing.
- **Long volatility:** backspreads profit from a volatility rise and suffer from time decay when the price sits in the valley.

## Margin: the extra short option

Under the strategy-based rules, a short option is only given spread treatment if it is matched by a long option of the same type, and the long leg must expire with or after the short [3]. In a 1x2 ratio spread or a ladder, one short option is unmatched, so it is margined as **uncovered**: for equity options, 100% of the premium plus 20% of the underlying value less the out-of-the-money amount, with a minimum of the premium plus 10% of the underlying (calls) or 10% of the strike (puts) [3].

![Margin of unbalanced structures](images/m06-margin.png "Reg T cash required (gold) against a portfolio-margin style estimate (teal). Ratio spreads and ladders need thousands of dollars because of the uncovered option; backspreads and the broken-wing butterfly need only about their maximum loss.")

| Structure (XYZ) | Reg T cash needed | PM-style estimate |
|---|---|---|
| Call ratio 1x2 | US$1,322 | US$259 |
| Put ratio 1x2 | US$1,253 | US$167 |
| Call backspread | US$730 | US$118 |
| Put backspread | US$819 | US$126 |
| Call ladder | US$1,215 | US$399 |
| Put ladder | US$1,168 | US$276 |
| Broken-wing butterfly | US$569 | US$334 |

The portfolio-margin estimates are today's worst theoretical loss over a ±15% move, which can understate the loss at expiry for positions that lose most in the valley, such as backspreads. Brokers may require higher amounts, and many require a higher options approval level for any position with an uncovered short option [4].

> **Try it.** In the Multi-leg P&L simulator, load the 1x2 call ratio spread and move the days slider towards expiry. Then use the Spread margin calculator to see how the uncovered call changes the requirement.

## Strategy cards

| Strategy | Construction | Outlook | Net | Max loss | Wants IV to |
|---|---|---|---|---|---|
| Call ratio spread 1x2 | Buy 1 call, sell 2 higher calls | Mildly bullish, capped | Debit or small credit | Unlimited above | Fall |
| Put ratio spread 1x2 | Buy 1 put, sell 2 lower puts | Mildly bearish | Debit or small credit | Large below | Fall |
| Call backspread | Sell 1 call, buy 2 higher calls | Sharply bullish | Credit or small debit | Between strikes | Rise |
| Put backspread | Sell 1 put, buy 2 lower puts | Sharply bearish | Credit or small debit | Between strikes | Rise |
| Call ladder | Buy 1 call, sell 1 higher, sell 1 higher again | Mildly bullish | Low debit | Unlimited above | Fall |
| Put ladder | Buy 1 put, sell 1 lower, sell 1 lower again | Mildly bearish | Low debit or credit | Large below | Fall |
| Broken-wing butterfly | Unequal-width butterfly | Directional target | Credit or small debit | One wing only | Fall |

## Summary

- Unbalanced structures buy and sell unequal numbers of options: ratio spreads and ladders sell more than they buy, backspreads buy more than they sell [1].
- A 1x2 ratio spread profits most at the short strike but has a danger zone beyond its far break-even where the uncovered option loses without a cap (unlimited for calls, large for puts).
- Backspreads are the reverse: low cost, profit from a large move or rising IV, and lose most if the price drifts to the long strikes [2].
- Ladders have a flat profit top between the two short strikes and open risk beyond the far short strike; broken-wing butterflies cap the risk on both sides but not equally.
- Ratio spreads and ladders carry an uncovered short option, margined under the 20% uncovered rule, so they tie up far more capital than their small entry cost suggests [3].

## Strategy cards in this module

Each strategy below has a full 10-point strategy card: outlook, construction and complex order, payoff with T+0 and mid-life curves, maximum profit and loss, Greeks, volatility and time, assignment risks, Reg T and portfolio margin, trade management, and a worked US example.

- [Call ratio spread (1x2) strategy card](card-call-ratio-spread.html)
- [Put ratio spread (1x2) strategy card](card-put-ratio-spread.html)
- [Call backspread (1x2) strategy card](card-call-backspread.html)
- [Put backspread (1x2) strategy card](card-put-backspread.html)
- [Call ladder (Christmas tree) strategy card](card-call-ladder.html)
- [Put ladder strategy card](card-put-ladder.html)
- [Broken-wing call butterfly (directional) strategy card](card-broken-wing-butterfly.html)

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html)
- [Spread margin calculator](../tools/spread-margin-calculator.html)

## Sources

1. Options Industry Council, *Short Ratio Call Spread (buy one call, sell two higher calls)*, <https://www.optionseducation.org/strategies/all-strategies/short-ratio-call-spread> (accessed 17 December 2026).
2. Options Industry Council, *Long Ratio Call Spread (call backspread)*, <https://www.optionseducation.org/strategies/all-strategies/long-ratio-call-spread> (accessed 17 December 2026).
3. Cboe Global Markets, *Margin Manual (strategy-based margin requirements, including spread maximum potential loss computation)*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
4. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
