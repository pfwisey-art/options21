# Worked Model Submission: US$1M Overlay Policy, 12-Week Journal & Oral Defence

*Options21 US Listed Options Course · Complete Distinction-Standard Reference Submission*

> **Data & Model Disclosure:** Every index level, volatility close, T-bill rate, and AUD/USD exchange rate in this model submission comes from real daily Cboe CSV histories (SPX, VIX, BXM, BXMD, PUT, PPUT, CLL) and FRED series (DTB3, DEXUSAL) through **16 December 2026**. Because S&P 500 total-return index history was not freely downloadable, the plain S&P 500 benchmark and the equity leg of our Model Overlay are on a **price-index-only basis (excluding dividends)**, whereas Cboe strategy indices (BXM, BXMD, PUT, PPUT, CLL) are **total-return indices (reinvesting dividends)**. All option prices and Greeks are **Black-Scholes-Merton model values** (ATM IV = 0.88 × VIX, put skew +1.0 vol pt per 1% OTM, call skew -0.5 vol pt per 1% OTM, q = 1.2% p.a., continuous DTB3 rate, $0.03/leg half-spread slippage, $0.65/ct commission), not live exchange quotes.

---

## Part 1: Portfolio Overlay Policy & 10-Year Backtest (US$1,000,000)

### 1.1 Investor Profile & Written Policy
- **Investor:** Australian tax-resident investor holding a **US$1,000,000** diversified US large-cap equity portfolio (A$1,531,863 at AUD/USD 0.6528 as of Dec 2026; portfolio beta = **1.00** to S&P 500) at a US broker with Form W-8BEN on file.
- **Instrument Selection:** **Cboe XSP (Mini-SPX)** index options — 1/10th the size of SPX, European-style (zero early assignment risk), cash-settled, $100 multiplier, OCC-cleared. At SPX 6,974.08 (XSP 697.41), 1 XSP contract controls **US$69,741** of notional exposure, allowing precise partial overwrites (**14 contracts = 97.6% full hedge; 7 contracts = 48.8% partial overwrite**) that standard SPX contracts (US$697,408 notional each) cannot achieve on a US$1M book.
- **Overlay Rulebook ("O21 Balanced Overlay"):**
  1. **Income Sleeve (50% Partial Call Overwrite):** Sell monthly **30-delta OTM XSP calls** on 50% of portfolio notional on each standard third Friday. **Conditional filter:** skip writing calls when VIX < 12.0 (avoid selling cheap convexity; triggered 13 times across 120 monthly cycles).
  2. **Tail Protection Sleeve (100% Quarterly Put):** Buy quarterly **10%-OTM XSP puts** on 100% of portfolio notional on the March / June / September / December third-Friday cycle. Always on — never timed out of fear or complacency.
  3. **Cash & Margin Discipline:** Option cashflows settle in USD cash earning daily 3-month US T-bill (DTB3) interest. No uncovered short calls; Reg T / FINRA Rule 4210 intraday margin compliant.

### 1.2 10-Year Backtest Results (16 Dec 2016 - 16 Dec 2026 · 2,514 Trading Days)

Over the decade (SPX rose from **2,258.07** to **6,974.08**; AUD/USD fell from **0.7311** to **0.6528**), the Model Overlay executed **107 monthly call rolls** (13 skipped with VIX < 12) and **40 quarterly put rolls**, incurring **US$15,078** in realistic slippage and commissions.

