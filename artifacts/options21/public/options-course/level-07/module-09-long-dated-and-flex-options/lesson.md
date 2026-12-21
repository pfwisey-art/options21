# Module 9: Long-dated and customised options: LEAPS and FLEX

*Level 7: Advanced and specialist structures · Module 9 of 10 · US listed options · about 15 minutes*

Options extending up to three years (LEAPS) and custom exchange-cleared contracts up to 15 years (FLEX): how vega and rho dominate long tenors, how Reg T treats LEAPS, and how US FLEX compares with Australian LEPOs.

**Learning objectives.** By the end of this module you will be able to:

- Describe Cboe LEAPS specifications (up to 3 years) and explain why vega and rho dominate long-dated Greeks
- Compare deep-ITM LEAPS stock replacement with owning shares directly (cost, leverage, dividends and margin)
- Detail Cboe FLEX specifications (1-contract minimum, penny strikes, up to 15 years, American or European)
- Contrast US FLEX and LEAPS with ASX LEPOs for Australian readers

**Watch:** [LEAPS and FLEX options (animated explainer, 91 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## LEAPS: options up to three years

**LEAPS** (Long-Term Equity Anticipation Securities) are standard exchange-listed options with expirations extending **up to three years** on US stocks, ETFs and indexes such as SPX and XSP [1].

Stretching expiration from 30 days to two or three years completely changes which Greeks drive your P&L:

![Why vega and rho dominate long-dated LEAPS](images/m09-leaps-greeks.png "Gamma and daily theta fade into the background on multi-year options, while vega and interest-rate sensitivity (rho) grow several times larger.")

- **Vega scales roughly with √T.** A 2-year ATM SPY call has nearly five times the vega of a 30-day call. A 3-point shift in long-dated implied volatility can easily outweigh weeks of stock movement.
- **Rho scales roughly with T.** On a 30-day option, interest rates barely matter. On a 2- or 3-year LEAPS call, a 1% jump in interest rates adds substantial value because the call implicitly finances the strike price over multiple years.
- **Reg T margin.** Under Cboe and FINRA rules, listed options with **more than nine months** to expiration may be purchased on margin (75% of cost) rather than paid 100% in cash [2].

## Deep-ITM LEAPS as stock replacement

Many investors use a deep-in-the-money LEAPS call (0.80 to 0.90 delta) as a capital-efficient alternative to buying 100 shares — the same long leg that powers the **poor man's covered call** in Level 6.

![Deep-ITM LEAPS call versus owning 100 shares](images/m09-leaps-cost.png "A two-year 500 SPY call costs less than a third of 100 shares and caps downside risk at the debit, in exchange for forgoing dividends and paying time/financing cost.")

Weigh three trade-offs before replacing shares with LEAPS:

1. **No dividends.** Call holders do not receive cash dividends (though expected dividends lower the call's entry price).
2. **Expiration.** Shares can be held forever through a bear market; a LEAPS call expires.
3. **Liquidity.** Bid-ask spreads on 2- and 3-year strikes are wider than on 30-day options. Always enter with patient limit orders near mid-price.

## Cboe FLEX options: custom terms with OCC clearing

Historically, if an institution wanted an option with an exact strike (say 6,012.50), a specific non-standard maturity (say 4.5 years), or European exercise on an ETF, it had to negotiate an **over-the-counter (OTC)** contract with an investment bank — taking on counterparty credit risk.

**Cboe FLEX** (FLexible EXchange) options solve that problem by bringing customisation onto a regulated US exchange with full **OCC central clearing** [3]:

![Standard listed options versus Cboe FLEX options](images/m09-flex-vs-std.png "FLEX options let institutions and qualified traders tailor strike, expiry and exercise style while keeping OCC clearing.")

Key Cboe FLEX specifications [3]:

- **Minimum size:** just **1 contract** (both equity and index FLEX).
- **Strikes:** any strike in penny increments or expressed as a percentage of the underlying price.
- **Expiration:** any business day **up to 15 years** out.
- **Exercise style:** choice of **American** or **European** exercise (equity FLEX physically delivers shares; index FLEX — including SPX, XSP, RUT, DJX, MXEA and MXEF — settles in cash).

Today, FLEX options are the engine behind the booming US market for **defined-outcome (buffer) ETFs**, which package one-year European FLEX call and put spreads on SPY or SPX to deliver capped upside with a defined downside buffer inside a standard ETF wrapper.

> **Australian note.** Australian readers may recall **ASX LEPOs** (Low Exercise Price Options — deep-ITM European options with a 1-cent strike that behaved like margined share futures). The US market has no direct LEPO equivalent; instead, US traders use deep-ITM LEAPS, synthetic stock (long call + short put), single-stock/index futures or FLEX options depending on their objective.

## Summary

- **LEAPS** extend up to 3 years; **vega** and **rho** dominate their risk, and listed contracts with >9 months left are 75% marginable under Reg T.
- Deep-ITM LEAPS calls offer capital-efficient stock replacement with capped downside, at the cost of dividends and a fixed expiry date.
- **Cboe FLEX** options allow custom strikes, dates up to 15 years and American/European style with a 1-contract minimum and OCC central clearing.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Box spread implied rate calculator](../tools/box-spread-rate-calculator.html)

## Sources

1. Cboe Global Markets, *Equity LEAPS Options Product Specifications*, <https://www.cboe.com/tradable_products/equity_indices/leaps_options/specifications> (accessed 17 December 2026).
2. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
3. Cboe Global Markets, *FLEX Options Contract Specifications*, <https://www.cboe.com/tradable-products/equity-indices/flex-options/specifications> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
