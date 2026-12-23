# Level 6 Weekly Rebalance Checklist (Friday Close to Monday Open)

**Stock Investment Course · Level 6: Rules-based Stock Selection: IQS + RRG + SBV**

Complete this checklist every week after the Friday close. Tick each step, record the values used, and keep the completed checklist with your candidate ranking sheet (level-06-candidate-ranking-sheet.csv).

## 0. Run details

| Field | Your entry |
|---|---|
| Friday snapshot date | |
| Monday execution date (or next trading day if Monday is a holiday) | |
| Variant in use (T1 / T2 / T3 / T3b / T4) | |
| Portfolio equity at Friday close (US$) | |
| Prepared by | |

## 1. Friday close snapshot

| Step | Done | Value / note |
|---|---|---|
| Weekly RRG v16 computed for all universe members on completed Friday closes vs ^GSPC | [ ] | |
| Point-in-time IQS computed (only filings with filed date on or before Friday) | [ ] | |
| Available IQS points recorded (note if the Dividends pillar is missing) | [ ] | |
| SPY 2D SBV from the latest COMPLETED 2-day bar recorded (with bar dates) | [ ] | |
| QQQ 2D SBV from the latest COMPLETED 2-day bar recorded (with bar dates) | [ ] | |
| Daily (1D) SPY and QQQ reads recorded for context only | [ ] | |
| Stock 2D SBV recorded for each candidate (T4 only) | [ ] | |

## 2. Current holdings review

| Ticker | Weight (% equity) | IQS | Quadrant | R | M | dR | dM | Action (Hold / Sell Lagging / Stop exit) | Reason |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

Rules: sell at the next Monday open on rotation to Lagging; hold through Weakening; stop exits are checked at the daily close and executed at the next day's open (initial stop entry - 4.5 x ATR(14); trailing max(previous stop, peak close - 4.5 x current ATR(14))).

## 3. Winner drift trims

| Ticker | Weight before (%) | Above 22%? | Trim to 18% amount (US$) |
|---|---|---|---|
| | | | |

## 4. Gates and ranking

| Step | Done | Value / note |
|---|---|---|
| IQS gate applied (IQS >= 60.0) | [ ] | Count passing: |
| RRG entry gate applied (Leading: dR > 0 or dM > -0.35; Improving: dR > 0 or dM > 0) | [ ] | Count passing both: |
| rank_score = 0.65 x IQS + 0.35 x rrg_score computed for qualifiers | [ ] | |
| Qualifiers sorted; Top 8 identified; bench listed | [ ] | |
| Tie-break rule applied if needed (pre-committed rule: ______) | [ ] | |

## 5. Slot fills and sizing

| Field | Your entry |
|---|---|
| Holdings kept after exits | |
| Free slots (8 - holdings kept) | |
| New buys (highest-ranked qualifiers not held) | |
| n_active after fills | |
| Exposure scaling n_active / 8 | |

| New buy | Qualifier rank | rank_score | 20-day daily volatility | Target weight (%) | Amount (US$) | Capped at 18%? | Investment Card done? |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

## 6. Top-ups

| Holding | Quadrant | Current weight (%) | Target weight (%) | Underweight by (% equity) | > 2.5%? | Order (US$) | >= US$500? |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## 7. Variant (SBV market gate) check

| Variant | Rule | Gate read this week | Effect |
|---|---|---|---|
| T1 | No SBV gate | n/a | Up to 100% equity |
| T2 | SPY 2D SBV Down: cap equity at 50%, block new entries | | |
| T3 | QQQ 2D SBV Down: cap equity at 50%, block new entries | | |
| T3b | QQQ 2D SBV Down: cap equity at 70%, block new entries | | |
| T4 | T2 + stock 2D SBV Up required at entry | | |

## 8. Monday open order ticket

| # | Action (Buy / Sell / Trim / Top-up) | Ticker | Target weight (%) | Estimated amount (US$) | Rule that triggered the order | Executed? |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

## 9. Edge cases and sign-off

| Check | Your entry |
|---|---|
| Fewer than 8 qualifiers? Scaling applied? | |
| Ties encountered and tie-break used | |
| Earnings dates within the next week for holdings / new buys | |
| Holidays or missing data | |
| Cash after orders (% equity) | |

Signed / dated: ______________________

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
