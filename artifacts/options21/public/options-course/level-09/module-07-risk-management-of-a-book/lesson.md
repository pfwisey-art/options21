# Module 7: Risk management of a book

*Level 9: Trade management, margin and risk · Module 7 of 9 · US listed options · about 16 minutes*

How to stress-test an entire options book across simultaneous spot and volatility shocks, manage correlation spikes, and apply lessons from 1987, 2008, 2018, 2020 and 2024.

**Learning objectives.** By the end of this module you will be able to:

- Build and interpret a two-dimensional Spot x IV stress-test matrix for an option book
- Explain why equity correlations converge toward 1.0 during market panics
- Quantify real drawdown and VIX shocks from 2008, Feb 2018, Mar 2020 and Aug 2024
- Set book-level delta, gamma, vega and excess-liquidity guardrails

**Watch:** [Risk management of a book (animated explainer, 56 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Why single-trade rules are not enough

You can follow every single-trade rule in Modules 1 to 6 and still suffer a devastating drawdown if you ignore **book-level risk**. Ten separate 1%-risk short put spreads on different US stocks feel diversified in a calm market. When a macroeconomic shock hits, correlations jump towards 1.0, implied volatility surges across every chain, and all ten trades hit their worst-case loss on the same afternoon [1].

Professional desks manage the **entire book** as a single interconnected risk engine, asking one weekly question: *What happens to my total account equity and margin if the market gaps −15% to −20% while VIX doubles?*

## Four real market crises in Cboe data

History is the best stress-test library. Using daily S&P 500 and Cboe VIX histories [2] (plus the famous October 1987 −20.5% single-day crash before VIX existed):

![Real market stress regimes (2008 to 2024)](images/m07-crises.png "Peak-to-trough S&P 500 drawdowns and VIX closing peaks across four major stress events.")

- **Global Financial Crisis (Sep–Nov 2008):** The S&P 500 fell **−41.1%** in three months (worst single day **−9.0%**), while VIX surged from **21.4** to a closing peak of **80.9**. Short-put sellers who rolled down into the fall faced repeated margin calls.
- **Volmageddon (Jan–Feb 2018):** After a quiet 2017, the S&P 500 fell **−10.2%** (worst day **−4.1%**), yet VIX more than tripled from **11.1** to **37.3** in days. Short-volatility products and leveraged short-VIX notes suffered catastrophic losses despite a modest 10% equity correction.
- **COVID Crash (Feb–Mar 2020):** The fastest bear market in modern history — **−33.9%** in five weeks (worst single day **−12.0%**), with VIX exploding from **14.4** to **82.7** at the close. Portfolio-margin accounts carrying short strangles were liquidated across the street.
- **August 2024 VIX Spike:** Driven by an unwind of the yen carry trade, the S&P 500 dropped **−8.5%** (worst day **−3.0%**), while VIX jumped from **13.1** to **38.6** at the close (and briefly spiked above 65 intraday).

> **Key point.** Notice 2018 and 2024: you do not need a −40% crash to suffer a violent volatility shock. A sharp −8% to −10% drop from a low-VIX regime can triple implied volatility in 48 hours.

## The Spot x IV stress-test matrix

Because options are non-linear, linear delta alone is dangerously misleading. A proper book stress test re-prices every open leg simultaneously across a **two-dimensional matrix** of **Spot moves** (e.g. −20% to +10%) and **Implied Volatility shifts** (e.g. −4 to +30 vol points).

![Spot x IV stress-test matrix](images/m07-heatmap.png "Re-pricing 5 short 5%-OTM SPY puts across simultaneous spot and IV shocks.")

In the illustrative matrix above (5 short 5%-OTM puts on SPY at $680, starting IV 16%):
- At **−5% spot and flat IV**, the loss is modest.
- At **−15% spot and +20 vol points** (a realistic 2018/2024-style move), losses accelerate dramatically because **negative gamma** turns delta rapidly against you *at the exact same moment* **negative vega** inflates every short option's price.
- That bottom-left corner of the matrix — not the peaceful centre — is where accounts fail.

## Five book-level risk guardrails

![Five book-level risk guardrails](images/m07-guardrails.png "Operational limits to keep a whole options book survivable across regimes.")

1. **Beta-weighted delta band.** Keep total SPY-equivalent delta inside a written band (Level 8, Module 9) so you never drift into an unintended leveraged directional bet.
2. **Short-gamma cap near expiry.** Avoid stacking large short-option positions inside 14 DTE near the money; gamma risk is highest right when you have the least time to react.
3. **Vega budget.** Know how much the book loses for a **+1 point** jump in implied volatility (and for a **+15 point** crisis jump). If a +15 vol spike wipes out more than 10% of equity, you are too short volatility — add long-vega wings or cut size.
4. **Crisis correlation assumption.** When stress-testing, assume every equity position moves together (correlation = 1.0) rather than trusting calm-market diversification.
5. **Margin headroom.** Keep at least **50% excess liquidity** in Regulation T accounts (and even more under Portfolio Margin) so a 2020-style margin expansion never hands control of your book to the broker's liquidation desk [3].

## Hedging the tail vs sizing smaller

There are only two honest ways to survive the bottom-left corner of the stress matrix:
- **Carry defined-risk wings or explicit tail hedges** (such as far-OTM index puts or VIX call spreads — Level 8, Module 4), accepting the ongoing carry cost; or
- **Trade smaller and hold more T-bills**, keeping cash on hand to survive drawdowns and deploy when volatility is rich.

For most individual traders, **sizing smaller and using defined-risk spreads** is simpler, cheaper and more reliable than trying to time tail hedges.

**Try it.** Open the **Portfolio book stress-test tool** to build a multi-position book and run one-click 2008, 2018, 2020 and 2024 historical stress shocks.

## Running a weekly 10-minute stress routine

Make book-level stress testing a fixed weekend ritual rather than an emergency reaction:
1. Export or view all open option and share positions in your broker's risk navigator (or the Level 9 stress-test tool).
2. Shock the book at **−10% spot / +10 vol**, **−15% spot / +20 vol**, and **−20% spot / +30 vol**.
3. Check two outputs: **total dollar drawdown as a % of equity** and **projected maintenance margin vs remaining equity**.
4. If the −15% / +20 vol cell exceeds your written drawdown tolerance or pushes margin utilisation above 80%, trim size or add defined-risk wings on Monday morning while markets are calm.

## Summary

- Individual trade rules do not protect against correlated book-level shocks; stress-test the entire portfolio weekly.
- Real Cboe data from 2008, Feb 2018, Mar 2020 and Aug 2024 shows VIX can triple even during an 8%–10% equity drop.
- Use a two-dimensional Spot x IV stress matrix to expose the double hit of negative gamma and negative vega.
- Enforce book-level delta, gamma, vega and excess-liquidity guardrails, assuming equity correlations move to 1.0 in a crisis.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Portfolio book stress-test tool](../tools/stress-test-tool.html)

## Sources

1. Sheldon Natenberg, *Option Volatility and Pricing (2nd ed., 2014)*, <https://www.mhprofessional.com/> (accessed 18 December 2026).
2. Cboe Global Indices, *Daily VIX and SPX Index History to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/vix/> (accessed 18 December 2026).
3. FINRA, *FINRA Rule 4210 — Margin Requirements (including 4210(g) Portfolio Margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
