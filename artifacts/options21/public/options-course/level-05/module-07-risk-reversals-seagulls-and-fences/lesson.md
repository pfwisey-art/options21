# Module 7: Risk reversals, seagulls and fences

*Level 5: Vertical and directional spreads · Module 7 of 8 · US listed options · about 19 minutes*

Risk reversals, seagulls and fences use the volatility skew to fund a directional view or partial protection, at the cost of risk on a short leg.

**Learning objectives.** By the end of this module you will be able to:

- Construct bullish and bearish risk reversals and explain how the skew affects their cost
- Build a seagull as a vertical spread funded by a short option on the other side
- Compare a fence with a collar and a protective put
- Identify the margin and assignment risks of the short legs in these structures

**Watch:** [Trading the skew (animated explainer, 69 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Funding a view with the skew

Module 5 showed that out-of-the-money puts on US stocks and indices are priced at higher implied volatility than out-of-the-money calls. The structures in this module **sell the rich side to pay for the cheap side**. A **risk reversal** sells an out-of-the-money put and buys an out-of-the-money call (or the reverse). A **seagull** funds a vertical spread by selling an option on the other side of the market. A **fence** protects shares with a put spread instead of a single put and sells a call to help pay for it. All three can be opened for little or no cash, and all three carry risk on a short leg.

Examples use XYZ at US$100, 45 days, skewed implied volatility: the 90 put trades at 0.72 (29.5% IV), the 110 call at 0.52 (22.5% IV). Prices are illustrative, not market data.

## The risk reversal

A **bullish risk reversal** sells 1 XYZ 90 put at 0.72 and buys 1 XYZ 110 call at 0.52, for a net **credit of 0.20** (US$20).

| XYZ at expiry | P&L |
|---|---|
| 0 | −US$8,980 |
| 85 | −US$480 |
| 90 to 110 | +US$20 (the credit) |
| 115 | +US$520 |
| 125 | +US$1,520 |

- Between the strikes nothing happens: you keep the small credit (or pay the small debit).
- Above 110 the long call gains US$100 for every US$1 rise, like owning 100 shares. Break-even on the upside: 110 + debit, or 110 − credit = **US$109.80**.
- Below 90 the short put loses US$100 for every US$1 fall, also like owning shares. The loss if XYZ went to zero is (90 + 0.20) × 100 = **US$8,980**.

![A bullish risk reversal](images/m07-risk-reversal.png "The risk reversal (gold) is flat between 90 and 110 and then behaves like 100 shares (grey dotted) beyond each strike, shifted by the strikes. It costs almost nothing to open but carries share-like downside below 90.")

At entry the position has delta of about **+27 shares**, small positive gamma, and vega close to zero (+0.09): the short put's vega roughly cancels the long call's. Its exposure to the **skew** is what matters: if the put skew steepens, the short put becomes more expensive and the position loses even if XYZ is unchanged.

The **bearish risk reversal** is the mirror: sell the 110 call and buy the 90 put, a net debit of 0.20. It profits from a fall below 90 and has unlimited risk above 110 from the uncovered call. Traders also quote "risk reversal" as a skew measure: the implied volatility of an out-of-the-money call minus that of an out-of-the-money put of similar delta. For XYZ that is 22.5% − 29.5% = **−7.0 volatility points**, a negative number typical of equity skew.

> **Key point.** A risk reversal is a directional position with share-like exposure outside the strikes, financed by the skew. It is not a defined-risk trade: the short option is uncovered, so the loss can be large, and for a short call, unlimited.

## The seagull

A bullish **seagull** buys a call spread and sells an out-of-the-money put to pay for part of it: buy 1 XYZ 100 call at 3.74, sell 1 XYZ 110 call at 0.52, sell 1 XYZ 90 put at 0.72. Net debit **2.50**, against **3.22** for the bull call spread alone.

- Maximum profit (10 − 2.50) × 100 = **US$750** at or above US$110
- Break-even 100 + 2.50 = **US$102.50**
- Between 90 and 100 the loss is the US$250 debit
- Below 90 the short put adds US$100 of loss per US$1 fall: **US$9,250** if XYZ went to zero

![A seagull](images/m07-seagull.png "The seagull (gold) follows the bull call spread (teal dashed) above 90, but below 90 the short put turns the small fixed loss into a large one.")

The bearish seagull is a bear put spread funded by a short call: buy the 100 put, sell the 90 put, sell the 110 call. On XYZ this costs **2.01**, makes up to **US$799** at or below 90, breaks even at **US$97.99**, and has unlimited risk above 110.

Seagulls suit a trader who is bullish to a target and would be content to buy the stock at the put strike. That is a big "if": the put strike is usually well below the market, and a fall that reaches it is often exactly when buying more feels hardest.

## The fence

A **fence** holds 100 shares and adds a **put spread** for partial protection plus a short call to help pay: own 100 XYZ at 100, buy 1 XYZ 95 put at 1.57, sell 1 XYZ 90 put at 0.72, sell 1 XYZ 110 call at 0.52. Net debit for the options **0.33**.

| XYZ at expiry | Shares only | Protective put 95 | Collar 95/105 | Fence |
|---|---|---|---|---|
| 80 | −US$2,000 | −US$657 | −US$498 | **−US$1,533** |
| 90 | −US$1,000 | −US$657 | −US$498 | **−US$533** |
| 95 | −US$500 | −US$657 | −US$498 | −US$533 |
| 100 | 0 | −US$157 | +US$2 | −US$33 |
| 110 or above | +US$1,000 or more | unlimited | +US$502 | **+US$967** |

![Fence compared with a collar](images/m07-fence.png "The fence (gold) loses at most US$533 between 95 and 90, but below 90 the short 90 put gives the protection back and losses grow again. The collar (violet) keeps its floor all the way down, but caps the upside at 105.")

- Maximum profit at or above 110: (110 − 100 − 0.33) × 100 = **US$967**
- Worst result inside the protected band, at 90: (90 − 100 − 0.33) × 100 = **−US$533**
- Below 90 the short put removes the protection: the loss if XYZ went to zero is **US$9,533**
- Break-even: **US$100.33**

The fence is cheaper than full protection and gives up less upside than a collar that sells a closer call, but it only protects against a **moderate** fall. Cboe's **CLLZ** index tracks a zero-cost put spread collar of this kind: it buys a 2.5% out-of-the-money put, sells a 5% out-of-the-money put and sells a call to finance the position (research notes, checked 17 December 2026).

## Skew funding compared

![Skew-funded structures](images/m07-skew-funded.png "Each structure sells a richer option to pay for a cheaper one. The funding reduces or removes the upfront cost, but the short leg determines where the risk sits.")

## Margin and assignment

- **Risk reversal and seagull:** the short put (or short call) is uncovered. Reg T requires the uncovered option's margin, 20% of the underlying plus premium less the out-of-the-money amount, plus any long option paid in full [1]. For the XYZ risk reversal that is about **US$1,052** of cash, even though the trade collects US$20.
- **Fence:** the shares are margined at 50% Reg T, and the long put is paid for; the short put is covered by the long put (a put spread) and the short call is covered by the shares. Cash needed is about **US$5,033** for 100 shares.
- **Assignment:** short puts can be assigned early when deep in the money, and the risk rises just after an ex-dividend date; short calls are most at risk just before an ex-dividend date [2]. If the short leg of a risk reversal or seagull is assigned, you end up long or short 100 shares with the other option still open, so check the resulting position and margin immediately.

> **Australian note.** A fence or risk reversal held overnight in Perth is exposed to US moves you cannot react to until the next session. Because the short put in these structures is uncovered (or removes protection), size them so a large gap down is survivable.

> **Try it.** In the Multi-leg P&L simulator, build the bullish risk reversal, then add a short call above 110 to turn it into a seagull-like payoff. Compare the margin in the Spread margin calculator.

## Strategy cards

| Strategy | Construction | Outlook | Net | Max loss |
|---|---|---|---|---|
| Risk reversal | Sell OTM put, buy OTM call (or reverse) | Strongly directional, skew view | Usually near zero | Large |
| Seagull | Call spread funded by a short put (or put spread funded by a short call) | Directional at low cost | Near zero | Large on short leg |
| Fence | Long shares with a put spread and short call | Partial protection | Near zero | Partial |

## Summary

- Risk reversals, seagulls and fences sell options priced rich by the skew to fund a directional view or partial protection.
- A bullish risk reversal sells an out-of-the-money put and buys an out-of-the-money call; it behaves like shares beyond the strikes and has large downside from the uncovered put.
- A seagull is a vertical spread funded by a short option on the other side: cheaper than the spread alone, with a capped profit and large risk beyond the short option.
- A fence protects shares only between the long put and the short put; below the short put, losses grow again.
- The short legs are uncovered in risk reversals and seagulls and are margined accordingly, and they carry early-assignment risk [1][2].

## Strategy cards in this module

Each strategy below has a full 10-point strategy card: outlook, construction and complex order, payoff with T+0 and mid-life curves, maximum profit and loss, Greeks, volatility and time, assignment risks, Reg T and portfolio margin, trade management, and a worked US example.

- [Risk reversal (bullish) strategy card](card-risk-reversal.html)
- [Seagull (bullish) strategy card](card-seagull.html)
- [Fence strategy card](card-fence.html)

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html)
- [Spread margin calculator](../tools/spread-margin-calculator.html)

## Sources

1. Cboe Global Markets, *Margin Manual (strategy-based margin requirements, including spread maximum potential loss computation)*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
2. Options Industry Council, *Options Assignment (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
