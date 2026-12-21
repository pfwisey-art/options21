# Module 2: Position sizing

*Level 9: Trade management, margin and risk · Module 2 of 9 · US listed options · about 16 minutes*

How to size defined-risk and undefined-risk option trades using fixed-fraction risk budgets, fractional Kelly logic, and correlated portfolio heat caps.

**Learning objectives.** By the end of this module you will be able to:

- Calculate contract count for defined-risk spreads and long options from an account risk budget
- Explain the Kelly criterion and why practitioners use quarter- or half-Kelly
- Size undefined-risk positions from stress-test losses rather than broker margin
- Control correlated exposure using a portfolio heat cap

**Watch:** [Position sizing (animated explainer, 59 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Why sizing beats entry selection

Two traders can execute the exact same options strategy and get opposite results: one compounds steadily, the other blows up during a two-week sell-off. The difference is **position sizing**. Because options embed leverage and non-linear payoffs, buying or selling "just a few extra contracts" multiplies tail risk far faster than it multiplies expected return [1].

Consider recovery arithmetic: a **10% drawdown** requires an **11.1% gain** to get back to even; a **50% drawdown** requires a **100% gain**; a **75% drawdown** requires a **300% gain**. Position sizing exists first to prevent deep drawdowns, and second to compound capital efficiently.

## Fixed-fraction risk sizing

The workhorse of disciplined risk management is **fixed-fraction sizing**: risk a fixed small percentage of current account equity — typically **0.5% to 2.0%** — on any single trade.

**Contracts = floor( (Account Equity × Risk %) ÷ Worst-Case Loss per Contract )**

![Surviving a losing streak](images/m02-drawdown.png "Cumulative drawdown after consecutive full-stop losses at 1%, 2%, 5% and 10% risk per trade.")

At 1% risk per trade, even **ten consecutive maximum losses** leave roughly 90.4% of your capital intact (a 9.6% drawdown). At 10% risk per trade, the same ten losses leave only 34.9% of your account (a 65.1% drawdown). Because fixed-fraction sizing recalculates off *current* equity, it automatically shrinks trade size during a slump and scales up only as equity grows.

## Sizing by option structure

![Position sizing by structure](images/m02-sizing-table.png "Each option structure needs a clear worst-case loss denominator before calculating contract count.")

- **Defined-risk vertical spread or iron condor.** Maximum loss per contract is known at entry: **(spread width − net credit) × 100** for a credit spread, or **net debit × 100** for a debit spread. On a US$100,000 account with a 1% risk limit ($1,000), a $5-wide SPY put credit spread sold for $1.50 has a max loss of $350 per contract, giving **floor(1,000 ÷ 350) = 2 contracts**.
- **Long calls or puts.** Maximum loss is the premium paid (**price × 100**). Do not size a long option on the assumption that you will always exit at a 50% stop — an overnight gap can take a short-dated option straight to zero.
- **Cash-secured puts.** Even when you want to own the shares, cap single-stock notional allocation (for example, 5%–10% of portfolio value per stock) so assignment never creates an unintended concentrated position.
- **Uncovered short options.** Broker Regulation T margin (Module 5) is *not* your maximum loss [2]. An uncovered short put or call can lose multiples of its initial margin in a gap move. Size undefined-risk trades using a **stress-test loss** (for example, a −15% or −20% underlying move combined with a +10 to +15 point IV jump) and divide your risk budget by that stress loss.

> **Warning.** Never calculate contract size by asking "how many contracts will my broker's buying power allow?" Broker margin is a credit floor, not a risk recommendation.

## The Kelly criterion and fractional Kelly

In 1956, J. L. Kelly Jr. showed that for repeated bets with known win probability *p* and win-to-loss payoff ratio *b*, the fraction of capital that maximises long-run compound growth is [3]:

**f* = p − (1 − p) ÷ b**

![The Kelly curve: why traders use fractional Kelly](images/m02-kelly.png "Compound growth rate peaks at full Kelly, drops steeply beyond it, and turns negative past 2x Kelly.")

For an illustrative strategy with a 65% win rate (*p* = 0.65) and 1:1 payoff (*b* = 1.0), full Kelly is **0.65 − 0.35 = 30%**. Yet almost no serious options trader bets full Kelly [4], for three reasons:

1. **Parameter uncertainty.** In real markets you never know your true *p* and *b*; overestimating your edge pushes you to the right of the peak, where compound growth collapses.
2. **Severe drawdowns.** Full Kelly routinely experiences 40%–60% drawdowns.
3. **Asymmetry of options.** Short-option payoffs are not binary; a rare 3x tail loss invalidates the simple binary Kelly formula.

Practitioners therefore use **half-Kelly** (which delivers **75%** of the theoretical growth rate at **half** the volatility) or **quarter-Kelly** (for noisy edge estimates and skewed option books), and still apply a hard cap of 1%–2% per trade.

## Correlated risk and "portfolio heat"

Sizing each trade at 1% does not protect you if you open **ten** separate 1% short put spreads on SPY, QQQ, IWM, AAPL, MSFT, NVDA, AMZN, META, GOOGL and XLK at the same time. In a broad equity sell-off, all ten move together — you really have one **10% equity-crash bet**, not ten independent 1% bets.

Control this with a **portfolio heat cap**:

- **Total book heat:** Sum of worst-case losses across all open trades (e.g., max 6%–10% of account equity for active spread books).
- **Correlated cluster cap:** Sum of risks sharing the same directional factor (e.g., max 4%–5% across all bullish US equity trades).
- **Margin utilisation cap:** Keep Regulation T margin usage below 30%–50% in normal volatility so a volatility spike does not trigger forced liquidation (Module 5).

**Try it.** Open the **Position sizer & Kelly calculator** tool, enter your account equity, risk percentage, spread width and credit, and compare fixed-fraction sizing against quarter- and half-Kelly.

## Scaling up and scaling down

Fixed-fraction sizing has a quiet advantage during rough patches: when your account falls from US$100,000 to US$90,000, a 1% risk limit automatically drops from $1,000 to $900 per trade, slowing further losses. Conversely, only after new equity highs does contract count rise. Never override that brake by increasing risk percentage to "make back" a drawdown faster — that is how a manageable 10% dip turns into a 40% hole.

## Summary

- Fixed-fraction sizing (typically 0.5%–2% of equity per trade) keeps multi-trade losing streaks survivable.
- Size defined-risk trades off maximum spread loss, and undefined-risk trades off a severe stress-test loss — never off broker margin.
- Full Kelly is too volatile and fragile to estimation error; use fractional Kelly (quarter- to half-Kelly) bounded by a hard per-trade cap.
- Track total portfolio heat and correlated directional clusters so ten similar trades do not act as one oversized bet.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. Sheldon Natenberg, *Option Volatility and Pricing (2nd ed., 2014)*, <https://www.mhprofessional.com/> (accessed 18 December 2026).
2. FINRA, *FINRA Rule 4210 — Margin Requirements (including 4210(g) Portfolio Margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 18 December 2026).
3. J. L. Kelly Jr., Bell System Technical Journal 35(4), *A New Interpretation of Information Rate (1956)*, <https://doi.org/10.1002/j.1538-7305.1956.tb03809.x> (accessed 18 December 2026).
4. Edward O. Thorp, *The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market (2006)*, <https://www.edwardothorp.com/> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
