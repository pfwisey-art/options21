# Level 3 IQS Audit Report Template

**Stock Investment Course · Level 3: Fundamental Analysis and the Ivanhoe Quality Score**

Use this template to audit one Ivanhoe Quality Score (IQS) calculation: prove that it used only point-in-time filings, show every input, and reproduce a published score.

## 1. Audit details

| Field | Your entry |
|---|---|
| Ticker and company | |
| Friday snapshot date | |
| Published / reference IQS (and source) | |
| Recomputed IQS | |
| Difference (recomputed − published) | |
| Data sources (SEC EDGAR company facts, price data) and download date | |
| Prepared by / date | |

## 2. Point-in-time checks

| Check | Result (Yes / No) | Evidence |
|---|---|---|
| Every financial fact used has a filed date on or before the Friday snapshot | | |
| No figure uses a later amendment or restatement | | |
| TTM uses the latest four quarters filed on or before the snapshot | | |
| Balance-sheet items use the latest instant value filed on or before the snapshot | | |
| Price is the Friday close of the snapshot | | |
| Sector-median P/E computed on the same Friday from qualifying constituents | | |

## 3. Metric inputs and linear scoring

| Pillar | Metric | Input value | Low bound | High bound | Max pts | Points earned | Available pts | Source tag / filing |
|---|---|---|---|---|---|---|---|---|
| Quality | Gross margin | | 10% | 65% | 10 | | | |
| Quality | Operating margin | | 0% | 30% | 10 | | | |
| Quality | ROCE = EBIT ÷ (Assets − Current liabilities) | | 0% | 25% | 10 | | | |
| Growth | TTM revenue growth | | −5% | 20% | 5 | | | |
| Growth | TTM EPS growth | | −10% | 25% | 5 | | | |
| Growth | Positive quarters (last 8) | | 0 | 1 (share) | 5 | | | |
| Growth | YoY growth quarters | | 0 | 1 (share) | 5 | | | |
| Cash Flow | Cash conversion OCF ÷ NI | | 0.50 | 1.20 | 6 | | | |
| Cash Flow | FCF margin | | 0% | 20% | 4 | | | |
| Stability | Debt-to-equity | | 2.50 | 0.30 | 5 | | | |
| Stability | Interest coverage | | 1x | 15x | 5 | | | |
| Valuation | Trailing P/E ÷ sector median P/E | | 1.60x | 0.60x | 6 | | | |
| Dividends | Dividend yield | | 0% | 3.5% | 3 | | | |
| Dividends | YoY dividend growth | | −5% | 10% | 2 | | | |

## 4. Pillar summary

| Pillar | Earned | Available | Notes (missing metrics, special cases) |
|---|---|---|---|
| Quality | | | |
| Growth | | | |
| Cash Flow | | | |
| Stability | | | |
| Valuation | | | |
| Dividends | | | |
| **Total** | | | |

**IQS = total earned ÷ total available × 100 = ____**

**Eligibility:** total available ≥ 45? ____  **Gate:** IQS ≥ 60.0? ____

## 5. Reference check: MSFT, Friday 18 December 2026 (verified snapshot)

| Pillar | Earned | Available |
|---|---|---|
| Quality | 30.000 | 30 |
| Growth | 19.583 | 20 |
| Cash Flow | 9.461 | 10 |
| Stability | 10.000 | 10 |
| Valuation | 3.187 | 6 |
| Dividends | N/A | N/A (source dividend data empty) |
| **Total** | **72.231** | **76** |

IQS = 72.231 ÷ 76 × 100 = **95.0**. On the 18 December 2026 snapshot the Dividends pillar counted for no stock because the source dividend data is empty, so available points are 76, 66 or 60, never 81.

## 6. Exceptions and findings

- Missing data and how it was treated (omitted, not scored zero):
- Special cases applied (negative equity, negative EPS, no interest expense, non-payer):
- Differences from the published score and their cause:
- Data-quality issues to fix before the next Friday run:

## 7. Conclusion (100–200 words)

- Does the recomputed score reproduce the published score?
- Was every input point-in-time?
- Which pillar contributed most, and which held the score back?

*General information only. An IQS is a rules-based research measure, not a recommendation to buy, sell or hold any security.*

---

*Published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412, Perth, Western Australia). General information only. Corporations Act 2001 s949A(2) General Advice Warning: Any general advice in this material (a) has been prepared without taking account of your objectives, financial situation or needs; and (b) because of that, you should, before acting on the advice, consider the appropriateness of the advice, having regard to your objectives, financial situation and needs. Legal & AFSL disclosures: https://options21.com.au/about.html#legal. Backtest results (2021-2026) are hypothetical historical simulations on a hindsight-selected universe. Past performance is not a reliable indicator of future performance.*
