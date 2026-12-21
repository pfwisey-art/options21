# Module 2: Writing options

*Level 4: Single-leg and stock-plus-option strategies · Module 2 of 7 · US listed options · about 20 minutes*

What an uncovered writer is really exposed to, how Reg T and portfolio margin are calculated, and why most retail accounts start with covered positions.

**Learning objectives.** By the end of this module you will be able to:

- Describe the risks of uncovered calls and puts
- Calculate the Reg T margin on an uncovered option and explain how it changes
- Compare strategy-based and portfolio margin
- Explain why most retail accounts start with covered positions

**Watch:** [The writer's side of the trade (animated explainer, 72 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Being the writer

Every option has two sides. The **writer** (seller) receives the premium and takes on an obligation: to sell the shares at the strike if a call is exercised, or to buy them if a put is exercised. Australians often call the buyer the **taker**; US platforms say holder or buyer. The writer's maximum profit is the premium. The writer's maximum loss can be many times larger [1].

A written option is **covered** when the account already holds what the obligation requires: 100 shares against each short call, or cash equal to the strike against each short put. It is **uncovered** (naked) when it does not. This module is about the uncovered case, because understanding its risk explains why covered strategies (Modules 3 and 4) are where most people start.

## The uncovered call

Sell one XYZ 105 call for 2.42 with XYZ at US$100, 45 days to expiry and IV 30%. You receive US$242.

- **Maximum profit:** US$242, if XYZ is at or below 105 at expiry.
- **Break-even:** 105 + 2.42 = **107.42**.
- **Maximum loss:** **unlimited**, because the stock price has no upper bound [2].

![Uncovered call payoff](images/m02-uncovered-call.png "Short 105 call. The gold expiry line is flat at the premium below 105 and falls one for one above it. The dashed curves show that before expiry the position loses money even before the strike is reached.")

The OCC's disclosure document warns that an uncovered call writer faces unlimited risk and that a writer may be assigned at any time before expiry on an American-style option [1]. If you are assigned on an uncovered call, you must deliver 100 shares you do not own: your broker borrows them and you are left **short stock**, paying any dividends and borrow fees until you buy them back.

> **Warning.** The real danger is the gap. Suppose a takeover bid sends XYZ from US$100 to US$130 overnight. The 105 call is then worth at least US$25, and the short call loses about -US$2,258 before you can react. No stop order protects you from an opening gap.

## Margin on uncovered options

Because the writer might not be able to pay, the broker holds **margin**: collateral against the obligation. In the US, minimum requirements for options are set by exchange rules (Cboe Rule 10.3) and FINRA Rule 4210, on top of the Federal Reserve's Regulation T [3][4]. This approach is called **strategy-based** or Reg T margin. For an uncovered option on a stock or narrow-based index, the initial requirement is [3]:

- 100% of the option premium, **plus**
- 20% of the underlying value, **less**
- any out-of-the-money amount,
- subject to a minimum of the premium plus 10% of the underlying value (calls) or 10% of the strike (puts).

For broad-based index options such as SPX the percentage is 15% instead of 20% [3].

> **Worked example.** Short 1 XYZ 105 call at 2.42, XYZ at US$100. Premium + 20% of stock − out-of-the-money amount = 2.42 + 20.00 − 5.00 = 17.42 per share. The minimum is 2.42 + 10.00 = 12.42. The larger figure applies: **US$1,742** per contract, of which the premium you received provides US$242.

For the uncovered XYZ 95 put sold at 1.92, the same formula gives **US$1,692**.

### Margin rises when you are wrong

Maintenance margin is recalculated every day using the option's current market value [3]. As the stock rallies, the call's value rises and the out-of-the-money deduction shrinks, so the requirement climbs exactly when the position is losing money:

| XYZ price | 105 call value | Reg T requirement | Open P&L on the short call |
|---|---|---|---|
| US$100 | 1.66 | US$1,666 | US$76 |
| US$105 | 3.77 | US$2,477 | -US$135 |
| US$110 | 6.95 | US$2,895 | -US$453 |
| US$120 | 15.57 | US$3,957 | -US$1,315 |

![Margin as the stock moves](images/m02-margin-vs-price.png "Reg T maintenance requirement for the short 105 call (red) and short 95 put (teal) as XYZ moves, with 30 days left. Each rises steeply as the stock moves through the strike.")

If your account equity falls below the requirement you receive a **margin call**. If you cannot meet it, the broker can close positions without asking you, at the worst possible prices. Cboe notes that uncovered writers may have to meet calls for substantial additional margin, and that even if they avoid a call, rising requirements tie up equity that is then unavailable for other purposes [3].

## Portfolio margin

**Portfolio margin** is an alternative available to approved, well-capitalised accounts. Instead of formulas, it stresses the whole portfolio across a range of price moves using OCC's theoretical values (the TIMS model) and charges the largest projected loss [5]. Under FINRA Rule 4210(g) the range is ±15% for single stocks and narrow-based indices, ±10% for other broad-based indices, and +6% / −8% for high-capitalisation broad-based indices, with a minimum of US$0.375 per contract times the multiplier [4].

For the short XYZ 105 call, a simplified version of that stress test (ten price points from −15% to +15%, volatility unchanged) gives about **US$923**, compared with US$1,742 under Reg T. Portfolio margin can be lower for hedged books and is not always lower for naked short options. It also lets a broker raise requirements quickly in volatile markets. Each strategy card in this level shows both figures.

## The uncovered put

Sell one XYZ 95 put for 1.92 (US$192). Break-even is 93.08. Below 95 you lose much as a shareholder would, down to a maximum of **US$9,308** if XYZ goes to zero [6].

![Uncovered put payoff](images/m02-short-put.png "Short 95 put. The profit is capped at the premium; below the strike the loss grows almost dollar for dollar as the stock falls.")

The difference between a naked put and a **cash-secured put** is collateral, not payoff. A cash-secured put sets aside the full purchase price, here 95 × 100 − premium = US$9,308, so a fall in the stock never triggers a margin call. Module 4 covers it in depth.

## Why most retail accounts start covered

FINRA Rule 2360 requires a broker to approve each customer account for options trading based on the customer's objectives, experience and finances, and to apply specific written criteria, including minimum equity, before approving uncovered writing [7]. Brokers implement this with **approval tiers**.

![Typical approval tiers](images/m02-approval-tiers.png "Brokers typically grant covered calls first and uncovered writing last. Names and contents of the tiers vary by broker.")

Covered positions come first for good reasons:

- **The worst case is known in advance.** A covered call's risk is the share position you already own; a cash-secured put's risk is buying shares you have paid for.
- **No margin calls.** The collateral is already in the account.
- **Assignment is routine.** A covered call writer simply delivers shares; a cash-secured put writer simply buys them.

> **Australian note.** If you trade through a US broker, its options approval questionnaire and tier system apply to you even though you are not a US resident. Answer it accurately: approval levels exist to match strategies to experience and capital.

> **Try it.** Use the [Reg T margin calculator](../tools/margin-calculator.html) to see how the requirement on a short call or put changes as the stock moves. The [short call strategy card](card-short-call.html) works through an uncovered MSFT call.

## Summary

- A writer's profit is capped at the premium; an uncovered call's loss is unlimited and an uncovered put's loss is large [1].
- Reg T margin on an uncovered equity option is premium + 20% of the stock − the out-of-the-money amount, minimum premium + 10% [3].
- Margin is recalculated daily and rises as the trade goes against you, which can force liquidation.
- Portfolio margin stresses the account over ±15% for stocks (+6% / −8% for large broad indices) [4].
- Brokers approve accounts in tiers under FINRA Rule 2360, and covered positions come first [7].

## Resources

- [Strategy card: Short (uncovered) call](card-short-call.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Reg T margin calculator](../tools/margin-calculator.html)
- [Payoff diagram builder](../../tools/payoff-builder.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. Options Industry Council, *Naked Call (Uncovered Call, Short Call)*, <https://www.optionseducation.org/strategies/all-strategies/naked-call-uncovered-call-short-call> (accessed 17 December 2026).
3. Cboe Global Markets, *Strategy-based Margin: margin requirements for certain options positions (Cboe Rule 10.3)*, <https://www.cboe.com/us/options/strategy_based_margin> (accessed 17 December 2026).
4. FINRA, *Rule 4210. Margin Requirements (including paragraph (g), portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
5. Cboe Global Markets, *Portfolio Margining (Cboe Rule 10.4 and OCC TIMS)*, <https://www.cboe.com/us/options/portfolio_margining_rules> (accessed 17 December 2026).
6. Options Industry Council, *Naked Put (Uncovered Put, Short Put)*, <https://www.optionseducation.org/strategies/all-strategies/naked-put-uncovered-put-short-put> (accessed 17 December 2026).
7. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
