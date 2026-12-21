# Module 1: The written trading plan

*Level 9: Trade management, margin and risk · Module 1 of 9 · US listed options · about 16 minutes*

Why every options strategy fails without a written operating manual covering universe, entry filters, sizing, exits, adjustments and account circuit breakers.

**Learning objectives.** By the end of this module you will be able to:

- Draft the six essential sections of a concise, testable options trading plan
- Separate pre-trade design from in-trade execution and post-trade review
- Define profit targets, loss limits and account-level circuit breakers before entry
- Explain why process rules matter more than single-trade outcomes

**Watch:** [The written trading plan (animated explainer, 48 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Why strategy knowledge is not enough

Levels 1 through 8 cover how US listed options work, how they are priced, and how to build single trades and portfolio overlays. Yet most real-world trading losses do not come from misunderstanding a vertical spread or a covered call. They come from **improvisation under stress**: doubling size after a winning streak, refusing to close a losing short put because "it should bounce", or entering an illiquid earnings trade without checking margin or bid-ask spreads [1][2].

A **written trading plan** solves this by separating two jobs that should never happen at the same time:

1. **Designing the rules** — done calmly when markets are closed, using data, stress tests and clear risk limits.
2. **Executing the rules** — done during market hours (or via pre-placed limit orders), when emotion and time pressure are highest.

> **Key point.** If a rule is only in your head, it is a wish. A rule exists only when it is written down clearly enough that another person could check whether you followed it.

## The six sections of a working trading plan

A usable plan fits on one or two pages. If it takes twenty pages to read, you will not consult it before clicking transmit. Every plan should answer six specific questions:

![Six sections of a written trading plan](images/m01-plan-table.png "A concise trading plan specifies universe, entries, sizing, exits, adjustments and account-level circuit breakers.")

1. **Edge and universe.** Which underlyings and strategies are permitted, and which are off limits? For example: liquid index ETFs (SPY, QQQ, IWM) and cash-settled index options (SPX, XSP) using defined-risk credit spreads and covered calls; no single-stock uncovered calls and no earnings announcements.
2. **Entry criteria.** Objective filters for days to expiry (DTE), short-leg delta, implied volatility level or rank, and liquidity (maximum bid-ask spread width, minimum open interest).
3. **Position sizing and margin budget.** Maximum risk per trade as a percentage of account equity, maximum correlated exposure ("portfolio heat"), and maximum Regulation T or portfolio margin utilisation (Modules 2 and 5) [3].
4. **Profit targets and loss limits.** Exact conditions to close a winning trade (for example, 50% of initial credit or 21 DTE) and exact conditions to cut a loser (for example, 2x initial credit or breach of a specific delta/price level).
5. **Adjustment rules.** Whether adjustments are allowed at all, and strict limits on them (Module 3). A common rule is: *at most one roll for a net credit without increasing contract count or total risk*.
6. **Account-level circuit breakers and review schedule.** What happens if the whole account hits a drawdown? For example: reduce new trade size by 50% after a -5% monthly drawdown, and pause all new entries after a -10% drawdown until a full journal audit is completed.

## The repeatable operating loop

![The repeatable trade operating loop](images/m01-loop.png "Every trade moves through five fixed stages so lessons feed back into the written plan.")

Running a book professionally means treating every position as one pass through a five-step loop:

- **Pre-trade filter:** Does this setup match the written universe, DTE, delta and liquidity rules?
- **Size and margin check:** Does the worst-case loss fit the per-trade risk budget, and does the post-trade margin stay below the account ceiling?
- **Order entry:** Enter with a limit order near the mid-price (Module 6), and immediately record the planned profit target and stop level.
- **Mechanical management:** Close or adjust only when a pre-written trigger fires — never because of a headline or a gut feeling.
- **Journal and monthly review:** Log both the financial result and a binary **process score** ("Followed plan: Yes / No"). Changes to the plan are made only during scheduled monthly or quarterly reviews, never mid-trade.

## Cutting the left tail

![Cutting the left tail with pre-committed exits](images/m01-distribution.png "Illustrative trade outcome distributions showing how pre-committed loss limits truncate the deep left tail.")

Many popular options strategies — credit spreads, iron condors, cash-secured puts and short strangles — win frequently (60% to 80% of the time) but suffer **negative skew**: an occasional large loss can wipe out ten or twenty winners [4]. Without a written exit rule, human loss aversion (Module 8) encourages traders to hold losing short options all the way to maximum loss [5].

**Worked example.** Consider an illustrative trader selling 30-delta SPY credit spreads for US$1.50 credit on a $5-wide spread (max risk $3.50 per share, or $350 per contract).
- **Plan A (written exit):** Take profit at 50% of credit ($0.75 gain), stop out if the spread doubles to $3.00 ($1.50 loss). Worst-case routine loss is capped near 1x credit (barring overnight gaps).
- **Plan B (ad-hoc):** Hold winners for the full $1.50 and "wait for a bounce" on losers. One gap through the short strike costs $3.50, erasing more than two full winners — or four 50%-target winners — in a single trade.

> **Warning.** Stop orders on options are risky in thin markets because wide bid-ask spreads can trigger poor fills (Module 6). Define stops in the plan using the *underlying price*, *short-leg delta*, or *mid-price alert*, and execute exits with marketable limit orders rather than resting market stops.

## Process versus outcome

In options trading, a good decision can lose money (an unexpected overnight gap hits a properly sized spread), and a bad decision can make money (an oversized, unhedged short put expires worthless in a lucky rally). Judging trades purely by P&L reinforces bad habits. Your trading plan is the yardstick that separates **good process** from **lucky outcome**.

> **Australian note.** For Australian residents trading US options, the written plan should also specify the **AWST operating window** (for example, placing GTC limit profit targets and alerts before the 9:30 pm–10:30 pm AWST US open) and the **record-keeping workflow** in both USD and AUD so tax reporting is straightforward at financial year-end [6].

## Summary

- A written trading plan separates calm rule design from high-pressure trade execution.
- Keep the plan to one or two pages covering six sections: universe, entries, sizing, exits, adjustments and circuit breakers.
- Follow the five-step loop: filter, size/margin check, limit entry, mechanical management, and journal review.
- Pre-committed loss limits are essential to truncate the negative-skew left tail of short-option strategies.
- Grade every trade on process compliance, not P&L alone, and revise rules only during scheduled reviews.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 18 December 2026).
2. Sheldon Natenberg, *Option Volatility and Pricing (2nd ed., 2014)*, <https://www.mhprofessional.com/> (accessed 18 December 2026).
3. FINRA, *FINRA Rule 4210 — Margin Requirements (including 4210(g) Portfolio Margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 18 December 2026).
4. Lawrence G. McMillan, *Options as a Strategic Investment (5th ed., 2012)*, <https://www.optionstrategist.com/> (accessed 18 December 2026).
5. Daniel Kahneman and Amos Tversky, Econometrica 47(2), *Prospect Theory: An Analysis of Decision under Risk (1979)*, <https://doi.org/10.2307/1914185> (accessed 18 December 2026).
6. Australian Taxation Office, *Keeping records for investments and capital gains*, <https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/shares-and-similar-investments/keeping-records-of-shares-and-units> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
