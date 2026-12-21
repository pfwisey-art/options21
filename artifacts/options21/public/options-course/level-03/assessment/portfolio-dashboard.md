# Exercise 3: Portfolio Greeks dashboard in Excel

**Goal:** Build a live, formula-driven Excel portfolio Greeks dashboard that aggregates delta, beta-weighted SPY delta, 1% dollar gamma, daily theta, raw vega and term-structure-weighted vega across multiple stocks and expiries, with automatic limit-breach flags.

## Download starter / reference workbook

- [portfolio-greeks-dashboard.xlsx](portfolio-greeks-dashboard.xlsx) (complete Excel workbook with live Black-Scholes-Merton formulas, five sample US positions and automated risk-limit checks)

## Tasks

1. **Position table:** Enter five positions (long 5 AAPL 330 calls, short 3 NVDA 120 puts, long 200 MSFT shares, short 2 TSLA 380 calls, and long 2 SPY 670 protective puts) with spot prices, strikes, DTE, IV, dividend yield and 1-year beta against SPY.
2. **Formula columns:** Implement d1, d2, BSM option price, position delta (shares), dollar delta, **SPY beta-weighted delta** (Dollar Delta × Beta ÷ SPY Price), **1% dollar gamma P&L** (½ × Pos Gamma × (0.01 × S)²), daily calendar theta, raw vega and **term-structure-weighted vega** (Raw Vega × √(30 ÷ DTE)).
3. **Portfolio totals & risk limits:** Sum the portfolio row and add an IF(...) status panel checking four hard limits: ±250 SPY beta-weighted shares, −US$1,000 1% gamma P&L, ±US$150/day theta, and ±US$500 weighted vega.
4. **What-if stress check:** Test changing SPY from 696.15 down 10% (to 626.54) and raising IV by +10 vol points across all legs; record how the protective SPY puts soften the portfolio drawdown.

## Marking rubric

| Criterion | Full marks require |
|---|---|
| BSM Greek formulas (35%) | Live Excel formulas (no hardcoded Greeks) handling calls, puts and stock rows cleanly |
| Cross-underlying aggregation (30%) | Correct SPY beta-weighted delta, 1% dollar gamma and √(30/DTE) weighted vega |
| Automated risk-limit panel (20%) | Dynamic IF() breach alerts that trigger when limits are exceeded |
| Stress-test commentary (15%) | Accurate P&L and Greek shift under a −10% / +10 IV shock |

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