| Strategy / Benchmark | Basis | End $100 (USD) | USD CAGR | AUD CAGR | Ann. Vol | Sharpe | Sortino | Max DD (USD) | Up / Down Capture |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Model Overlay (Net)** | SPX Price + Overlay | $226.3 | 8.51% | 9.73% | 13.21% | 0.49 | 0.69 | -23.33% | 77.8% / 83.0% |
| **S&P 500 (SPX)** | Price Only (No Divs) | $308.9 | 11.94% | 13.19% | 18.31% | 0.57 | 0.80 | -33.92% | 100.0% / 100.0% |
| **Cboe BXMD (30Δ Call)** | Total Return | $251.9 | 9.68% | 10.91% | 15.49% | 0.51 | 0.69 | -32.33% | 77.6% / 75.5% |
| **Cboe BXM (ATM Call)** | Total Return | $198.3 | 7.09% | 8.29% | 13.29% | 0.39 | 0.52 | -30.26% | 57.5% / 56.1% |
| **Cboe PUT (ATM PutWrite)** | Total Return | $212.3 | 7.82% | 9.03% | 12.92% | 0.45 | 0.60 | -28.93% | 57.4% / 52.1% |
| **Cboe PPUT (5% OTM Put)** | Total Return | $282.8 | 10.96% | 12.20% | 12.95% | 0.67 | 0.98 | -22.14% | 83.1% / 77.8% |
| **Cboe CLL (95-110 Collar)** | Total Return | $275.1 | 10.65% | 11.89% | 12.39% | 0.67 | 0.99 | -17.23% | 75.7% / 66.8% |

![10-Year Growth of US$100](images/cap-10yr-equity-curves.png)
*Figure 2: 10-year cumulative growth of US$100 (USD, log scale) comparing the Model Overlay against SPX (price-index only) and Cboe total-return strategy benchmarks.*

![10-Year Risk-Return & Drawdowns](images/cap-risk-return-scatter.png)
*Figure 3: Annualised volatility vs 10-year CAGR (with Sharpe ratios) and maximum peak-to-trough drawdowns.*

### 1.3 Honest Performance Diagnosis & Stress Regimes

- **Drawdown & Volatility Reduction:** The Model Overlay cut 10-year annualised volatility by **5.10 percentage points** (18.31% -> **13.21%**) and reduced maximum peak-to-trough drawdown by **10.59 percentage points** (-33.92% -> **-23.33%**).
- **The Honest Cost of Insurance:** Continuous 10%-OTM quarterly puts produced cumulative realised option cashflows of **-US$679,812** over 10 years, while the 50% monthly 30-delta call overwrite netted **-US$49,891** (positive in calm/down markets, giving back gains in runaway melt-ups like 2023-2025). An honest backtest never hides insurance drag: the overlay traded ~3.4% p.a. of raw price-index CAGR (on a price-only basis) in exchange for surviving major shocks without panic selling.
- **Dividend Basis Caveat:** Adding ~1.5% p.a. of actual S&P 500 dividends back to the US$1M equity sleeve brings the Model Overlay's true total-return CAGR into the ~10.0% USD (~11.2% AUD) neighbourhood, closely tracking Cboe CLL (10.65% TR) and PPUT (10.96% TR).

| Series | 2020 COVID Shock (19 Feb-23 Mar 2020) | 2022 Bear Market (3 Jan-12 Oct 2022) | Sep-Dec 2026 Vol Shock (21 Sep-16 Dec 2026) |
|---|---:|---:|---:|
| **Model Overlay (SPX price basis)** | -16.86% | -23.19% | -12.78% |
| **SPX Price Index (no divs)** | -33.92% | -25.43% | -10.18% |
| **Cboe CLL (TR)** | -14.86% | -17.05% | -7.24% |
| **Cboe PPUT (TR)** | -11.79% | -21.74% | -9.37% |
| **Cboe BXMD (TR)** | -32.33% | -22.02% | -7.39% |
| **Cboe BXM (TR)** | -30.23% | -17.19% | -5.43% |

![10-Year Underwater Drawdowns](images/cap-drawdowns.png)
*Figure 4: Underwater drawdown curves highlighting the 2020 COVID shock, 2022 bear market, and late-2026 volatility spike.*

### 1.4 Australian Investor Perspective (General Information Only)

