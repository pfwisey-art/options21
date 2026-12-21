# Module 3: Butterflies and condors

*Level 6: Volatility and time strategies · Module 3 of 8 · US listed options · about 19 minutes*

The 1-2-1 butterfly and its four-strike cousin the condor: long and short, call, put and iron versions, broken-wing, skip-strike and unbalanced variants, and how to choose wing width.

**Learning objectives.** By the end of this module you will be able to:

- Build call, put and iron butterflies and condors and calculate maximum profit, maximum loss and break-evens
- Explain why a long butterfly is short volatility with defined risk
- Design broken-wing and skip-strike variants that remove risk on one side
- Choose wing width and strike placement from the expected move

**Watch:** [The butterfly family (animated explainer, 85 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## The 1-2-1 structure

A **butterfly** combines three equally spaced strikes in a 1:2:1 ratio: buy one lower strike, sell two middle strikes, buy one upper strike, all the same type and expiry. It profits most if the underlying finishes exactly at the middle strike, called the **body**; the outer strikes are the **wings** [1].

Think of it as two vertical spreads back to back: a long 590/600 call spread (bullish) plus a short 600/610 call spread (bearish). Below 590 both expire worthless; above 610 they cancel. Only between the wings does the position have value, peaking at the body [2].

All examples in this module use SPY at **US$600**, 30 days to expiry, 18% implied volatility and a 4% rate (Black-Scholes values, illustrative, not market data).

| Leg | Strike | Price | Quantity |
|---|---|---|---|
| Buy call | 590 | 19.11 | 1 |
| Sell call | 600 | 13.34 | 2 |
| Buy call | 610 | 8.84 | 1 |
| **Net debit** | | **1.27 (US$127)** | |

- **Maximum profit** = wing width − debit = 10 − 1.27 = **8.73 (US$873)**, at exactly 600.
- **Maximum loss** = the debit, **US$127**, below 590 or above 610.
- **Break-evens** = 590 + 1.27 = **591.27** and 610 − 1.27 = **608.73**.

![Long call butterfly](images/m03-call-fly.png "A tent-shaped payoff: maximum profit at the body, maximum loss beyond either wing. Before expiry (dashed) the curve is much flatter.")

A **put butterfly** with the same strikes costs almost exactly the same (1.28 here): by put-call parity, a call butterfly and a put butterfly at the same strikes and expiry have the same payoff and must be priced alike, apart from rounding and early-exercise features [3].

## Why a long butterfly is short volatility

The long butterfly is a debit trade, but it is a **short-volatility** position. It is short two at-the-money options and long two out-of-the-money options, so near the body it is short gamma and short vega, and it earns positive theta as long as the price stays near the middle. A rise in implied volatility, or a large move, hurts it [4].

That makes the butterfly a way to sell volatility with a tiny, fixed maximum loss. You give up probability in exchange: the full profit needs a precise finish.

## Iron butterflies and iron condors

An **iron** structure builds the same payoff from both puts and calls, opened for a **credit**:

- **Iron butterfly**: sell the at-the-money straddle and buy an out-of-the-money put and call as wings [5].
- **Iron condor**: sell an out-of-the-money strangle and buy further out-of-the-money wings.

| | Iron butterfly 580/600/620 | Iron condor 570/580/620/630 |
|---|---|---|
| Legs | Buy 580 put, sell 600 put and 600 call, buy 620 call | Buy 570 put, sell 580 put, sell 620 call, buy 630 call |
| Credit | 14.97 (US$1,497) | 4.20 (US$420) |
| Maximum loss | 20 − 14.97 = 5.03 (US$503) | 10 − 4.20 = 5.80 (US$580) |
| Break-evens | 585.03 and 614.97 | 575.80 and 624.20 |
| Profit zone | Peak at 600 | Plateau from 580 to 620 |

![Iron butterfly and iron condor](images/m03-iron-pair.png "The iron butterfly collects more but needs a pin near 600; the iron condor collects less but keeps the full credit anywhere between its short strikes.")

Because only one side of an iron condor can lose at expiry, the Cboe Margin Manual sets the requirement for a short iron condor equal to the maximum potential loss of one side, not the sum of both [6]. That is why iron condors are the standard way small accounts harvest the volatility risk premium.

A **long condor** with calls (buy 580, sell 590, sell 610, buy 620) has the same shape as the iron condor but is opened for a debit, here 3.70, with a maximum profit of 6.30 between 590 and 610 [7].

> **Key point.** Long call butterfly, long put butterfly and short iron butterfly at the same strikes are the same position economically. Differences come from the credit or debit, early-exercise rights and which legs are more liquid. The same holds for long condors and iron condors.

## Short butterflies and reverse iron condors

Reversing every leg turns these into **long-volatility** structures with capped profit. A **short call butterfly** collects 1.27 and keeps it if SPY finishes beyond either wing, losing up to 8.73 at 600 [8]. A **reverse iron condor**, which OIC calls a long condor, pays 4.20 and makes up to 5.80 if SPY breaks out of the 580-620 range [9]. These are cheaper than straddles but cap the reward; they suit a breakout view when implied volatility is low.

## Broken wings, skip strikes and unbalanced variants

The symmetric butterfly risks the same on both sides. Moving one wing further away creates a **broken-wing butterfly**, also called a **skip-strike butterfly** because it skips a strike on one side.

![Broken-wing call butterfly](images/m03-bwb.png "Moving the upper wing from 610 to 615 turns the debit into a 0.52 credit. There is now no loss below 590; the risk has moved above 615.")

For the 590/600/615 call broken-wing butterfly:

- **Credit** 0.52 (US$52), kept if SPY finishes below 590.
- **Maximum profit** 10 + 0.52 = **10.52 (US$1,052)** at 600.
- **Maximum loss** (15 − 10) − 0.52 = **4.48 (US$448)** above 615.
- **Break-even** 610.52, the only one.

Other common variants:

- **Unbalanced (ratio) butterflies**: for example 1:3:2, which changes how much risk sits on each side for a given credit.
- **Put broken-wing butterflies**: the same idea below the market, popular as a bullish-leaning income trade on indices.
- **Butterfly ladders**: several butterflies at adjacent bodies, which flatten the peak into a condor-like plateau.

> **Warning.** A broken wing does not remove risk; it moves it. The 590/600/615 structure is risk-free on a fall but loses up to US$448 on a rally beyond 615. Always check the far side before trading for a credit.

## Time, patience and wing width

Butterflies make money slowly. With 30 days to go, the profit curve is almost flat: the body's time value decays only gradually, and the peak forms only in the final week [4].

![Butterflies reward patience](images/m03-fly-time.png "With 30 or 20 days left, the butterfly barely profits even at 600. The tent shape appears in the last days, when gamma and pin risk are highest.")

That creates a trade-off. Most of a butterfly's profit arrives late, when gamma, pin risk and assignment risk are greatest. Many traders take profits at 25% to 50% of the maximum, rather than holding for the last few points.

**Choosing wing width:**

- **Narrow wings** (5 to 10 points on SPY) are cheap and precise: high reward-to-risk, low probability. Useful as a target-price bet.
- **Wide wings** (around the expected move, here roughly ±31 points for 30 days) cost more but profit over a wider range: lower reward-to-risk, higher probability.
- **Anchor width to the expected move**, not to habit. A rule of thumb many traders use is to place iron condor short strikes near the 1 SD expected move and wings 5 to 10 points beyond.

> **Try it.** In the [volatility strategy simulator](../tools/volatility-strategy-simulator.html), load the butterfly preset and move the days-to-expiry slider to watch the tent form.

> **Australian note.** SPX and XSP butterflies and condors are European-style and cash-settled, so there is no early assignment and no stock delivery at expiry, which is helpful when the US close falls at 5:00 am AWST in December. Cboe also allows limited-risk spreads made entirely of European-style, cash-settled index options expiring together to be carried in a cash account [10].

## Summary

- A butterfly is 1:2:1 across three equally spaced strikes: maximum profit at the body, maximum loss beyond the wings.
- Long butterflies and condors, and short iron butterflies and condors, are defined-risk short-volatility positions; reverse them for capped long volatility.
- Iron condor margin under Reg T is the maximum loss on one side, because both sides cannot lose at expiry.
- Broken-wing (skip-strike) butterflies move risk to one side and can be opened for a credit.
- Profits accrue late; choose wing width from the expected move and take profits before the final days.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Long call butterfly](card-long-call-butterfly.html)
- [Strategy card: Long put butterfly](card-long-put-butterfly.html)
- [Strategy card: Iron butterfly](card-iron-butterfly.html)
- [Strategy card: Long call condor](card-long-call-condor.html)
- [Strategy card: Iron condor](card-iron-condor.html)
- [Strategy card: Broken-wing call butterfly](card-broken-wing-butterfly.html)
- [Strategy card: Short call butterfly](card-short-call-butterfly.html)
- [Strategy card: Reverse iron condor](card-reverse-iron-condor.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Options Industry Council, *Long Call Butterfly*, <https://www.optionseducation.org/strategies/all-strategies/long-call-butterfly> (accessed 17 December 2026).
2. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
3. Options Industry Council, *Long Put Butterfly*, <https://www.optionseducation.org/strategies/all-strategies/long-put-butterfly> (accessed 17 December 2026).
4. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
5. Options Industry Council, *Short Iron Butterfly*, <https://www.optionseducation.org/strategies/all-strategies/short-iron-butterfly> (accessed 17 December 2026).
6. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
7. Options Industry Council, *Long Call Condor*, <https://www.optionseducation.org/strategies/all-strategies/long-call-condor> (accessed 17 December 2026).
8. Options Industry Council, *Short Call Butterfly*, <https://www.optionseducation.org/strategies/all-strategies/short-call-butterfly> (accessed 17 December 2026).
9. Options Industry Council, *Long Condor (long iron condor)*, <https://www.optionseducation.org/strategies/all-strategies/long-iron-condor> (accessed 17 December 2026).
10. Cboe Global Markets, *Strategy-based Margin*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
