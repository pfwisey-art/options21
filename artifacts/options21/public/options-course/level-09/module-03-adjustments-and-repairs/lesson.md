# Module 3: Adjustments and repairs

*Level 9: Trade management, margin and risk · Module 3 of 9 · US listed options · about 16 minutes*

How to roll, hedge or convert a challenged option position objectively — and how to recognise when closing for a clean loss beats repairing.

**Learning objectives.** By the end of this module you will be able to:

- Explain why every adjustment is economically a close plus a new trade
- Compare rolling out, rolling out and down/up, rolling the untested side, and adding a protective wing
- Apply the fresh-eyes test to decide between adjusting and closing
- Avoid the classic repair traps: doubling size, rolling for a debit, and turning defined risk into undefined risk

**Watch:** [Adjustments and repairs (animated explainer, 54 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## The first truth about adjustments

When an option trade moves against you, it is tempting to think of a "roll" or "repair" as a way to avoid taking a loss. Economically, **there is no such thing as avoiding a realised loss by rolling**. A roll is two simultaneous trades:

1. **Closing** the existing losing position (locking in its P&L — and for tax purposes, usually a taxable disposal); and
2. **Opening** a new position at a later expiry or different strike [1].

Viewing every adjustment through that lens immediately clarifies the right decision: **the fresh-eyes test**. Ask yourself: *If I had flat cash today, would I open the post-adjustment position at its current price and risk?* If the answer is no, close the trade and move on.

## The adjustment toolkit

![Five common trade adjustments](images/m03-toolkit.png "Every adjustment exchanges one dimension of risk for another.")

### 1. Rolling out (and down or up)
For a short put that is being tested, buying back the near-dated put and selling a later-dated put at the same or a lower strike can bring in a net credit while lowering the breakeven.

**Worked example.** You sold a 30-day SPY $660 put for **US$6.50** (breakeven $653.50). Two weeks later, SPY falls to $650 and the $660 put now trades at **US$14.50** (an unrealised loss of $8.00 per share). Rather than face assignment or gamma acceleration, you roll out 30 days and down to the $645 put, which trades at **US$15.20**.
- Net roll credit = $15.20 − $14.50 = **+US$0.70**.
- Cumulative net credit = $6.50 + $0.70 = **US$7.20**.
- New breakeven = $645.00 − $7.20 = **US$637.80** ($15.70 lower than before).

![Rolling out and down lowers breakeven — at the cost of time](images/m03-roll.png "Cumulative P&L of the original short $660 put versus the rolled $645 put.")

Notice the trade-off: you did not make the $8.00 loss vanish. You accepted another 30 days of downside exposure and capital tie-up in exchange for a lower strike and an extra $0.70 of credit.

### 2. Rolling the untested side
In a two-sided position such as an iron condor or short strangle, if the underlying rallies towards your short call, you can close the winning short put (or put spread) and re-open it at a higher strike closer to spot. This collects additional credit and reduces net negative delta, shrinking your maximum loss on the upside — at the cost of narrowing the profit zone and creating whipsaw risk if the stock reverses sharply.

### 3. Converting to a defined-risk spread
If an uncovered short option moves sharply against you and volatility spikes, buying a further out-of-the-money option caps worst-case tail risk immediately and reduces Regulation T margin (Module 5) [2]. You give up some credit, but you remove the possibility of a catastrophic gap loss.

### 4. Closing and taking the loss
Closing is always a valid adjustment. It frees margin, eliminates overnight gap risk, and lets you deploy capital into a fresh setup that actually matches your written trading plan.

## The adjustment gate

![The adjustment gate: when to repair and when to exit](images/m03-gate.png "Run every challenged position through two objective gates before adjusting.")

Before adjusting any position, pass it through two gates:

1. **Is the original thesis still valid?** If a stock dropped because of an accounting scandal or broken guidance, rolling a short put out another month simply extends exposure to a broken company. Close it.
2. **Does the adjustment improve risk without adding capital?** For short-premium trades, require a **net credit** (or a strict reduction in worst-case loss) without adding contracts.

## Four repair traps to avoid

- **Averaging down ("martingale" sizing).** Selling *two* puts to "get back to even faster" after one put loses doubles your tail risk right when your thesis is already wrong.
- **Rolling for a debit on a short-premium trade.** Paying extra cash to extend a losing short option increases your maximum loss and worsens your risk-reward.
- **Removing a protective wing.** Selling the long leg of a vertical spread to "fund" a roll converts a defined-risk trade into an undefined-risk position right in the middle of a stress move.
- **Endless rolling.** Rolling the same losing trade month after month ties up margin and attention in a dead-money position while better opportunities pass by. Cap adjustments in your trading plan (for example, *maximum one roll per trade*).

> **Warning.** Once a short option goes deep in the money (say >70–80 delta), extrinsic value shrinks and rolling for a credit becomes nearly impossible without going far out in time or increasing size. Adjustments work best *before* the strike is deeply breached — or not at all.

> **Australian note.** Under Australian tax rules, rolling an option is generally treated as closing one contract and opening a new contract, not a single continuous position — keep separate open/close records and AUD exchange rates for every leg of a roll [3].

## Worked comparison: rolling versus taking the loss

Suppose you sold a $5-wide SPY put credit spread ($660/$655) for US$1.50 (max loss $3.50). SPY drops to $658 and the spread now trades at $3.00 (your written 2x-credit stop). You have two choices:
- **Close cleanly:** Realise a −$1.50 loss ($150/contract), free the $350 collateral, and wait for the next valid setup.
- **Roll out 30 days at the same strikes:** Suppose the next-month $660/$655 spread trades at $3.25, giving a $0.25 net credit. Your max loss drops slightly from $3.50 to $3.25, but your capital remains locked in an already-breached spread for another month. If your written plan says *close at 2x credit*, honour the stop rather than hoping for a bounce.

## Summary

- Economically, every roll or repair closes the old trade and opens a new one; always apply the fresh-eyes test.
- Useful adjustments include rolling out and down/up for a credit, rolling the untested side of a condor/strangle, and buying a wing to cap tail risk.
- Never add contracts to a losing trade, roll a short-premium trade for a debit, or strip off protective wings.
- Limit each trade to at most one planned adjustment; otherwise close cleanly and move on.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. Lawrence G. McMillan, *Options as a Strategic Investment (5th ed., 2012)*, <https://www.optionstrategist.com/> (accessed 18 December 2026).
2. FINRA, *FINRA Rule 4210 — Margin Requirements (including 4210(g) Portfolio Margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 18 December 2026).
3. Australian Taxation Office, *Keeping records for investments and capital gains*, <https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/shares-and-similar-investments/keeping-records-of-shares-and-units> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
