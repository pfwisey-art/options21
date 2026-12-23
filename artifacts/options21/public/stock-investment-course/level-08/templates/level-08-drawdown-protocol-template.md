# Level 8 Drawdown Protocol Template

**Stock Investment Course · Level 8: Risk Management, Exits and Drawdown Control**

Use this template to write down, in advance, how a portfolio run under the house rules is reviewed when it falls from its peak. It is an educational record-keeping template, not personal advice.

## 1. Portfolio identification

| Item | Entry |
|---|---|
| Portfolio / account name | |
| Variant (T1 / T2 / T3 / T3b / T4) | |
| Peak equity (US$) and peak date | |
| Current equity (US$) and date | |
| Current drawdown from peak (%) | |
| Prepared by / date | |

## 2. Recovery reference

The gain needed to recover from a drawdown of d is d / (1 - d).

| Drawdown | Gain needed to recover |
|---|---|
| -10% | +11.1% |
| -20% | +25.0% |
| -30% | +42.9% |
| -35% | +53.8% |
| -50% | +100.0% |

## 3. Pre-committed review levels

| Drawdown level | Review actions (do not change rules without a written reason) |
|---|---|
| -10% | Confirm every holding's ATR stop is current; check the risk decision log is up to date; confirm RRG quadrants at the latest Friday snapshot. |
| -20% | Review all stop levels, Lagging exits and 22% trims; check the SBV gate read (completed 2D bar) and whether the variant's exposure cap applied; review subsector concentration. |
| -30% | Full process audit: confirm each exit followed the written rules; review gap and slippage events; document findings before any change. |
| Beyond -30% | Escalate review to the responsible person named below; record decisions and reasons in writing. |

## 4. Rule checklist

- [ ] Daily 4.5 x ATR(14) stop: initial = entry - 4.5 x ATR(14); trailing = max(previous stop, peak close - 4.5 x current ATR(14)); checked at the daily close; filled at the next open.
- [ ] Weekly RRG exit: sell at the Monday open on rotation to Lagging; hold Weakening.
- [ ] 18% single-name cap; trim a winner back to 18% only when it drifts above 22%.
- [ ] SBV market cap: T2 SPY 2D Down -> 50% and no new entries; T3 QQQ 2D Down -> 50%; T3b QQQ 2D Down -> 70%; T4 = T2 + stock 2D SBV Up at entry. Use completed 2-day bars only.
- [ ] Cash buffer: empty slots, capped excess and gate trims stay in cash.
- [ ] Gap risk noted: a next-open fill can be below the stop after an overnight gap.

## 5. Drawdown event record

| Date | Drawdown % | Main contributors | Exits triggered (stop / RRG / gate / trim) | Slippage observed | Decision | Reason | Signed off by |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

## 6. Reference: verified hypothetical backtest (2021-2026)

| Portfolio | Total return | Max drawdown | 2022 return |
|---|---|---|---|
| SPY Buy & Hold | +109.82% | -24.50% | -18.18% |
| QQQ Buy & Hold | +122.33% | -35.12% | -32.58% |
| T1 (no gate) | +150.71% | -34.12% | -24.91% |
| T2 (SPY 2D, 50% cap) | +71.59% | -24.89% | -20.31% |
| T3 (QQQ 2D, 50% cap) | +63.73% | -21.89% | -17.63% |
| T3b (QQQ 2D, 70% cap) | +63.90% | -25.37% | -21.03% |
| T4 (T2 + stock 2D Up) | +47.20% | -24.19% | -21.00% |

US$100k start, 5 bps per side, hypothetical historical backtest on a hindsight-selected 38-stock universe.

## 7. Sign-off

| Role | Name | Date | Signature |
|---|---|---|---|
| Prepared by | | | |
| Reviewed by | | | |

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
