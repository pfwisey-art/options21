# Level 9 Capstone: Written Trading Plan & 20-Trade Paper Journal

## Part A — Written Trading Plan (60 points)

Draft a concise **one- to two-page Written Trading Plan** for a US$100,000 Regulation T margin account traded by an Australian resident (AWST time zone). Your plan must specify all six sections from Module 1:
1. **Universe & strategy edge** (permitted Tier-1/Tier-2 underlyings, strategies, prohibited events).
2. **Entry criteria** (DTE, delta, IV rank, max bid-ask spread).
3. **Position sizing & margin budget** (per-trade risk %, correlated heat cap, max Reg T margin utilisation).
4. **Exit & adjustment rules** (profit target, loss trigger, max-one-roll gate, pre-expiry close rule).
5. **Execution & AWST workflow** (complex limit orders, GTC targets, Thursday night AWST expiry rule).
6. **Circuit breakers & quarterly review** (monthly drawdown pauses and attribution schedule).

## Part B — 20-Trade Paper Journal Template & Audit (40 points)

Log **20 consecutive paper trades** following your plan, then calculate: Win Rate, Average Win, Average Loss, **Expectancy ($ and R)**, **Profit Factor**, **Process Compliance %**, and one concrete rule refinement backed by your journal data.

### Journal template (with 3 worked sample rows)

| # | Open / Close | Underlying & Strategy | Fill vs Mid | 1R Risk ($) | Net P&L ($) | R-Mult | MAE / MFE | Plan OK? | AUD/USD | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 05 Nov / 24 Nov | SPY 35d 660/655 Put Spread (2x) | $1.48 vs $1.50 | $704 | +$142 | +0.20R | -$90 / +$155 | Yes | 0.652 / 0.648 | GTC 50% target filled overnight |
| 2 | 10 Nov / 26 Nov | QQQ 38d 500/495 Put Spread (2x) | $1.55 vs $1.56 | $690 | -$318 | -0.46R | -$330 / +$40 | Yes | 0.650 / 0.646 | Hit 2x credit stop; closed cleanly |
| 3 | 14 Nov / 18 Nov | NVDA Earnings Strangle (1x) | $4.10 vs $4.35 | $1,500 | -$640 | -0.43R | -$680 / +$20 | **No** | 0.649 / 0.647 | Off-plan earnings trade; wide spread |
| 4..20 | *(your paper trades)* | ... | ... | ... | ... | ... | ... | ... | ... | ... |

---

## Marking rubric (100 points)

| Criterion | Weight | Strong standard |
|---|---|---|
| 1. Plan completeness & clarity | 20 | All 6 sections testable, concise (<=2 pages), no vague rules |
| 2. Sizing, heat & Reg T margin | 20 | <=1.5% risk/trade, explicit heat cap & <40% Reg T utilisation |
| 3. Expiry, dividend & execution rules | 20 | Closes before Friday expiry (Thu AWST), ex-div check, complex limits only |
| 4. 20-trade journal completeness | 20 | All fields logged including slippage vs mid, 1R, MAE/MFE, Process Score & AUD/USD |
| 5. Quantitative audit & attribution | 20 | Accurate Expectancy, Profit Factor, on-plan vs off-plan split, data-backed refinement |

---

## Model trading plan summary

<details><summary>Open model one-page trading plan</summary>

- **Account:** US$100,000 US Reg T margin account (above $2,000 minimum; monitoring FINRA's 4 June 2026 intraday margin rules).
- **Universe:** Tier-1 liquid index ETFs and cash-settled indices only (SPY, QQQ, IWM, XSP). Strategies: 30–45 DTE defined-risk credit vertical spreads and iron condors. Prohibited: single-stock earnings plays, Tier-3 chains (spread >$0.10), uncovered calls.
- **Entry:** 35–45 DTE, 16–20 delta short strike, IV rank >= 25%, bid-ask spread <= 5% of net credit.
- **Sizing & margin:** Max **1.0%** equity risk per trade (1R = US$1,000); max **6.0%** total correlated equity heat; max **35%** Reg T margin utilisation (65% excess liquidity buffer in T-bills/cash).
- **Exits & adjustments:** Place immediate GTC complex limit to close at **50% of initial credit**. Loss trigger at **2x initial credit** (alert + marketable limit close). Close all remaining positions by **21 DTE** (or latest Thursday night AWST before expiry week) — zero Friday pin risk. Max **one** roll out for a net credit without adding contracts; pass the fresh-eyes test first.
- **Circuit breakers:** −5% monthly drawdown → halve trade size to 0.5% risk. −10% monthly drawdown → pause new entries for 7 days and run full journal audit.
- **Review:** Log every trade with AUD/USD rates; run quarterly attribution by strategy tag and Process Score.

</details>
