# Module 7: Stock repair and share-plus-option adjustments

*Level 4: Single-leg and stock-plus-option strategies · Module 7 of 7 · US listed options · about 27 minutes*

The stock repair strategy for recovering a loss on a modest rebound, covered strangles and covered combinations, and a menu of adjustments to shares you already own.

**Learning objectives.** By the end of this module you will be able to:

- Build a stock repair and calculate its new break-even
- Compare covered strangles and covered combinations with covered calls
- Choose a share-plus-option adjustment to match a view
- Recognise when the right adjustment is to exit

**Watch:** [Repairing and adjusting a share position (animated explainer, 59 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## The problem: a share that has fallen

Suppose you bought 100 XYZ at US$50 and the price has fallen to US$40. You still like the company, but you would be happy to get back to break-even on a modest rebound rather than waiting for the shares to recover all the way. Throughout this module, prices are Black-Scholes values (XYZ 90-day options at IV 45%, typical after a sharp fall), illustrative and not market data.

Three usual responses each have a weakness:

- **Hold and hope.** The shares must rise 25% to break even.
- **Average down** by buying more at US$40. This lowers the average cost to US$45 but doubles the risk.
- **Sell and move on.** Often right, but it crystallises the loss.

The **stock repair** strategy offers a fourth way [1].

## The stock repair

A stock repair adds a **1×2 call ratio spread** to the shares: buy one at-the-money call and sell two calls at a higher strike, for little or no net cost. The OIC suggests setting the gap between strikes at about half the loss, using one option contract for each 100 shares owned, and choosing strikes so that the two calls sold roughly pay for the one bought [1].

> **Worked example.** XYZ bought at US$50, now US$40, a US$10 loss. Buy one 90-day 40 call for 3.74 and sell two 45 calls for 1.91 each: a net credit of 0.08 per share. One short 45 call is covered by your shares; the other is covered by the long 40 call, so nothing is naked.

![Stock repair](images/m07-repair.png "Shares alone (dashed) against the repaired position (gold). Between US$40 and US$45 the repaired position gains twice as fast, so the break-even drops to about 44.96. Above US$45 the gain is capped.")

At expiry:

- **Below US$40:** the options expire worthless and the position is the same as the shares alone (less any small net debit). The repair does not protect you from a further fall.
- **Between US$40 and US$45:** the long call adds a second 100 shares of gains, so you recover twice as fast. The new break-even is about **44.96**.
- **At or above US$45:** the shares are called away at US$45 and the long call is exercised to deliver against the second short call. The total result is US$8, compared with -US$500 on the shares alone at US$45.

> **Key point.** A stock repair swaps the chance of a full recovery for a faster partial recovery. It costs almost nothing in premium, but the price is the upside above the upper strike.

When not to repair: if your reason for owning the shares has gone, no option structure fixes that. Repairing a stock you no longer believe in just delays the decision to exit.

## Covered strangles and covered combinations

A **covered strangle** adds a short out-of-the-money put to a covered call. The OIC describes it as suitable for a stock you consider fairly valued: you are willing to sell it higher (the call) or buy more lower (the put) [2].

> **Worked example.** Own 100 XYZ at US$100 (45 days, IV 25%). Sell the 110 call for 0.72 and the 90 put for 0.41, a total credit of 1.13. Maximum profit at or above US$110 is US$1,113. If assigned on the put, your average cost on 200 shares is about 94.44.

![Covered strangle](images/m07-covered-strangle.png "Shares only (dashed), covered call (teal) and covered strangle (gold). The strangle earns more but, below the put strike, loses on 200 shares instead of 100.")

The danger is the second leg of exposure. At US$80, the shares alone lose -US$2,000, the covered call -US$1,928, and the covered strangle -US$2,887. Treat the short put as a commitment to buy another 100 shares: hold the cash for it (US$9,000 less the premium) or accept a Reg T requirement of about US$1,041 for an uncovered put [3].

A **covered combination** (or covered straddle) sells the call and the put at the same strike, usually at the money. It collects the most premium but makes an assignment on one side almost certain: either the shares are called away, or you buy a second 100 shares.

## A menu of share-plus-option adjustments

![Adjustment menu](images/m07-adjustment-menu.png "Match the adjustment to your view and to what you are prepared to own or sell.")

| Situation | Typical adjustment | What you give up |
|---|---|---|
| Strong gain, want to keep the shares | Collar or protective put (Module 5) | Premium, or upside above the call |
| Strong gain, happy to sell higher | Covered call at a target price (Module 3) | Upside above the strike |
| Flat, want income | Covered call, covered strangle | Upside; extra downside for the strangle |
| Fallen, still positive on the company | Stock repair | Upside above the upper strike |
| Fallen, want to buy more lower | Cash-secured put (Module 4) | Commitment to buy at the strike |
| Fallen, worried about further falls | Protective put or collar | Premium or upside |
| Thesis broken | Sell the shares | Nothing to adjust |

Each adjustment changes the position's Greeks. Selling calls or puts reduces delta and makes the position short volatility and long time decay; buying puts does the reverse. Level 3 shows how to read those changes directly, and Level 9 covers adjustment rules within a trading plan.

> **Warning.** Adjustments add commissions, bid-ask costs and complexity. Write down the reason for each one and the exit plan before placing the order. Several small "repairs" on a falling stock can add up to a larger loss than a single clean exit.

> **Australian note.** Each assignment is a sale or purchase of shares, which can create a tax event. Keep a record of every option trade and its link to the shares for your tax agent. This is general information only.

The strategy cards cover a [DIS stock repair](card-stock-repair.html), an [IWM covered strangle](card-covered-strangle.html) and a [JPM covered combination](card-covered-combo.html).

## Summary

- A stock repair buys one call and sells two higher calls against shares, lowering the break-even at little cost [1].
- It does not protect against further falls and caps gains above the upper strike.
- A covered strangle adds a short put to a covered call: more income, but twice the exposure below the put [2].
- A covered combination maximises premium and makes assignment on one side almost certain.
- Match the adjustment to your view, and exit when the reason for owning the shares has gone.

## Resources

- [Strategy card: Stock repair](card-stock-repair.html)
- [Strategy card: Covered strangle](card-covered-strangle.html)
- [Strategy card: Covered combination (covered straddle)](card-covered-combo.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Covered call and cash-secured put calculator](../tools/income-calculator.html)
- [Protective put and collar builder](../tools/collar-builder.html)

## Sources

1. Options Industry Council, *Stock Repair (Covered Ratio Spread)*, <https://www.optionseducation.org/strategies/all-strategies/stock-repair> (accessed 17 December 2026).
2. Options Industry Council, *Covered Strangle (Covered Combination)*, <https://www.optionseducation.org/strategies/all-strategies/covered-strangle-covered-combination> (accessed 17 December 2026).
3. Cboe Global Markets, *Strategy-based Margin: margin requirements for certain options positions (Cboe Rule 10.3)*, <https://www.cboe.com/us/options/strategy_based_margin> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