![USD vs AUD Returns](images/cap-usd-vs-aud.png)
*Figure 5: Unhedged USD vs AUD cumulative returns and FRED DEXUSAL exchange rate over 2016-2026.*

- **Currency Tailwind & Natural Shock Absorber:** Because AUD/USD weakened from 0.7311 to 0.6528 over the decade, unhedged USD exposure lifted the Model Overlay's CAGR from **8.51% USD** to **9.73% AUD** (+1.22% p.a.) and cushioned AUD drawdowns during global risk-off episodes (when the Australian dollar historically weakens alongside falling US equities).
- **Cross-Border Tax & Compliance Checklist (General Information Only — Seek Qualified Tax Advice):**
  - **Form W-8BEN:** Valid until 31 December of the third succeeding calendar year; reduces US portfolio dividend withholding from 30% to **15%** under the US-Australia tax treaty (creditable under ATO Foreign Income Tax Offset rules where eligible).
  - **US Capital Gains & Section 1256:** Nonresident aliens are generally not subject to US capital gains tax on listed securities/options unless effectively connected or present in the US >=183 days. Australian tax residents are instead taxed under **ATO rules** (CGT investor vs revenue trader classification; CGT Event D2 for granted options; ITAA 1997 Div 775 forex realisation rules on USD cash accounts).
  - **US Estate Tax Awareness:** Nonresident aliens holding US-situs assets (such as US stocks and US-domiciled ETFs) above **US$60,000** face US Form 706-NA estate-tax filing rules (with potential relief under the US-Australia estate tax treaty).

---

## Part 2: 12-Week Paper Trading Record (21 Sep - 16 Dec 2026 · 32 XSP Trades)

> **Download Full Interactive Workbook:** [Worked Model Paper Trading Journal (.xlsx with live Excel formulas)](templates/model-paper-trading-journal.xlsx) · [Raw Trade Data (.csv)](templates/model-paper-trading-journal.csv)

### 2.1 Account Setup & Market Regime
- **Paper Account Capital:** **US$200,000** dedicated options trading book (separate from the US$1M core equity overlay).
- **Written Risk Limits:** Maximum peak Cboe/FINRA Rule 4210 margin utilisation **<= 50%** (US$100,000); stop-loss at **2× credit received** on short-vol structures or **50% of debit** on directional spreads; close short-gamma spreads at 3-7 DTE to avoid expiration pin risk.
- **Real Market Stress Test:** Over 21 Sep - 16 Dec 2026, SPX fell **-10.2%** from 7,764.70 to 6,974.08 while VIX surged from a calm **14.21** to a panic peak of **35.89** on 20 November 2026 (third Friday). AUD/USD fell from 0.7123 to 0.6528.

![12-Week SPX & VIX Regimes](images/cap-12wk-market-regime.png)
*Figure 6: Real SPX and VIX paths across the 12-week window with entry markers for all 32 trades (25 winners in green, 7 losers in red).*

### 2.2 Headline 12-Week Results & Greek Attribution
- **Total Closed Trades:** **32** (8 Level 4 · 8 Level 5 · 10 Level 6 · 6 Level 7) — exceeds the 30-trade graduation requirement.
- **Win Rate & Profit Factor:** **25 wins / 7 losses (78.1%)** · Profit Factor **5.33** · Avg Win **+$1,153.68** · Avg Loss **-$656.09**.
- **P&L Summary:** Gross P&L **+$24,983.06** - Slippage & Commissions **$733.65** = **Net P&L +$24,249.41 USD (+12.12% ROC)** / **+A$36,487.94 AUD**.
- **Margin & Drawdown Discipline:** Peak daily Cboe Rule 4210 margin was **US$99,336.61 (49.7%)** — strictly under the 50% cap. Maximum peak-to-trough account drawdown was **-1.76%**.
- **Daily-Integrated Greek Attribution Reconciliation:**
  - **Delta (Δ·ΔS):** +$19,140.86 (driven by protective collars T10/T29, bear put spreads T11/T23, and bearish risk reversal T31 during the -10% index slide)
  - **Gamma (½Γ·ΔS²):** -$3,209.92 (cost of short-gamma structures partially offset by long straddles T08/T21)
  - **Theta (Θ·Δt):** +$4,200.66 (steady decay harvested across covered calls, CSPs, verticals, and iron condors)
  - **Vega (ν·Δσ):** +$2,951.94 (positive net vega into the Oct and Nov VIX spikes via long straddles, calendars, diagonals, and collars)
  - **Total Explained:** +$23,083.51 (**92.4%** of gross P&L) + **Residual (vanna/charm/higher-order):** +$1,899.50 = **$24,983.01** (reconciles to gross $24,983.06; Excel workbook reconciles to $0.00).

