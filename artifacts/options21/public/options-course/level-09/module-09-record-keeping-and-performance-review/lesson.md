# Module 9: Record-keeping and performance review

*Level 9: Trade management, margin and risk · Module 9 of 9 · US listed options · about 16 minutes*

How to maintain a decision-grade options journal, calculate expectancy, profit factor and R-multiples, run quarterly strategy attribution, and keep clean dual-currency records for Australian tax reporting.

**Learning objectives.** By the end of this module you will be able to:

- Design a six-field options trade journal that tracks both financial outcomes and process compliance
- Calculate expectancy, profit factor, average R-multiple, MAE and MFE from closed trades
- Run strategy-level attribution to cut leaking setups and off-plan trades
- Maintain dual-currency USD/AUD records suitable for an Australian registered tax agent

**Watch:** [Record-keeping and performance review (animated explainer, 53 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## Why memory is a terrible risk manager

Human memory is selective: we vividly remember the clever trade that doubled, and quietly forget the three impulsive rolls that bled away a quarter's profit. Without a structured **trade journal**, you cannot know whether your edge is real, how much slippage is costing you, or which strategies actually make money.

A good journal takes two minutes per trade and pays for itself many times over during quarterly reviews.

## Six essential fields of an options trade journal

![Six essential fields of an options trade journal](images/m09-journal-fields.png "Log every trade — and every leg of a roll — with these six fields immediately after execution.")

1. **Trade ID and dates:** Open date, close date, DTE at entry and exit, and holding period.
2. **Structure and thesis:** Underlying, strategy tag (e.g. *SPX 30d Put Spread*, *SPY Covered Call*, *Off-Plan*), short-leg delta, and IV rank at entry.
3. **Execution and risk unit (1R):** Mid-price at order entry vs actual fill price (measuring real slippage), explicit commissions/fees, and initial planned risk (**1R**).
4. **MAE and MFE:** **Maximum Adverse Excursion** (worst unrealised drawdown during the trade) and **Maximum Favourable Excursion** (best unrealised profit before exit). Over 50+ trades, MAE/MFE reveals whether your stops are too tight or your profit targets leave money on the table.
5. **Process score:** A binary **Yes / No** answer to *"Did I follow my written trading plan on entry, sizing and exit?"* plus one sentence on what you noticed.
6. **Currency and tax data:** USD proceeds/costs and the AUD/USD exchange rate on each transaction date.

## Core performance metrics

### 1. Expectancy (in dollars or R-multiples)
Win rate alone is meaningless. A strategy that wins **75%** of the time still loses money if the average loss is **4 times** the average winner. Always combine win rate and payoff ratio into **Expectancy**:

**Expectancy = (Win Rate × Average Win) − (Loss Rate × Average Loss)**

![Win rate alone means nothing without payoff ratio](images/m09-expectancy.png "Breakeven win rate shifts dramatically depending on whether a strategy has a 2:1, 1:1 or 0.5:1 payoff ratio.")

Expressing every trade as an **R-multiple** (net P&L divided by initial planned risk 1R) lets you compare trades across different account sizes and underlyings on one clean scale.

### 2. Profit factor
**Profit Factor = Gross Profits ÷ |Gross Losses|** (after all commissions and fees).
- Below **1.00**: losing system.
- **1.00 – 1.25**: fragile; easily wiped out by a slight rise in slippage.
- **1.30 – 2.00+**: healthy positive edge over a statistically meaningful sample (at least 50–100 closed trades across more than one volatility regime).

### 3. Slippage and fee ratio
Divide total commissions plus estimated bid-ask slippage by gross trading profits. If costs consume more than 15%–20% of gross edge, slow down your roll frequency or move up to Tier-1 liquidity (Module 6).

## Quarterly strategy attribution

![Strategy attribution: where real P&L comes from](images/m09-attribution.png "Grouping net P&L by strategy tag and plan compliance exposes which habits drive returns and which leak capital.")

Once a quarter, group all closed trades by **strategy tag** and by **Process Score (Followed Plan: Yes vs No)**:
- **Cut off-plan trades first.** In almost every retail journal audit, off-plan impulsive trades are deeply negative. Eliminating them requires zero new market insight and immediately lifts net returns.
- **Prune negative-expectancy strategies.** If earnings strangles or weekly flips consistently lose after costs over 30–50 trades, remove them from your written universe.
- **Revise the plan on schedule — never mid-week.** Only update entry, sizing or exit rules during your quarterly review, backed by journal data rather than frustration over yesterday's loss.

## Record-keeping for Australian investors

> **Australian note.** The Australian Taxation Office requires investors to keep complete records of every acquisition and disposal — including dates, prices, brokerage, and foreign-exchange conversions into Australian dollars — generally for at least five years after the relevant tax event [1]. US brokers issue US-centric statements (and Form 1042-S for dividend withholding), not ATO-ready AUD CGT schedules. Exporting your broker trade log monthly into a dual-currency journal makes year-end work with a registered Australian tax agent far faster and less error-prone. This is general information only, not tax advice.

## Worked example: calculating expectancy and profit factor

Suppose a trader logs **60 closed credit spreads** over two quarters (each sized at 1R = US$500 initial planned risk):
- **42 winning trades** (70% win rate), average net profit **+US$220** (gross profits = **+$9,240**).
- **18 losing trades** (30% loss rate), average net loss **−US$380** (gross losses = **−$6,840**).
- **Net P&L:** +$9,240 − $6,840 = **+US$2,400**.
- **Expectancy per trade:** (0.70 × $220) − (0.30 × $380) = $154 − $114 = **+US$40 per trade** (+0.08R).
- **Profit factor:** $9,240 ÷ $6,840 = **1.35**.

Now imagine the same trader also took **6 off-plan earnings trades** that lost −$2,600 total. Their account would show a −$200 net loss despite having a genuinely profitable core strategy! Quarterly attribution immediately isolates that leak.

## Paper trading before scaling

Before deploying real capital into any new strategy, log at least **20 paper trades** in your exact journal template — recording real bid-ask spreads, margin impact, roll decisions and process scores. Twenty paper trades expose workflow bugs, liquidity traps and AWST timing friction at zero financial cost, and give you a clean statistical baseline — including realistic commission and slippage estimates — before you commit real capital to live one-lot positions, ensuring your sizing, margin buffer and execution habits are already battle-tested.

## Summary

- A structured trade journal replaces selective memory with objective evidence across six core fields.
- Measure **expectancy**, **profit factor**, **R-multiples**, **MAE/MFE** and **real slippage** — never win rate alone.
- Run quarterly attribution by strategy tag and binary process score; cutting off-plan and negative-expectancy trades is the fastest edge upgrade.
- Keep complete USD and AUD transaction records for Australian tax reporting and review them with a registered tax agent.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. Australian Taxation Office, *Keeping records for investments and capital gains*, <https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/shares-and-similar-investments/keeping-records-of-shares-and-units> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
