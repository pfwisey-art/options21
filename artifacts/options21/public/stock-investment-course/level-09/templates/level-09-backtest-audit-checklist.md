# Level 9 Backtest Audit Checklist

**Stock Investment Course - Level 9: Backtesting Discipline and Research Hygiene**

Use this checklist to audit any backtest, including the house 2021-2026 results, before relying on or reporting it. General information only.

| Field | Entry |
|---|---|
| Backtest name / variant | |
| Auditor | |
| Audit date | |
| Window (start - end) | |
| Universe and how it was chosen | |

## 1. Look-ahead and timing

- [ ] Fundamentals use filing dates (SEC EDGAR filed date on or before the Friday snapshot), not period-end dates.
- [ ] Fundamentals are point-in-time, not restated.
- [ ] Weekly signals use completed Friday closes.
- [ ] 2-day SBV gates use completed 2-day bars only (the 18 December 2026 bar was incomplete until 21 December closed).
- [ ] Orders fill at the next open (Monday open; next day's open for stops), never at the signal close.

## 2. Survivorship and hindsight

- [ ] Universe membership is point-in-time; delisted or acquired names could appear, or the limitation is disclosed.
- [ ] The universe prior is declared, including any hindsight (house 38-stock universe selected in 2026 with acknowledged hindsight).
- [ ] Alternative universes were tested like-for-like (e.g. T2 +71.59% vs broad 11-sector Layer 3A +41.70%, same SPY 2D SBV gate).

## 3. Data quality and disclosures

- [ ] Prices are adjusted consistently (total-return adjusted) for strategy and benchmark.
- [ ] Splits, ticker changes and corporate actions are handled.
- [ ] Data gaps are disclosed (empty dividend field: available points 76, 66 or 60, never 81).

## 4. Costs and cash

- [ ] Costs per side are stated (house baseline 5 bps per side).
- [ ] Cost stress at 15, 30 and 50 bps per side is shown.
- [ ] Slippage, spreads and gap fills are considered.
- [ ] Cash interest assumption is stated (baseline 0%; sensitivities T2 +89.87% and T3b +79.40% at 4%).

## 5. Multiple testing and robustness

- [ ] Every variant and parameter tried is logged, including failures.
- [ ] Sensitivities are shown (e.g. IQS >= 65: T1 +130.92%, T3b +75.61%).
- [ ] Ablations remove one rule at a time.
- [ ] Out-of-sample, hold-out or walk-forward test performed, or its absence disclosed.

## 6. Evaluation and reporting

- [ ] Metrics include CAGR, Sharpe, Sortino, max drawdown, Calmar and profit factor.
- [ ] Full window and losing periods (e.g. 2022) are shown; no cherry-picked window.
- [ ] Results are labelled hypothetical; past performance warning included.
- [ ] Reporting is balanced and not misleading (RG 234 principles).

## 7. Paper trading and governance

- [ ] Paper-trading plan before real capital.
- [ ] Live vs model deviation log and pre-set investigation triggers.

## 8. Findings and verdict

| # | Issue found | Bias / flaw type | Severity | Fix or disclosure |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

Overall verdict:

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