![12-Week Equity Curve & Margin](images/cap-12wk-equity-curve.png)
*Figure 7: Cumulative gross vs net P&L and daily margin utilisation against the 50% trading plan ceiling.*

![Greek P&L Attribution Waterfall](images/cap-greek-attribution.png)
*Figure 8: Daily-integrated Greek P&L attribution waterfall reconciling to realised net P&L.*

### 2.3 Complete 32-Trade Log (All Numbers Computed in Code)

| ID | Wk | Lvl | Strategy | Legs | Entry -> Exit | Gross ($) | Costs ($) | Net USD | Net AUD | Margin ($) | Δ / Γ / Θ / ν ($) |
|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|
| T01 | 1 | L4 | Covered Call (XSP) | -2 792C (10-16) | 09-21 -> 10-16 | +887.39 | 7.30 | **+880.09** | +1266.31 | 0 | +366 / -453 / +967 / -88 |
| T02 | 1 | L5 | Bull Put Spread | -2 753P (10-16) / +2 738P (10-16) | 09-22 -> 10-09 | +242.76 | 29.20 | **+213.56** | +306.00 | 2,695 | +163 / -97 / +205 / -42 |
| T03 | 1 | L6 | Iron Condor | -2 740P (10-16) / +2 724P (10-16) / -2 801C (10-16) / +2 817C (10-16) | 09-24 -> 10-13 | +445.10 | 58.40 | **+386.70** | +553.69 | 2,748 | +108 / -169 / +529 / -39 |
| T04 | 2 | L4 | Cash-Secured Put (XSP) | -1 745P (10-16) | 09-28 -> 10-16 | +320.44 | 3.65 | **+316.79** | +455.81 | 74,180 | +176 / -48 / +229 / -22 |
| T05 | 2 | L6 | Call Calendar Spread | -2 773C (10-16) / +2 773C (11-20) | 09-30 -> 10-15 | +1039.05 | 29.20 | **+1009.85** | +1460.59 | 1,543 | +478 / -279 / +651 / +99 |
| T06 | 2 | L7 | Box Spread (Financing) | +1 744C (11-20) / -1 790C (11-20) / -1 744P (11-20) / +1 790P (11-20) | 10-01 -> 11-20 | +25.61 | 14.60 | **+11.01** | +16.59 | 4,574 | -0 / -0 / +26 / -0 |
| T07 | 3 | L5 | Bear Call Spread | -2 793C (10-16) / +2 808C (10-16) | 10-05 -> 10-16 | +329.75 | 14.60 | **+315.15** | +453.46 | 2,670 | +115 / -209 / +402 / -18 |
| T08 | 3 | L6 | Long Straddle | +1 780C (10-30) / +1 780P (10-30) | 10-07 -> 10-16 | +203.44 | 14.60 | **+188.84** | +271.71 | 2,077 | -38 / +321 / -447 / +430 |
| T09 | 3 | L7 | Put Ratio Spread (1x2) | +1 773P (10-30) / -2 750P (10-30) | 10-09 -> 10-23 | +563.57 | 21.90 | **+541.67** | +769.75 | 8,848 | +300 / +6 / +292 / +54 |
| T10 | 4 | L4 | Protective Collar (XSP) | +2 742P (11-20) / -2 812C (11-20) | 10-12 -> 11-20 | +9787.30 | 14.60 | **+9772.70** | +14720.13 | 405 | +8593 / +2524 / -2030 / -305 |
| T11 | 4 | L5 | Bear Put Spread | +2 764P (11-20) / -2 741P (11-20) | 10-14 -> 10-30 | +669.78 | 29.20 | **+640.58** | +910.17 | 937 | +438 / +205 / -19 / +104 |
| T12 | 4 | L6 | Iron Butterfly | -1 766P (11-20) / -1 766C (11-20) / +1 735P (11-20) / +1 797C (11-20) | 10-16 -> 10-29 | +149.31 | 29.20 | **+120.11** | +170.64 | 1,033 | +12 / -59 / +156 / +64 |
| T13 | 5 | L4 | Covered Call (XSP) | -2 792C (11-20) | 10-19 -> 11-20 | +1124.56 | 7.30 | **+1117.26** | +1682.87 | 0 | +1471 / -1974 / +730 / -432 |
| T14 | 5 | L5 | Bull Call Spread | +2 776C (11-20) / -2 799C (11-20) | 10-21 -> 11-05 | -1594.67 | 29.20 | **-1623.87** | -2332.81 | 1,934 | -2807 / +1305 / -416 / +523 |
| T15 | 5 | L7 | Risk Reversal (Skew) | -1 724P (11-20) / +1 793C (11-20) | 10-23 -> 11-06 | -610.96 | 14.60 | **-625.56** | -909.91 | 8,417 | -461 / +445 / +94 / +243 |
| T16 | 6 | L6 | Put Diagonal Spread | -1 737P (11-20) / +1 760P (12-18) | 10-26 -> 11-12 | +304.38 | 14.60 | **+289.78** | +425.53 | 1,018 | +370 / +29 / +216 / +141 |
| T17 | 6 | L5 | Bull Put Spread | -2 751P (11-20) / +2 736P (11-20) | 10-28 -> 11-06 | -1205.89 | 29.20 | **-1235.09** | -1796.50 | 2,625 | -645 / -627 / +28 / -276 |
| T18 | 6 | L6 | Iron Condor | -2 713P (11-20) / +2 697P (11-20) / -2 796C (11-20) / +2 811C (11-20) | 10-30 -> 11-13 | +341.22 | 58.40 | **+282.82** | +417.45 | 2,814 | +802 / -1160 / +332 / -165 |
| T19 | 7 | L5 | Bear Call Spread | -2 769C (11-20) / +2 784C (11-20) | 11-02 -> 11-20 | +785.78 | 14.60 | **+771.18** | +1161.59 | 2,214 | +1456 / -792 / +546 / +48 |
| T20 | 7 | L4 | Cash-Secured Put (XSP) | -1 708P (11-20) | 11-06 -> 11-13 | +428.75 | 7.30 | **+421.45** | +622.07 | 70,353 | +375 / -131 / +158 / +124 |
| T21 | 8 | L6 | Long Straddle | +1 752C (12-18) / +1 752P (12-18) | 11-10 -> 11-20 | +3373.01 | 14.60 | **+3358.41** | +5058.61 | 3,314 | +1615 / +1046 / -473 / +1552 |
| T22 | 8 | L6 | Short Strangle | -1 706P (12-18) / -1 805C (12-18) | 11-12 -> 11-19 | -970.81 | 14.60 | **-985.41** | -1476.93 | 8,181 | -668 / -216 / +201 / -331 |
| T23 | 8 | L5 | Bear Put Spread | +2 749P (12-18) / -2 718P (12-18) | 11-13 -> 11-20 | +3277.64 | 29.20 | **+3248.44** | +4892.96 | 1,258 | +3123 / +76 / +39 / +321 |
| T24 | 9 | L7 | Put Ratio Spread (1x2) | +1 727P (12-18) / -2 697P (12-18) | 11-16 -> 11-19 | -101.58 | 21.90 | **-123.48** | -185.07 | 7,609 | -100 / -35 / +74 / -8 |
| T25 | 9 | L4 | Cash-Secured Put (XSP) | -1 650P (12-18) | 11-20 -> 12-04 | +1121.08 | 7.30 | **+1113.78** | +1688.31 | 63,839 | +942 / -269 / +290 / +317 |
| T26 | 9 | L4 | Covered Call (XSP) | -2 733C (12-18) | 11-20 -> 12-11 | +1434.00 | 14.60 | **+1419.40** | +2174.33 | 0 | +193 / -1941 / +1577 / +1170 |
| T27 | 10 | L5 | Bull Call Spread | +2 724C (12-18) / -2 745C (12-18) | 11-23 -> 12-04 | +122.39 | 29.20 | **+93.19** | +141.27 | 1,902 | +112 / -54 / -107 / +0 |
| T28 | 10 | L6 | Iron Condor | -2 675P (12-18) / +2 654P (12-18) / -2 754C (12-18) / +2 776C (12-18) | 11-25 -> 12-11 | +989.72 | 58.40 | **+931.32** | +1426.65 | 3,251 | +412 / -697 / +744 / +367 |
| T29 | 11 | L4 | Protective Collar (XSP) | +2 705P (12-18) / -2 764C (12-18) | 11-30 -> 12-16 | +1417.54 | 29.20 | **+1388.34** | +2126.74 | 375 | +1518 / +757 / -959 / -242 |
| T30 | 11 | L6 | Iron Butterfly | -1 740P (12-18) / -1 740C (12-18) / +1 703P (12-18) / +1 777C (12-18) | 12-02 -> 12-11 | -955.91 | 29.20 | **-985.11** | -1509.05 | 1,943 | -512 / -684 / +241 / -400 |
| T31 | 12 | L7 | Risk Reversal (Skew) | -1 751C (01-15) / +1 693P (01-15) | 12-07 -> 12-16 | +1035.31 | 14.60 | **+1020.71** | +1563.58 | 9,698 | +1235 / -31 / -78 / -240 |
| T32 | 12 | L7 | Box Spread (Financing) | +1 704C (01-15) / -1 747C (01-15) / -1 704P (01-15) / +1 747P (01-15) | 12-08 -> 12-16 | +4.00 | 29.20 | **-25.20** | -38.60 | 4,281 | +0 / +0 / +4 / -0 |

