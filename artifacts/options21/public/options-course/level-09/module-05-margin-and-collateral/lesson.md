# Module 5: Margin and collateral

*Level 9: Trade management, margin and risk · Module 5 of 9 · US listed options · about 17 minutes*

Current US options margin rules under Regulation T, FINRA Rule 4210 and Cboe Rule 10.3 — including strategy-based formulas, Portfolio Margin valuation points, and FINRA's 4 June 2026 intraday margin framework.

**Learning objectives.** By the end of this module you will be able to:

- Calculate Regulation T / FINRA 4210 margin for uncovered equity and index options, spreads, straddles, covered calls and LEAPS
- Explain how Portfolio Margin (FINRA 4210(g)) calculates risk across +6%/-8%, +/-10% and +/-15% stress points
- Summarise FINRA's 4 June 2026 intraday margin rules replacing the former Pattern Day Trader $25,000 rule
- Manage margin expansion and avoid forced broker liquidation during volatility spikes

**Watch:** [Margin and collateral (animated explainer, 81 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## What options margin actually is

When you buy shares on margin, you borrow money from your broker and pay interest. When you sell an option, you are not borrowing cash — **options margin is performance collateral** held to guarantee you can meet assignment or close-out obligations [1][2].

In the United States, minimum margin rules are set by the Federal Reserve's **Regulation T** (initial margin), **FINRA Rule 4210** (maintenance and portfolio margin), and **Cboe Rule 10.3** [3]. Individual brokers can — and frequently do — enforce stricter **house margin requirements**, especially on volatile stocks or ahead of major events.

## Strategy-based margin (Regulation T / FINRA 4210 / Cboe 10.3)

![US options margin rules at a glance](images/m05-rules-table.png "Summary of current US strategy-based and portfolio margin requirements.")

### Uncovered (naked) equity options
For each short uncovered equity call or put, the requirement is the **greater** of:
1. **100% of current option premium + 20% of underlying value − OTM amount**, or
2. **100% of current option premium + 10% of underlying value (for calls) or 10% of strike price (for puts)**.

### Uncovered broad-based index options (SPX, XSP)
Because broad-based indices diversify away single-stock gap risk, the main percentage drops from 20% to **15%**:
1. **100% of current option premium + 15% of index value − OTM amount**, or
2. **100% of current option premium + 10% of index value (calls) or 10% of strike (puts)**.

**Worked example.** SPY trades at US$680.00. You sell 1 uncovered 30-day $646 put (5% OTM, OTM amount = $34.00) for US$4.20.
- Equity formula (20%): $4.20 + (0.20 × $680) − $34.00 = $4.20 + $136.00 − $34.00 = **$106.20/sh (US$10,620)**.
- Equity minimum (10% of strike): $4.20 + (0.10 × $646) = **$68.80/sh (US$6,880)**.
- Requirement = **US$10,620** per contract (proceeds of $420 from selling the put apply towards this amount, so net buying-power reduction is **$10,200**).
- On a broad-based index at the same level (15% factor), the main formula drops to $4.20 + $102.00 − $34.00 = **$72.20/sh (US$7,220)**, a 32% lower requirement.

### Defined-risk spreads, straddles, covered calls and LEAPS
- **Credit vertical spreads:** Requirement equals the **maximum loss** — **(spread width − net credit) × 100** (with proceeds applied). No uncovered formula applies because the long wing caps risk.
- **Debit spreads and short-dated long options (<= 9 months):** Must be **paid in full** (100% requirement).
- **Long LEAPS (> 9 months to expiry):** Marginable up to **25% loan value** (75% initial and maintenance requirement) [2].
- **Short straddles and strangles:** Requirement on the **greater side** (call or put) **plus 100% of the premium** of the other side, because only one side can finish in the money.
- **Covered calls:** No separate margin on the short call when the shares are held; standard stock margin applies (50% Reg T initial, 25% FINRA maintenance), with the stock valued at the **lower of market value or call strike** for maintenance purposes.

## Minimum equity and FINRA's June 2026 intraday margin update

- **Margin minimum:** FINRA Rule 4210 requires at least **US$2,000** in equity to trade on margin.
- **Intraday margin replacing Pattern Day Trader (PDT):** Effective **4 June 2026** (with a firm transition window running to **20 October 2027**), FINRA replaced the former Pattern Day Trader rule and its fixed **US$25,000** minimum equity threshold with **intraday margin requirements** [4]. Under the new framework, intraday buying power is governed by risk-based intraday margin rather than the old four-day-trades-in-five-days trigger; repeated intraday margin deficits can still lead to account restrictions of up to 90 days. Check your specific broker's transition date and house intraday rules.

## Portfolio Margin (FINRA Rule 4210(g))

![Strategy-based Reg T vs Portfolio Margin](images/m05-margin-compare.png "Comparing Reg T equity, Reg T broad index and Portfolio Margin requirements across OTM strikes.")

**Portfolio Margin (PM)** replaces fixed strategy-by-strategy formulas with a **risk-based stress model** (OCC's TIMS methodology) across all correlated positions in a product group [2]:

- **High-capitalisation broad-based indices (e.g. SPX, SPY, QQQ):** Positions are re-valued across 10 equidistant price points from **−8% to +6%**.
- **Non-high-cap broad-based indices:** **−10% to +10%**.
- **Individual equities and narrow-based ETFs:** **−15% to +15%** (brokers frequently widen this to ±20%–30% for volatile stocks).
- **Minimum per contract:** **$0.375 × multiplier** ($37.50 per standard 100-share contract).
- **Eligibility:** FINRA interpretations require firms to set a minimum equity of **at least US$100,000** (for firms with full real-time intraday monitoring; $150,000–$500,000 where monitoring is partial) plus options approval and a risk exam.

Because PM nets offsetting hedges across the whole account, a hedged portfolio can see 50%–75% lower margin requirements than Reg T. **The catch:** lower margin permits far higher notional leverage, which means a sharp gap beyond the stress band can trigger rapid, severe margin calls.

## Margin expansion and forced liquidation

![Why margin requirements expand right when equity falls](images/m05-expansion.png "During a sell-off, OTM short puts move ITM and IV rises — expanding margin just as account equity drops.")

The most dangerous feature of options margin is **pro-cyclical expansion**:
1. Market drops −10% and implied volatility jumps.
2. Your out-of-the-money short puts lose their OTM deduction and their mark-to-market premium triples.
3. Maintenance margin jumps while your account equity drops — a **double squeeze** that triggers a **margin call**.
4. Under US margin agreements, brokers are **not required** to wait for you to wire funds; their risk desk can liquidate positions immediately at market prices, locking in losses at the worst possible moment.

**Practical rule:** Keep Reg T margin utilisation under **30%–50%** (and Portfolio Margin utilisation under **20%–35%**) in calm markets, and hold excess cash in T-bills or money-market funds (note: Treasury bills typically receive ~90%–99% collateral value depending on maturity and broker).

**Try it.** Open the **US options margin calculator** tool to compute exact Reg T and approximate Portfolio Margin requirements for uncovered calls/puts, spreads, straddles, covered calls and LEAPS.

## Summary

- US options margin is collateral governed by Regulation T, FINRA Rule 4210 and Cboe Rule 10.3; broker house rules can be stricter.
- Uncovered equity options use 20%/10% factors; broad-based indices use 15%/10%; credit spreads require max loss; LEAPS >9 months are 75% marginable.
- FINRA replaced the old $25,000 PDT rule with intraday margin rules effective 4 June 2026 (transition to 20 October 2027).
- Portfolio Margin (4210(g)) stresses positions across +6%/−8%, ±10% or ±15% (min $37.50/contract; firm equity min >= $100,000).
- Margin expands right when equity falls; keep a wide excess-liquidity buffer so you never face forced liquidation.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [US options margin calculator (Reg T & PM)](../tools/margin-calculator.html)

## Sources

1. Board of Governors of the Federal Reserve System, *Regulation T (12 CFR Part 220) — Credit by Brokers and Dealers*, <https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220> (accessed 18 December 2026).
2. FINRA, *FINRA Rule 4210 — Margin Requirements (including 4210(g) Portfolio Margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 18 December 2026).
3. Cboe Options Exchange, *Cboe Rule 10.3 — Strategy-Based Margin Requirements*, <https://www.cboe.com/markets/us/options/regulation/> (accessed 18 December 2026).
4. FINRA, *Intraday Margin Requirements Replacing Pattern Day Trader Rules (effective 4 June 2026, transition to 20 October 2027)*, <https://www.finra.org/rules-guidance/notices> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
