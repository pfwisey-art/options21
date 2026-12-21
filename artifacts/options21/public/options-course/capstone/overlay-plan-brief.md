# Capstone Brief: Portfolio Overlay Plan, 12-Week Paper Trading Record & Oral Defence

*Options21 US Listed Options Course · Professional Stage · 10-15 hours · US listed options (Cboe / OCC)*

Graduation from the Options21 US Listed Options Course requires passing every level assessment plus this four-part Capstone. It proves you can perform two distinct professional tasks: **designing and backtesting an institutional-style portfolio option overlay**, and **executing a disciplined, Greek-reconciled volatility trading book** under a written plan.

![Capstone Graduation Architecture](images/cap-architecture.png)
*Figure 1: Four assessed components and graduation standards for the Options21 Capstone.*

## Part 1: Portfolio Overlay Proposal & 10-Year Backtest (35 marks)

Design a written **Option Overlay Investment Policy** and a **10-year historical backtest** for a **US$1,000,000 diversified US equity portfolio** (beta 1.00 to the S&P 500) held by an Australian tax-resident investor via a US broker.

### Required Sections
1. **Mandate & Investor Baseline:** Portfolio size (USD and AUD), equity holdings, beta, account approval level, margin regime (Reg T / FINRA Rule 4210 intraday margin effective 4 June 2026), and permitted US-listed instruments (e.g. Cboe **XSP** Mini-SPX or **SPX** European cash-settled index options, OCC-cleared).
2. **Overlay Rulebook (Income, Protection & Rebalancing):** Explicit strike/delta selection rules, tenor and roll schedule (e.g. third-Friday monthly/quarterly cycles), notional coverage percentages (e.g. partial call overwrite + tail put), and conditional volatility filters (e.g. VIX regime rules).
3. **Beta-Weighted Sizing & Greek Risk Limits:** Exact contract sizing formula, net beta-weighted delta range, aggregate short vega cap, peak margin utilisation ceiling, and written breach remediation steps.
4. **10-Year Backtest & Cboe Benchmark Comparison:** Compute CAGR (USD and AUD), annualised volatility, Sharpe ratio (using actual 3-month T-bill rates), Sortino ratio, maximum drawdown, Calmar ratio, and upside/downside capture against:
   - The plain **S&P 500 Price Index (SPX)** — *explicitly disclose "price-index only (excludes dividends)" where S&P 500 total-return data is unavailable*, and
   - Matching **Cboe Strategy Benchmark Indices** (BXM, BXMD, PUT, PPUT, CLL) — *noting these are total-return indices that reinvest dividends*.
5. **Stress Regimes & Australian Cross-Border Context (General Information Only):** Audit performance in the 2020 COVID shock, 2022 bear market, and Sep-Dec 2026 volatility spike. Include realistic execution costs (slippage + commissions) and a general-information checklist covering AUD/USD currency translation, Form W-8BEN (15% US-Australia treaty dividend withholding), ATO CGT/Div 775 forex/FITO record-keeping, and US Form 706-NA estate-tax awareness.

> **Download Part 1 Fill-in Templates:**
> - [Overlay Plan Template — Printable / Editable HTML](templates/overlay-plan-template.html)
> - [Overlay Plan Template — Word Document (.docx)](templates/overlay-plan-template.docx)
> - [Overlay Plan Sizing & Benchmark Calculator — Excel (.xlsx with live formulas)](templates/overlay-plan-template.xlsx)

## Part 2: 12-Week Paper Trading Record (35 marks)

Run a **12-week paper trading book** (recommended starting capital US$100,000-US$200,000 in a broker paper account or reproducible Python/Excel simulation on live or real historical data) logging **at least 30 closed trades across Levels 4-7 strategies**:
- **Level 4 (Income & Equity Overlays):** Covered calls, cash-secured puts, protective puts, collars.
- **Level 5 (Vertical Spreads):** Bull put, bear call, bull call, and bear put verticals.
- **Level 6 (Volatility & Time Structures):** Iron condors, iron butterflies, straddles, strangles, calendars, diagonals.
- **Level 7 (Advanced & Specialist):** Risk reversals (skew), ratio spreads, box spreads (financing benchmark), index/VIX hedges.

### Mandatory Deliverables for Part 2
- **Complete Trade Log:** Entry/exit dates, legs, strikes, expiry, fills, realistic slippage and commissions, gross and net P&L (USD and AUD), and return on margin.
- **Daily-Integrated Greek P&L Attribution:** Decompose every trade's P&L into Delta (Δ·ΔS), Gamma (½Γ·ΔS²), Theta (Θ·Δt), Vega (ν·Δσ), and Residual, reconciling Gross P&L = Explained + Residual to the dollar.
- **Margin & Risk Compliance Tracker:** Weekly peak initial margin under Cboe Rule 10.3 / FINRA Rule 4210 against your written margin ceiling (recommended <=50%).
- **Adjustment Log & Written Self-Review:** Document every stop-loss, roll, or early exit against your written trading plan.

> **Download Part 2 Journal Templates:**
> - [12-Week Paper Trading Journal — Excel (.xlsx with live formulas & reconciliation)](templates/paper-trading-journal.xlsx)
> - [12-Week Paper Trading Journal — Printable HTML](templates/paper-trading-journal.html)
> - [12-Week Paper Trading Journal — CSV Starter](templates/paper-trading-journal.csv)

## Part 3: 20-Minute Oral Defence (15 marks)

Present **three trades** from your 12-week paper trading record—**including at least one losing trade**—in a structured 20-minute walkthrough (12 minutes presentation, 8 minutes examiner Q&A). You are assessed strictly on **decision quality, Greek literacy, and adherence to your written trading plan**, never on whether a trade got lucky.

## Part 4: Comprehensive Final Exam (15 marks)

Complete the [40-question Capstone Final Exam](final-exam.html) spanning Levels 1-10 and the US Regulation & Tax module. Pass mark: **32/40 (80%)**.

## Recommended Practice Tools & Course Reading List

- **Practice portals:** OIC Options Academy & Strategy Guide, Cboe Options Institute portal, CME Institute Greeks & CVOL courses, broker paper-trading accounts with live risk-graphs and Greeks, and the [Capstone Overlay Backtest & XSP Sizing Explorer](tools/overlay-backtest-explorer.html).
- **Core reading list (course order):** Lawrence McMillan (*Options as a Strategic Investment*, L1-8); John Hull (*Options, Futures, and Other Derivatives*, L2-3, L7); Sheldon Natenberg (*Option Volatility and Pricing*, L2-6, L10); Dan Passarelli (*Trading Option Greeks*, L3, L9); Euan Sinclair (*Volatility Trading*, L6, L10; *Positional Option Trading*, L9-10); Nassim Taleb (*Dynamic Hedging*, L3, L10); Jim Gatheral (*The Volatility Surface*, L10); Espen Haug (*The Complete Guide to Option Pricing Formulas*, L2, L7); Colin Bennett (*Trading Volatility*, L7, L10).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