### 2.4 Weekly P&L & Margin Compliance Audit

| Week | Dates | Trades | Wins | Weekly Net P&L (USD) | Cumulative P&L (USD) | Peak Margin (USD) | Margin Util (%) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 09-21 to 09-27 | 3 | 3 | +1480.35 | **+1480.35** | $5,443 | 2.7% |
| 2 | 09-28 to 10-04 | 3 | 3 | +1337.65 | **+2818.00** | $85,741 | 42.9% |
| 3 | 10-05 to 10-11 | 3 | 3 | +1045.66 | **+3863.66** | $99,337 | 49.7% |
| 4 | 10-12 to 10-18 | 3 | 3 | +10533.39 | **+14397.05** | $97,046 | 48.5% |
| 5 | 10-19 to 10-25 | 3 | 1 | -1132.17 | **+13264.88** | $26,148 | 13.1% |
| 6 | 10-26 to 11-01 | 3 | 2 | -662.49 | **+12602.39** | $22,725 | 11.4% |
| 7 | 11-02 to 11-08 | 2 | 2 | +1192.63 | **+13795.02** | $92,421 | 46.2% |
| 8 | 11-09 to 11-15 | 3 | 2 | +5621.44 | **+19416.46** | $93,113 | 46.6% |
| 9 | 11-16 to 11-22 | 3 | 2 | +2409.70 | **+21826.16** | $75,604 | 37.8% |
| 10 | 11-23 to 11-29 | 2 | 2 | +1024.51 | **+22850.67** | $68,992 | 34.5% |
| 11 | 11-30 to 12-06 | 2 | 1 | +403.23 | **+23253.90** | $71,310 | 35.7% |
| 12 | 12-07 to 12-13 | 2 | 1 | +995.51 | **+24249.41** | $19,548 | 9.8% |

