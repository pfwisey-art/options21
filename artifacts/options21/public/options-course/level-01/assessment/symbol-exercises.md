# Level 1 assessment: ten OCC option symbol decoding exercises

Decode each symbol: underlying, call or put, strike, expiry date (including the weekday) and, where you can, the exercise style and settlement. Use the [OCC symbol decoder](../../tools/occ-symbol-decoder.html) only to check your answers.

1. `SPY   270319C00600000`
2. `QQQ   261231P00480000`
3. `SPXW  261218P05800000`
4. `TSLA  270115C00350000`
5. `NVDA  270618P00120000`
6. `IWM   270115C00225000`
7. `AAPL1 270115C00150000`
8. `XSP   270129P00575000`
9. `MSFT  280121C00500000`
10. `GLD   270917P00250500`

## Answers

1. `SPY   270319C00600000`: SPY (SPDR S&P 500 ETF Trust) call, strike $600, expiring Friday 19 March 2027 (the third Friday, so a standard monthly). American-style, 100 ETF units, physical delivery.
2. `QQQ   261231P00480000`: QQQ (Invesco QQQ Trust) put, strike $480, expiring Thursday 31 December 2026 (a daily and end-of-month expiry). American-style, 100 units.
3. `SPXW  261218P05800000`: S&P 500 index (SPXW root) put, strike 5800, expiring Friday 18 December 2026. SPXW series are PM-settled on the closing index value, European-style, cash-settled at $100 per point.
4. `TSLA  270115C00350000`: Tesla call, strike $350, expiring Friday 15 January 2027 (third Friday). American-style, 100 shares.
5. `NVDA  270618P00120000`: Nvidia put, strike $120, expiring Friday 18 June 2027 (third Friday). American-style, 100 shares.
6. `IWM   270115C00225000`: IWM (iShares Russell 2000 ETF) call, strike $225, expiring Friday 15 January 2027. American-style, 100 units.
7. `AAPL1 270115C00150000`: Apple call on an ADJUSTED root (AAPL1), strike $150, expiring Friday 15 January 2027. The numeral means a non-standard deliverable after a corporate action: check the OCC Information Memo before trading. (Hypothetical adjusted series for practice.)
8. `XSP   270129P00575000`: Mini-SPX (XSP) put, strike 575 (one-tenth of an S&P 500 level of 5,750), expiring Friday 29 January 2027. European-style, cash-settled, PM-settled, $100 multiplier.
9. `MSFT  280121C00500000`: Microsoft call, strike $500, expiring Friday 21 January 2028 (third Friday): a LEAPS-length expiry more than a year away. American-style, 100 shares.
10. `GLD   270917P00250500`: GLD (SPDR Gold Shares) put, strike $250.50, expiring Friday 17 September 2027 (third Friday). American-style, 100 units. The strike field 00250500 = 250.500.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).