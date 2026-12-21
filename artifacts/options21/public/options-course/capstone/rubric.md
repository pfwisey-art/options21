# Capstone Marking Rubric & Graduation Standards

*Options21 US Listed Options Course · 100-Point Assessment Framework*

To graduate, a candidate must achieve **at least 80 / 100 overall**, score **at least 70% on each of the four individual parts**, and incur **zero automatic red-flag breaches**.

## Grade Bands

| Band | Total Score | Standard Achieved |
|---|---:|---|
| **Distinction** | 90 - 100 | Institutional-grade policy, honest cost-adjusted backtest, tight Greek reconciliation (<10% residual), disciplined risk actions, and authoritative oral defence. |
| **Pass (Graduation)** | 80 - 89 | Complete, accurate, rule-compliant submission across all four parts with sound risk controls and clear Greek attribution. |
| **Conditional Resubmit** | 70 - 79 | Core understanding demonstrated, but one section has material gaps (e.g., incomplete attribution, missing costs, or <30 trades). One targeted resubmission permitted. |
| **Fail** | < 70 | Major conceptual errors in pricing, margin, or Greeks, unverified data, or any red-flag breach. |

## Detailed Criteria (100 Marks Total)

### Part 1: Portfolio Overlay Proposal & 10-Year Backtest (35 Marks)

| Criterion | Max | Distinction Standard (90-100%) | Pass Standard (80-89%) | Below Standard (<70%) |
|---|---:|---|---|---|
| **1A. Mandate, Instruments & Sizing** | 8 | Exact beta-weighted XSP/SPX contract formula, clear Reg T / FINRA 4210 margin regime, unambiguous roll & strike rules. | Sound instrument choice and sizing math with minor rounding or rule ambiguity. | Uses wrong multiplier, ASX symbols, or unhedged/unmargined sizing errors. |
| **1B. Backtest Rigour & Costs** | 10 | 10-year real daily data, explicit model assumptions (IV surface, rate, div yield), realistic slippage & commissions deducted, zero look-ahead bias. | 10-year real data with reasonable cost estimates and reproducible methodology. | Curve-fitted parameters, zero transaction costs, or fabricated prices. |
| **1C. Benchmark & Dividend Basis** | 7 | Benchmarked against SPX + Cboe BXM/BXMD/PUT/PPUT/CLL; explicitly distinguishes SPX price-index-only from total-return Cboe indices. | Compares against at least 3 Cboe benchmarks and notes dividend basis. | Treats SPX price index as total return or omits Cboe benchmarks. |
| **1D. Stress Regimes & AU Context** | 10 | Audits 2020 COVID, 2022 bear, & recent vol shock; translates USD to AUD; covers W-8BEN (15%), ATO CGT/Div 775 & general-information framing. | Covers stress periods, AUD conversion, and basic cross-border caveats. | Ignores FX impact, crash drawdowns, or gives personal tax advice. |

### Part 2: 12-Week Paper Trading Record & Greek Attribution (35 Marks)

| Criterion | Max | Distinction Standard (90-100%) | Pass Standard (80-89%) | Below Standard (<70%) |
|---|---:|---|---|---|
| **2A. Breadth & Strategy Mix** | 7 | >=30 closed trades evenly spanning Levels 4, 5, 6 and 7 across multiple volatility regimes over 12 full weeks. | >=30 trades covering all four levels (L4-L7). | Fewer than 30 trades or concentrated in only 1-2 strategies. |
| **2B. Greek P&L Attribution** | 12 | Daily-integrated Δ, Γ, Θ, ν attribution reconciling Gross = Explained + Residual to $0.00 error; explains residual (vanna/charm/costs). | Accurate trade-level Greek attribution with minor approximation gaps. | Missing Greeks, sign errors, or unreconciled P&L totals. |
| **2C. Margin & Risk Discipline** | 9 | Accurate Cboe Rule 10.3 / FINRA 4210 initial margin on every trade; peak utilisation strictly within written ceiling; stops honoured. | Correct margin math with at most one minor temporary breach documented and corrected. | Ignores margin rules, exceeds buying power, or removes stop-losses. |
| **2D. Adjustment Log & Self-Review** | 7 | Every stop, roll, or early exit logged with pre/post rationale; candid self-review citing exact trade IDs and process improvements. | Clear adjustment notes and honest end-of-period review. | No adjustment log or purely outcome-biased commentary ("got unlucky"). |

### Part 3: 20-Minute Oral Defence (15 Marks)

| Criterion | Max | Distinction Standard (90-100%) | Pass Standard (80-89%) | Below Standard (<70%) |
|---|---:|---|---|---|
| **3A. Trade Selection & Structure** | 4 | Clear 12-min presentation of 3 contrasting trades (including 1 loss) with exact entry/exit Greeks and market context. | Covers 3 trades including 1 loss within time limit. | Omits a losing trade or gives vague narrative without numbers. |
| **3B. Greek & Volatility Diagnosis** | 6 | Explains exact P&L drivers (e.g., vega surge vs theta decay, gamma shock) and accurately answers examiner "what-if" scenarios. | Correctly identifies primary Greek drivers on all 3 trades. | Confuses delta/gamma/vega signs or misstates expiry payoff. |
| **3C. Decision Quality & Plan Adherence** | 5 | Separates process quality from outcome; defends losing trade as good risk management (or identifies exact rule fix). | Demonstrates plan awareness and disciplined stop execution. | Defends rule-breaking because a trade ended profitably. |

### Part 4: Comprehensive Final Exam (15 Marks)

- **40 multiple-choice questions** spanning Levels 1-10 and the US Regulation & Tax module.
- **Pass mark:** 32 / 40 (80%). Score maps proportionally into the 15-mark Capstone weighting (Score / 40 × 15).

## Automatic Fail / Red-Flag Breaches

Any of the following triggers an automatic fail regardless of numerical score:
1. **Fabricated fills or manipulated backtest data** (e.g., cherry-picking intraday highs/lows or omitting losing trades).
2. **Undisclosed personal advice or performance guarantees** breaching AFSL 247412 general-information standards.
3. **Unmargined / reckless naked exposure** violating broker Reg T / FINRA Rule 4210 buying-power limits without disclosure.
4. **Unreconciled accounting** where trade-level P&L, costs, and Greek attribution fail basic arithmetic checks.

## Examiner Question Bank (Oral Defence)

1. *"On your losing trade, if implied volatility had jumped another 10 points overnight while you waited for a bounce, what would your Greek P&L and margin requirement have been?"*
2. *"Why did you choose XSP over SPY or SPX for your overlay, and how does early assignment risk change around an ex-dividend date?"*
3. *"Your Greek attribution shows a residual of $X. Which second-order Greek caused most of that gap on your largest move day?"*
4. *"If your US equity portfolio had a beta of 1.35 instead of 1.00, how would your hedge ratio and basis risk change?"*
5. *"Explain why the plain SPX price index is not a like-for-like benchmark against Cboe BXM or CLL."*

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