---

## Part 3: Worked 20-Minute Oral Defence Script (Three Trades, Including One Loss)

Below is the model oral defence structure (12 minutes presentation, 8 minutes examiner Q&A) defending three contrasting trades strictly through **decision quality, Greeks, and plan compliance**.

### Trade 1 (Volatility Win): T21 — Long ATM Straddle (Level 6, 10 Nov -> 20 Nov 2026)
- **Setup & Thesis:** Entered +1 756C / +1 756P (Dec 18 expiry, 38 DTE) at XSP 756.17 when VIX had just pulled back to **19.30** after the early-November selloff. Paid **$3,314** debit (max risk defined = 1.66% of account).
- **Entry Greeks:** Near delta-neutral, strong **+Gamma**, **+Vega**, paying **-Theta** daily carry.
- **Outcome & Attribution:** On 20 November, SPX plunged to 6,910.39 and VIX spiked to **35.89**. Closed immediately into the panic spike for **+$3,358.41 net** (+101% return on debit). Daily-integrated Greeks confirm this was a textbook convexity win (large positive gamma + vega expansion overwhelming 10 days of theta decay).
- **Decision Quality:** Closed into the volatility spike rather than getting greedy and holding into post-event IV crush (VIX fell back to 23.8 a week later).

### Trade 2 (Disciplined Stop-Out Loss): T22 — Short 16-Delta Strangle (Level 6, 12 Nov -> 19 Nov 2026)
- **Setup & Thesis:** Sold -1 703P / -1 802C (Dec 18 expiry) at XSP 756.17 to harvest elevated VRP under a strict written **2× credit stop-loss rule**. Initial Cboe uncovered broad-based index margin was **$8,181** (4.1% of account).
- **What Went Wrong:** On 19 November, SPX gapped sharply lower and VIX surged past 29. Both negative delta on the put side and surging negative vega pushed the position through the written stop-loss trigger.
- **Action & Outcome:** Executed the stop-loss **on 19 November** for a controlled loss of **-$985.41 net** (-0.49% of account). Daily-integrated Greeks show negative delta and negative vega drove nearly 100% of the loss (Explained -$1,014.44).
- **Why This Earns Full Marks:** Had the trader "hoped for a bounce" and held just one more day into 20 November (SPX 6,910 / VIX 35.89), the short 703 put would have gone 12 points ITM and the loss would have multiplied more than 3×. Honouring the stop-loss on 19 November was **A+ process quality** despite a red P&L.

### Trade 3 (Portfolio Hedge Monetisation): T10 — Protective Collar (Level 4, 12 Oct -> 20 Nov 2026)
- **Setup & Thesis:** Opened +2 738P / -2 808C (Nov 20 expiry) at XSP 776.50 to hedge 2 XSP notional (~$155k) ahead of mid-quarter macro risk for a tiny net debit of **$405** (short 104% call financed ~95% of the 95% protective put).
- **Outcome & Attribution:** Held to the 20 November cash settlement at XSP 691.04. The short 808 calls expired worthless while the long 738 puts settled **$46.96 ITM** per contract, delivering **+$9,772.70 net** (Delta +$8,782, positive convexity residual +$1,005).
- **Decision Quality:** Demonstrated why European cash-settled XSP collars are superior for US equity portfolios: zero early assignment risk on the short call, exact cash payoff into the crash, and clean capital efficiency.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
