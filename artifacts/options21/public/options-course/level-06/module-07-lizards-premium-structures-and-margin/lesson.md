# Module 7: Lizards, premium structures and margin

*Level 6: Volatility and time strategies · Module 7 of 8 · US listed options · about 17 minutes*

The jade lizard and related premium structures that remove risk on one side, and how strategy-based Reg T margin, portfolio margin and a cash account treat the same short-premium trade at US brokers.

**Learning objectives.** By the end of this module you will be able to:

- Construct a jade lizard and verify that the credit exceeds the call-spread width
- Compare the jade lizard with a short put and a short strangle
- Calculate Reg T requirements for uncovered and spread positions
- Explain how portfolio margin and house rules change the capital needed for short premium

**Watch:** [The jade lizard and the cost of capital (animated explainer, 75 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Removing risk where you do not want it

Premium sellers often have a view on one side only. A **jade lizard** expresses a neutral-to-bullish view with no risk at all if the stock rallies: it combines a **short put** with a **short call spread**, and the total credit is larger than the width of the call spread [1].

The rule that defines the structure: **credit received > call-spread width**. If the stock soars, the call spread loses its full width, but the credit more than covers it.

Example (hypothetical stock XYZ at **US$100**, a high 40% implied volatility, 30 days, 4% rate; Black-Scholes, illustrative):

| Leg | Price |
|---|---|
| Sell 100 put | 4.40 |
| Sell 105 call | 2.71 |
| Buy 110 call | 1.44 |
| **Net credit** | **5.67 (US$567)** |

The call spread is 5.00 wide and the credit is 5.67, so the worst case above 110 is a **profit** of 0.67 (US$67).

![Jade lizard](images/m07-jade-lizard.png "All the risk sits below the market. Above 110 the position keeps US$67; between 100 and 105 it keeps the full US$567; the break-even is 94.33.")

- **Maximum profit** US$567, between 100 and 105 at expiry.
- **Upside**: at least US$67 profit at any price above 110.
- **Break-even** 100 − 5.67 = **94.33**.
- **Maximum loss** US$9,433 if XYZ went to zero, the same as a short put with a 5.67 credit.

> **Worked example.** XYZ is at 90 at expiry. The 100 put is worth 10.00; both calls expire worthless. Loss = (10.00 − 5.67) × 100 = **US$433**. A plain short 100 put for 4.40 would have lost US$560.

## Comparing premium structures

![Three ways to sell premium](images/m07-compare.png "The short put (teal) has the same downside but less credit. The short strangle (violet) collects a similar credit but has open-ended upside risk. The lizard (gold) trades some upside profit for zero upside risk.")

| | Short 100 put | Short 95/105 strangle | Jade lizard |
|---|---|---|---|
| Credit | 4.40 | 5.00 | 5.67 |
| Upside risk | None (but no profit above 100 beyond the credit) | Unlimited | None |
| Downside break-even | 95.60 | 90.00 | 94.33 |
| Character | Bullish | Neutral | Neutral to bullish |

### Related structures

- **Reverse (or inverted) jade lizard**: a short call plus a short put spread, with a credit larger than the put-spread width, so there is no downside risk. Used on assets where rallies are the main risk, for example some commodity ETFs where call skew is steep.
- **Big lizard**: a short straddle plus a long out-of-the-money call, so the credit exceeds the distance from the straddle strike to the long call. Level 7 covers it with the **twisted sister**, the mirror image built with puts.
- **Short put spread plus short call spread** (an iron condor) removes risk on both sides; the lizards remove it on one side while keeping more credit.

> **Key point.** Lizards do not reduce your largest risk, which is a sharp fall. They remove the smaller one, a rally, while improving the credit. Size them as you would a short put.

## How US brokers margin short premium

The capital a broker requires is set by the strategy-based rules (Reg T and exchange rules), by portfolio margin for qualifying accounts, and by the broker's own **house rules**, which can only be stricter [2].

**Strategy-based (Reg T) rules for equity options** [3]:

- **Uncovered put or call**: 100% of the premium plus 20% of the underlying value, less any out-of-the-money amount; minimum the premium plus 10% of the underlying (calls) or 10% of the strike (puts). For broad-based index options, 15% replaces 20%.
- **Spreads**: the maximum potential loss (for a credit spread, the strike width, against which the credit can be applied); long legs paid in full.
- **Straddles and strangles**: the greater of the two sides' requirements plus the premium of the other side.
- **Cash-secured put** (in a cash account): the full strike value, US$10,000 per contract here, less the credit.

For the jade lizard the put side dominates: 4.40 + 20% × 100 = **24.40, about US$2,440**, with the call spread (maximum loss covered by the excess credit) adding little.

**Portfolio margin** revalues the whole account across the FINRA Rule 4210(g) ranges: ±15% for individual stocks, +6%/−8% for high-capitalisation broad-based indices, and ±10% for other broad-based indices [4]. The requirement is the worst modelled loss, with minimums per contract.

![Same trade, three capital requirements](images/m07-margin.png "The same jade lizard needs about US$9,433 in a cash account, about US$2,440 to US$2,570 under Reg T, and roughly the modelled 15%-down loss under portfolio margin. The maximum loss is US$9,433 in every case.")

## What lower margin does and does not mean

Lower margin lets you hold more positions with the same capital. It does **not** change what a position can lose. The most common way premium sellers fail is by sizing on margin rather than on risk: a trader who sells five lizards because portfolio margin allows it has five times the exposure to a gap down.

Practical rules many professional sellers use [5]:

- Size each position on its **realistic stress loss** (for example a 15% to 25% gap for a single stock), not on the margin requirement.
- Keep **total margin use** well below the account limit, often under 50%, so that a volatility spike that lifts requirements does not trigger forced liquidation.
- Spread positions across underlyings and expiries, remembering that correlations rise in a sell-off.

> **Australian note.** Australian residents trading US options through a US-regulated broker are subject to these US margin rules and to the broker's house rules, which can change quickly in volatile markets. Margin calls can be issued overnight in Perth time; most brokers liquidate positions if a call is not met by their deadline. Keep a cash buffer in USD to avoid forced currency conversion at a bad time.

## Summary

- A jade lizard is a short put plus a short call spread whose credit exceeds the call-spread width, leaving no upside risk.
- Its downside risk matches a short put with a larger credit; the break-even is the put strike less the total credit.
- Reverse lizards, big lizards and twisted sisters apply the same idea to other sides and structures.
- Reg T requires the premium plus 20% of the underlying (less OTM) for uncovered equity options, the maximum loss for spreads, and the larger side plus the other premium for strangles.
- Portfolio margin stresses stocks ±15% and broad indices +6%/−8%; lower margin increases capacity, not safety.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Jade lizard](card-jade-lizard.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
2. Cboe Global Markets, *Strategy-based Margin*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
4. FINRA, *Rule 4210. Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
5. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
