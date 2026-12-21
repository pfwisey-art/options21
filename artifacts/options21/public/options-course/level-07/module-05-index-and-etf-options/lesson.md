# Module 5: Index and ETF options

*Level 7: Advanced and specialist structures · Module 5 of 10 · US listed options · about 16 minutes*

SPX, XSP, NDX and RUT versus SPY, QQQ and IWM: European cash settlement, AM opening versus PM closing settlement, Section 1256 tax rules, and hedging a diversified equity portfolio against basis risk.

**Learning objectives.** By the end of this module you will be able to:

- Compare SPX, XSP and SPY across contract size, exercise style, settlement and dividend/assignment risk
- Explain AM (opening-price SET) versus PM (SPXW closing) settlement mechanics and overnight gap risk
- Summarise US Section 1256 (60/40) tax treatment for broad-based index options as general information
- Size an index put hedge using beta-weighted notional and explain basis and correlation risk

**Watch:** [Index options versus ETF options (animated explainer, 112 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## Index options versus ETF options

If you want exposure to the S&P 500, you can trade **SPX** (S&P 500 Index options), **XSP** (Mini-SPX Index options) or **SPY** (SPDR S&P 500 ETF Trust options) [1] [2] [3]. The same index-versus-ETF choice exists for the Nasdaq-100 (**NDX** vs **QQQ**) and the Russell 2000 (**RUT** vs **IWM**).

Although they track the same underlying market, their contract specifications differ in four critical ways:

![SPX, SPXW/XSP and SPY compared](images/m05-spx-vs-spy.png "SPX and XSP are European-style and cash-settled; SPY is American-style and delivers 100 ETF shares.")

1. **Contract size.** At SPX 6,000, one SPX contract ($100 multiplier) controls **US$600,000** of notional — ten times one SPY contract (100 shares at $600 = US$60,000). **XSP** is one-tenth the size of SPX ($60,000 notional), giving smaller accounts European cash settlement without the $600,000 notional.
2. **Exercise style.** SPX and XSP are **European-style**: they can only be exercised at expiration. SPY is **American-style**: a short SPY call can be assigned early before a quarterly ex-dividend date, and deep in-the-money short puts can be assigned early when interest rates are high.
3. **Settlement.** SPX and XSP are **cash-settled**: at expiry, OCC debits or credits the exact cash difference between the settlement value and the strike. SPY settles **physically** into 100 shares of the ETF, creating pin risk and overnight equity exposure if a short option finishes near the strike.
4. **Liquidity and commissions.** One SPX contract replaces ten SPY contracts, cutting per-contract commissions and exchange fees for larger accounts. SPY, however, trades penny-wide on most near-term strikes, whereas XSP can occasionally have slightly wider spreads than SPY.

## AM opening settlement (SET) versus PM closing settlement

Standard third-Friday monthly SPX options are **AM-settled** [1]:

- Trading ceases at the close of business on the **Thursday** before expiration (4:15 pm ET).
- The final exercise-settlement value (**SET**) is calculated on **Friday morning** from the opening sales prices of each of the 500 component stocks in the S&P 500.

![AM opening settlement (SET) gap risk](images/m05-am-pm-risk.png "If overnight news moves the market between Thursday's close and Friday's opening print, holders of AM-settled SPX options have no way to close the option before SET is calculated.")

Because the 500 component stocks do not all open at the exact same second, SET can even print outside the intraday range of the cash S&P 500 index on Friday morning. By contrast, **SPXW** (weekly and daily SPX expiries) and **XSP** are **PM-settled** based on the 4:00 pm ET closing value of the index on expiry day — trading right up to the close [1] [2].

> **Warning.** Never leave a short AM-settled SPX option open past Thursday's close unless you deliberately accept overnight gap risk into Friday's SET print.

## US Section 1256 tax treatment (general information)

In the United States, broad-based index options such as SPX, XSP, NDX and RUT are generally classified as **Section 1256 contracts**. For US taxpayers, gains and losses on Section 1256 contracts are marked to market at year-end and taxed at a blended **60% long-term / 40% short-term** capital gains rate regardless of holding period, whereas equity and ETF options (such as SPY) are typically taxed as short-term capital gains when held under one year.

> **Australian note.** Section 1256 is a **US** tax rule for US taxpayers; it does not grant a 60/40 split under Australian tax law. Australian residents trading US index or ETF options are taxed under Australian rules (and must also consider AUD/USD currency movements). This is general information only — consult a qualified tax adviser.

## Hedging a diversified portfolio: beta and basis risk

Suppose you hold a **US$600,000** portfolio of US stocks with a portfolio **beta of 1.2** against the S&P 500, and SPX is at 6,000.

$$\text{Contracts needed} = \frac{\text{Portfolio value} \times \beta}{\text{SPX} \times 100} = \frac{600,000 \times 1.2}{6,000 \times 100} = 1.2 \text{ SPX contracts (or 12 XSP contracts)}$$

Using XSP (or SPY) lets you hedge **12 contracts** cleanly rather than rounding 1.2 SPX contracts to 1 or 2.

Even with the exact beta-weighted contract count, an index hedge carries **basis risk** and **correlation risk**:

![Index put hedging and basis risk](images/m05-basis-hedge.png "An index put caps S&P 500 beta, but cannot protect against your specific stocks underperforming the index.")

- **Basis risk:** if your portfolio is concentrated in five technology or resource stocks and those stocks fall 15% while the S&P 500 falls only 5%, the index puts will not cover the gap.
- **Correlation shift:** betas estimated in calm markets often jump or break down during sector rotations.
- **Currency risk (Australian investors):** hedging a USD portfolio with USD index puts leaves the AUD/USD exchange rate unhedged.

## Summary

- **SPX** ($100 × index) and **XSP** (1/10 SPX) offer European-style, cash-settled exposure with no early-assignment or dividend pin risk.
- **AM-settled SPX** monthly options stop trading Thursday afternoon and settle on Friday's opening print (**SET**), creating overnight gap risk; **SPXW** and **XSP** are PM-settled.
- Broad index options receive US Section 1256 (60/40) treatment for US taxpayers (general information; Australian residents follow Australian tax rules).
- Beta-weighted index hedges protect against broad market drops, not stock-specific basis risk.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Box spread implied rate calculator](../tools/box-spread-rate-calculator.html)

## Sources

1. Cboe Global Markets, *S&P 500 Index Options product specifications*, <https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/> (accessed 17 December 2026).
2. Cboe Global Markets, *XSP (Mini-SPX) Index Options*, <https://www.cboe.com/tradable_products/sp_500/mini_spx_options/> (accessed 17 December 2026).
3. Cboe Global Markets, *S&P 500 Suite of index options*, <https://www.cboe.com/tradable_products/sp_500/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
