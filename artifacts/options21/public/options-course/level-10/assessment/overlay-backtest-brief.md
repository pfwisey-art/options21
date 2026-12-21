# Part C: overlay backtest with costs

**Weight:** 30% of the Level 10 assessment. **Time:** about 3 hours.

## Task

Using the Cboe benchmark index histories (free CSV downloads from Cboe) and the 3-month Treasury bill rate (FRED series DTB3), evaluate option overlays on the S&P 500 over the **ten years from November 2016 to November 2026**, using monthly closes.

1. Compute annualised return, annualised volatility, maximum drawdown and Sharpe ratio (excess over T-bills) for **BXM** (buy-write), **PUT** (put-write), **PPUT** (protective put) and the **S&P 500**.
2. Explain why comparing these indices with the SPX **price** index is biased, and in which direction. Suggest how to fix it.
3. Apply an implementation cost of **0.75% a year** to BXM and report the effect.
4. Write a one-page recommendation: which overlay, if any, suits a long-term investor who wants income, and what the evidence does and does not show. Refer to Module 6's warnings on backtests.

## Data notes

- BXM, PUT and PPUT are Cboe total-return benchmark indices: they include dividends and collateral interest.
- The SPX index is a price index. An S&P 500 total-return series was not available to us when this assessment was built; if you can obtain one (for example SPXT), use it.
- State your data source, download date and every calculation.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
