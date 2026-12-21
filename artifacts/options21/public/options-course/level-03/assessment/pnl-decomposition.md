# Exercise 2: Two-week P&L decomposition on real SPY data

**Goal:** Decompose the day-by-day and cumulative P&L of a live-market option position over two weeks into **delta**, **gamma**, **theta**, **vega** and **unexplained residual** contributions.

## Setup and data note

- **Period:** 2026-12-02 to 2026-12-16 (10 trading days, 14 calendar days).
- **Real market inputs:** Consolidated SIP daily SPY closes (opening at **US$738.86**, ending at **US$696.15**) and daily Cboe VIX closes (used as the implied volatility proxy, because historical option chain ticks are not included in the data feed; repeat this exercise with your broker's actual mid-quote option marks on your own trades).
- **Position:** Long **5 × SPY 740 calls**, 60 calendar days to expiry on 2026-12-02, r = 4.0%, q = 1.2%, revalued daily with Black-Scholes-Merton.

## Tasks

1. On each trading day, compute the starting Greeks (delta, gamma, theta, vega) from the prior day's close and IV.
2. Attribute the day's P&L into Delta·ΔS, ½·Gamma·ΔS², Theta·Δt (using actual calendar days elapsed, including weekends), and Vega·ΔIV.
3. Compare the sum of those four terms against the exact daily revaluation P&L to measure the daily **unexplained residual**.
4. Sum all 10 trading days and comment on which Greek drove the trade's result.

## Worked solution

![Two-week SPY call P&L attribution](images/pnl-decomp.png "Cumulative two-week Greek P&L attribution for long 5 SPY 740 calls from 2026-12-02 to 2026-12-16. Summing daily Greek contributions tracks exact full revaluation closely, leaving a small higher-order residual.")

| Date | SPY ($) | ΔS ($) | VIX (%) | ΔIV (pts) | Δt (d) | Exact ($) | Delta ($) | Gamma ($) | Theta ($) | Vega ($) | Resid ($) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 739.18 | +0.32 | 18.46 | +0.25 | 1 | +128 | +85 | +0 | -104 | +149 | -2 |
| 2026-12-04 | 728.08 | -11.10 | 21.67 | +3.21 | 1 | -987 | -2953 | +223 | -106 | +1893 | -43 |
| 2026-12-07 | 721.14 | -6.94 | 23.26 | +1.59 | 3 | -1009 | -1603 | +76 | -358 | +915 | -39 |
| 2026-12-08 | 724.36 | +3.22 | 21.83 | -1.43 | 1 | -217 | +680 | +16 | -126 | -782 | -4 |
| 2026-12-09 | 724.75 | +0.39 | 20.73 | -1.10 | 1 | -634 | +85 | +0 | -122 | -602 | +5 |
| 2026-12-10 | 703.50 | -21.25 | 26.23 | +5.50 | 1 | -1332 | -4576 | +774 | -117 | +2980 | -392 |
| 2026-12-11 | 705.29 | +1.79 | 23.25 | -2.98 | 1 | -1253 | +301 | +4 | -130 | -1442 | +15 |
| 2026-12-14 | 697.43 | -7.86 | 24.61 | +1.36 | 3 | -919 | -1260 | +90 | -346 | +641 | -44 |
| 2026-12-15 | 688.57 | -8.86 | 25.40 | +0.79 | 1 | -946 | -1246 | +106 | -116 | +337 | -27 |
| 2026-12-16 | 696.15 | +7.58 | 23.77 | -1.63 | 1 | +198 | +910 | +71 | -110 | -626 | -47 |
| **Total** | — | **-42.71** | — | **+5.56** | **14** | **-6971** | **-9578** | **+1360** | **-1635** | **+3462** | **-579** |

**Interpretation:** Exact P&L was **US$-6971** (Delta US$-9578, Gamma US$+1360, Theta US$-1635, Vega US$+3462), leaving a cumulative unexplained residual of just **US$-579** because Greeks were re-anchored daily.

## Marking rubric

| Criterion | Full marks require |
|---|---|
| Daily Greeks & calendar Δt (30%) | Correct daily re-anchoring of Greeks and exact calendar-day counts across weekends |
| Greek attribution formulas (40%) | Exact Delta, ½·Gamma·ΔS², Theta·Δt and Vega·ΔIV terms matching within US$5/day |
| Residual & commentary (30%) | Accurate unexplained residual and clear explanation of daily re-anchoring |

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
