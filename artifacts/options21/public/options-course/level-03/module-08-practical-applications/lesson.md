# Module 8: Practical applications

*Level 3: The Greeks · Module 8 of 9 · US listed options · about 18 minutes*

Putting the Greeks to work in daily trading: picking strikes by delta (16, 25 and 30 delta), sizing positions by vega or gamma budget instead of contract count, delta-hedging a share portfolio, setting book limits with a daily risk report, and checking why two brokers show different Greeks.

**Learning objectives.** By the end of this module you will be able to:

- Select option strikes consistently by delta (such as 16, 25 and 30 delta) across stocks and volatility regimes
- Size trades using a vega or gamma risk budget rather than an arbitrary contract count
- Calculate the SPY or XSP hedge required to adjust a share portfolio's beta-weighted delta to a target
- Design a daily Greek risk report with hard book limits and audit broker platform Greeks

**Watch:** [Using the Greeks in real trading (animated explainer, 79 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## Choosing strikes by delta

Asking "should I sell a strike US$20 out of the money?" makes no sense unless you know the stock's price, volatility and time to expiry. US$20 is 3% on SPY and 16% on NVDA. Experienced traders therefore pick strikes by **delta**, which automatically adjusts for share price, time and implied volatility [1].

| Target delta | Approximate distance | 45-day SPY strike (SPY 696.15, IV 20%, illustrative) | Premium (US$/sh) | Daily theta / contract |
|---|---|---|---|---|
| **16 delta** | Roughly 1 standard deviation OTM | 655 put (−0.17Δ) / 750 call (+0.16Δ) | 4.60 / 4.12 | +US$13 / +US$14 |
| **25 delta** | Balanced risk-reward zone | 670 put (−0.26Δ) / 735 call (+0.25Δ) | 8.14 / 6.86 | +US$16 / +US$18 |
| **30 delta** | Closer to ATM; common for covered calls | 675 put (−0.30Δ) / 725 call (+0.31Δ) | 9.66 / 9.39 | +US$17 / +US$21 |

![Choosing strikes by delta on 45-day SPY options](images/m08-delta-strikes.png "Premium per share (left) and daily theta per contract (right) for 16, 25 and 30 delta puts and calls on 45-day SPY options (illustrative). Moving from 16 delta to 30 delta roughly doubles the credit collected, while also roughly doubling the probability of the strike being tested.")

Notice why 16 delta is famous: in a normal distribution, roughly 68% of outcomes lie within ±1 standard deviation, leaving about **16%** in each tail. A 16-delta strangle therefore sits roughly one expected move away on either side—whether VIX is 12 or 35. (Remember from Module 1 that delta is only an approximate risk-neutral probability, not a real-world forecast.)

## Sizing by vega or gamma budget rather than contract count

Trading "5 contracts on every idea" is one of the fastest ways to take accidental, lopsided risk. Five contracts on a US$325 stock do not carry the same risk as five contracts on a US$120 stock, and five 7-day contracts carry vastly more gamma than five 90-day contracts.

Instead, set a **Greek risk budget** per trade—for example, a maximum of **US$500 of vega** or a maximum **US$500 gamma loss on a 2% move**—and divide the budget by the per-contract Greek to get your contract count [2].

![Why contract count misleads: sizing by vega budget](images/m08-risk-budget.png "45-day ATM calls on AAPL (326.57, IV 28%) and NVDA (123.28, IV 50%), 16 Dec 2026 closes with illustrative IVs. Left: 10 contracts each gives US$452 of vega on AAPL versus US$173 on NVDA. Right: sizing to a US$500 vega budget gives 11 AAPL contracts versus 28 NVDA contracts.")

> **Worked example.** With a US$500 vega budget, an AAPL 45-day 325 call carries **US$45.24** of vega per contract, so 500 ÷ 45.24 = **11 contracts** (US$498 vega). An NVDA 45-day 125 call carries **US$17.26** of vega per contract, so 500 ÷ 17.26 = **28 contracts** (US$483 vega). Both trades now respond equally to a 1-point shift in implied volatility. Always cross-check against a hard dollar max-loss cap too, because NVDA's higher IV means larger percentage stock swings.

## Delta-hedging a share portfolio to a target exposure

If you hold a long-term portfolio of US shares and want to dial down market exposure ahead of a macro event without triggering capital gains taxes by selling stock, delta tells you how many index puts (or short futures) to use [3].

> **Worked example.** Suppose you hold a **US$500,000** US equity portfolio with a portfolio beta of **1.15** against SPY (closing at 696.15 on 16 December 2026 [4]).
> 1. **Current beta-weighted delta:** US$500,000 × 1.15 ÷ 696.15 = **826 SPY shares**.
> 2. **Target exposure (beta 0.50):** US$500,000 × 0.50 ÷ 696.15 = **359 SPY shares**.
> 3. **Delta to remove:** 359 − 826 = **−467 SPY shares**.
> 4. **Choose the hedge:** A 60-day SPY 680 put (20% IV, illustrative) has delta **−0.349** (−34.9 SPY deltas per contract) and costs US$13.86 (US$1,386 per contract). Dividing 467 ÷ 34.9 = **13.4**, so buying **13 contracts** (cost US$18,012, about 3.6% of the portfolio) removes **454 SPY deltas**, bringing net beta down to about 0.52.

![Delta-hedging a US$500,000 share portfolio with SPY puts](images/m08-portfolio-hedge.png "Instantaneous T+0 P&L of the US$500,000 equity portfolio unhedged (grey dashed, beta 1.15) versus hedged with 13 × 60-day SPY 680 puts (gold). Because long puts have positive gamma, the hedge grows stronger the further SPY falls, while keeping upside participation if SPY rallies.")

For smaller portfolios, Cboe's **XSP** (Mini-SPX, one-tenth of SPX, European-style and cash-settled with no early-assignment risk) offers the exact same mechanics in smaller US$100-multiplier increments [5].

> **Australian note.** Australian investors holding US shares through a US broker also carry **AUD/USD currency exposure**. An SPY put hedges US equity risk in US dollars; it does not hedge a rising Australian dollar. Treat equity beta and currency exposure as two separate decisions.

## Greek limits and a daily Greek risk report

Professional desks never open the market without a one-page **daily Greek risk report** comparing every exposure against written limits. A retail trader can run the exact same table in Excel (you will build one in this level's assessment):

| Metric | Current book | Written limit | Action if breached |
|---|---|---|---|
| Beta-weighted delta (SPY shares) | +132 | ±250 | Trim long delta or add SPY/XSP put hedge |
| 1% dollar gamma P&L | −US$480 | −US$1,000 | Close short-dated short-gamma legs |
| Daily theta | +US$85/day | +US$150 cap | Do not chase extra theta by shrinking strikes |
| Term-structure weighted vega | −US$340/pt | ±US$500 | Buy back front-month short vega or add wings |
| Worst stress cell (−15% / +10 IV) | −US$8,400 | −US$12,000 (12% NLV) | Reduce overall gross exposure immediately |

![Daily Greek risk report: book utilisation versus limits](images/m08-greek-report.png "Visual utilisation bar chart for an illustrative US$100,000 retail options book. Seeing every Greek as a percentage of its hard limit stops risk creeping up one trade at a time.")

## Reading and checking platform Greeks

If you open the exact same SPY option on two US brokers at the same second, you will often see slightly different deltas, thetas and vegas. That does not mean one broker is broken—it means they made different modelling choices [6][7]:

- **Pricing model.** Some platforms use European Black-Scholes-Merton even on American equity options; others use a binomial tree or Bjerksund-Stensland approximation. Near ex-dividend dates or deep in-the-money puts, the difference can be several delta points.
- **Implied volatility source.** Is IV solved from the **mid-quote** (best), the **last trade** (stale on illiquid strikes), or a smoothed **surface**? A stale last trade produces nonsense Greeks.
- **Dividend and rate assumptions.** A broker using a continuous yield q versus a discrete dividend table will show different call deltas and early-exercise behaviour right before an ex-date.
- **Theta clock.** Most platforms divide annual theta by 365 calendar days; some use 252 trading days or an exchange-adjusted clock around weekends.

> **Key point.** Always know which model and IV source your broker uses, and verify a sample option against an independent calculator—such as this course's [Greeks explorer](../tools/greeks-explorer.html)—before trusting automated Greek alerts.

## Summary

- Pick strikes by delta (16Δ ≈ 1 SD, 25Δ, 30Δ) so strike selection adapts automatically to price, time and IV.
- Size trades by a vega or gamma risk budget rather than an equal contract count across different stocks.
- Use beta-weighted delta to calculate the exact SPY or XSP hedge needed to reach a target portfolio beta.
- Maintain written Greek limits and a daily Greek risk report covering delta, 1% gamma, theta, weighted vega and stress-test P&L.
- Check your broker's model, IV source, dividend assumptions and theta clock so platform Greeks never surprise you.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer](../tools/greeks-explorer.html)
- [P&L attribution tool](../tools/pnl-attribution.html)

## Sources

1. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
2. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)* (ISBN 978-1-118-41673-0).
3. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
4. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for prices and betas)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
5. Cboe Global Markets, *XSP (Mini-SPX) Index Options product specifications*, <https://www.cboe.com/tradable-products/sp-500/xsp-options/specifications/> (accessed 17 December 2026).
6. Options Industry Council, *Understanding Options Greeks*, <https://www.optionseducation.org/advancedconcepts/understanding-options-greeks> (accessed 17 December 2026).
7. CME Group, *Options: The Greeks (CME Institute course)*, <https://www.cmegroup.com/education/courses/option-greeks/options-the-greeks-options-premium-and-the-greeks> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
