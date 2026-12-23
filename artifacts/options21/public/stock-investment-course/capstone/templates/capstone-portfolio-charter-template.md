# Capstone Portfolio Charter: 26-Week Live-Sim

**Learner:** ______________________  **Charter version / date:** ______________________  **Signed before week 1:** Yes / No

General educational simulation only. The live-sim is a paper portfolio run forward in real time for learning; it is not a recommendation to buy, sell or hold any security.

## 1. Purpose and mandate

| Item | Statement |
|---|---|
| Purpose of the simulation | |
| Hypothetical starting capital | |
| Base currency (USD / AUD) | |
| Start date (first Friday snapshot) | |
| End date (week 26 Friday snapshot) | |

## 2. Universe

| Item | Statement |
|---|---|
| Universe used (house 38-stock or own 20-40 stock universe) | |
| Prior and inclusion rules | |
| Known hindsight and survivorship biases | |
| Point-in-time membership log location | |

## 3. Variant and gates

| Item | Statement |
|---|---|
| Variant (T1 / T2 / T3 / T3b / T4) and reason | |
| IQS gate (house: at least 60.0, point-in-time filings only) | |
| RRG entry gate (weekly RRG v16, Leading / Improving conditions) | |
| Market gate and equity cap (if used) | |

## 4. Portfolio construction

| Rule | House setting | My setting (if different, with reason) |
|---|---|---|
| Maximum positions | 8 | |
| Weighting | Inverse 20-day volatility, scaled by active positions / 8 | |
| Single-stock cap | 18%; capped excess stays in cash | |
| Winner trim | Trim back to 18% only above 22% | |
| Top-ups | Underweight by > 2.5% of equity; minimum US$500 | |

## 5. Exits, stops and drawdown protocol

| Rule | House setting | My setting |
|---|---|---|
| RRG exit | Sell at next Monday open on rotation to Lagging; hold through Weakening | |
| Initial stop | Entry minus 4.5 x ATR(14) | |
| Trailing stop | max(previous stop, peak close minus 4.5 x current ATR(14)); daily close check, next-open execution | |
| Drawdown protocol (Level 8) | | |

## 6. Costs and execution

| Item | Statement |
|---|---|
| Cost per side (house backtest baseline 5 bps) | |
| FX conversion cost assumption | |
| Simulated fill price (Monday open) | |
| Holiday rule | |

## 7. Currency basis

| Item | Statement |
|---|---|
| Reporting currency | |
| Hedged / unhedged | |
| FX rate source | |

## 8. Benchmarks (declared before the run)

| Benchmark | Series | Currency basis |
|---|---|---|
| SPY | Total return | |
| QQQ | Total return | |
| ASX 200 | Accumulation index | |

## 9. Records

- 26-week execution log (one row per Friday snapshot, one row per order)
- Investment Cards: minimum 10 across the run, all 10 standard fields, completed before each new buy
- Monday order tickets with the rule that triggered each order
- Exception log: missed weeks, data errors, rule departures, corporate actions
- Data sources and timestamps

## 10. Reviews, change control and governance

| Item | Statement |
|---|---|
| Mid-run review date (week 13) | |
| Final review date (week 26) | |
| Change-control rule (changes only in writing, dated, before they apply) | |
| Keep / pause / revise thinking (Level 10) | |

## 11. Australian tax and regulatory awareness (general education only)

| Item | Notes |
|---|---|
| Investor vs share trader treatment | |
| AUD cost-base and parcel records | |
| Franking credits / W-8BEN for US dividends | |
| Legislated CGT change from 1 July 2027 | |
| General vs personal advice boundary (s949A(2)) | |

## Declaration

I fixed this charter before the first simulated trade. Any later change will be written, dated and explained.

Signature: ______________________  Date: ______________________

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
