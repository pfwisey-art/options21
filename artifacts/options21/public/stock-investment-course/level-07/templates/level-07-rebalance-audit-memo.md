# Level 7 Rebalance Audit Memo

**Stock Investment Course · Level 7: Portfolio Construction**

Use this memo to record every Monday-open portfolio decision and the Friday-close data it relied on, so a reviewer can reproduce each trim, top-up, entry and exit with zero lookahead.

## 1. Memo details

| Field | Your entry |
|---|---|
| Friday snapshot date | |
| Monday action date | |
| Portfolio variant (T1, T2, T3, T3b, T4) | |
| Account equity at Monday open (US$) | |
| Cash before rebalance (US$) | |
| SBV 2-day regime and exposure cap (100%, 70% or 50%) | |
| Prepared by / reviewed by | |

## 2. Holdings before rebalance

| Ticker | Subsector | RRG quadrant (Friday) | Current weight % | 20-day daily vol % | Decision |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

## 3. Step 1: exits

| Ticker | Reason (RRG rotated to Lagging / stop hit) | Signal date | Execution (Monday open) | Proceeds US$ |
|---|---|---|---|---|
| | | | | |

## 4. Step 2: market-gate and winner-drift trims

| Ticker | Current weight % | Rule | Target after | Sale US$ |
|---|---|---|---|---|
| | | SBV risk-off exposure trim (pro rata) | | |
| | | Winner drift above 22%: trim back to 18% | | |

Holdings between 18% and 22% are **not** trimmed.

## 5. Step 3: target weights

Attach the completed `level-07-portfolio-sizing-sheet.csv`.

| Check | Your entry |
|---|---|
| n_active (existing kept + new picks) | |
| Scaling factor n_active / 8 | |
| 0.8% volatility floor applied | |
| Names capped at 18% (excess stays in cash) | |
| Total deployed % and cash buffer % | |

## 6. Step 4: top-ups and new entries

| Ticker | Existing or new | RRG quadrant | Target % | Current % | Gap % | Order US$ | Tests passed? | Decision |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Top-up tests: holding still Leading or Improving; gap more than 2.5% of equity; order at least US$500; never above target or the 18% cap.

## 7. Subsector exposure and correlation

| Subsector | Weight before % | Weight after % | Notes |
|---|---|---|---|
| Mega-Cap Cloud/AI | | | |
| Semiconductors & AI HW | | | |
| Software, Cyber & Net | | | |
| Non-Tech Compounders | | | |
| Cash | | | |

Correlation clusters noted (window and data date):

## 8. Zero-lookahead confirmation

- [ ] All inputs (prices, IQS from filings, RRG, SBV) were known at or before the Friday close.
- [ ] Orders were placed for the Monday open.
- [ ] No Monday information was used to change Friday decisions.

## 9. Exceptions and lessons



---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
