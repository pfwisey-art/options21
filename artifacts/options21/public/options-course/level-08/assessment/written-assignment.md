# Level 8 Written Assignment: Portfolio Overlay Policy

## The brief

Design a written **Options Overlay Policy** (800–1,200 words) for the following illustrative investor:

- **Investor:** An Australian resident (non-SMSF, personal taxable account at a US broker, Form W-8BEN lodged) aged 58, planning to begin drawing income from the portfolio in 5 years.
- **Portfolio:** US$1,000,000 in US large-cap equities (60% SPY, 25% QQQ, 15% a single legacy tech stock with a low cost base and beta 1.4). Estimated portfolio beta to the S&P 500 is **1.15**.
- **Objective:** Reduce the risk of a 30%+ equity drawdown in the five years before retirement while keeping meaningful upside participation, and limit annual option carry drag to **no more than 2.0% of portfolio value**.
- **Constraints:** Margin account approved for spreads and covered writing (no uncovered calls or puts); must be manageable from Perth time (AWST) with orders placed before market open; benchmarked in US dollars with currency monitored separately.

Your policy must cover six sections:
1. **Objective and risk budget** (what the overlay must achieve and its maximum annual cost).
2. **Instrument and structure choice** (SPX/XSP vs SPY, outright put vs put spread vs collar, and treatment of the concentrated 15% single-stock holding).
3. **Sizing and Greeks** (beta-weighted contract count and portfolio delta/vega/theta limits).
4. **Execution and roll rules** (roll timing, liquidity checks, and AWST overnight workflow).
5. **Account, tax and currency notes** (margin treatment, W-8BEN, Australian tax record-keeping, AUD/USD policy).
6. **Benchmarks and review schedule** (plain benchmark, Cboe benchmark, six measures, and review horizon).

---

## Marking rubric (100 points)

| Criterion | Weight | What distinguishes a strong answer |
|---|---|---|
| 1. Objective & risk budget | 15 | Clear drawdown goal, explicit 2.0% carry cap, realistic trade-off stated upfront |
| 2. Structure & instrument fit | 20 | Matches structure to the 2.0% budget (e.g. put spread or partial collar rather than an unaffordable outright 95% put); addresses the 15% concentrated stock separately |
| 3. Sizing & portfolio Greeks | 20 | Correct beta-weighted math ($1.15m / contract notional); sensible portfolio delta and theta budgets |
| 4. Roll & operational rules | 15 | Mechanical roll trigger (e.g. 30 DTE), limit orders near mid, workable AWST schedule |
| 5. Account, tax & currency | 15 | Accurate margin/covered treatment, W-8BEN & AU tax record-keeping, clear USD vs AUD benchmark choice |
| 6. Benchmarking & governance | 15 | Dual benchmarks (S&P 500 TR + matching Cboe index), all six measures, full-cycle review discipline |

---

## Model answer

<details><summary>Open model overlay policy</summary>

### 1. Objective and risk budget
The portfolio's primary goal over the next five years is to protect against sequence-of-returns risk — specifically, limiting the impact of a 15%–25% S&P 500 drawdown — without capping all equity upside. Because an outright quarterly 95% XSP protective put costs roughly 6%–7% per year in normal volatility (well above the 2.0% budget), the policy uses a **partial collar / put-spread structure** sized so net annualised option carry stays at or below **2.0% of portfolio value** (US$20,000/year).

### 2. Instrument and structure choice
- **Core portfolio (85% — US$850,000 in SPY and QQQ):** Hedge 75% of beta-weighted core exposure using **90-day XSP (Mini-SPX) 95%/80% put spreads** (long 95% put, short 80% put), partially financed by selling **30-day 20-delta SPY covered calls** on 50% of the SPY holding (3 of 6 contracts). XSP is European-style and cash-settled, removing early-assignment risk on the index hedge while sizing cleanly in ~$70,000 increments. The short SPY calls are fully covered by SPY shares, requiring no extra margin.
- **Concentrated stock (15% — US$150,000, low cost base):** Keep outside the index overwrite and evaluate a **staged 12-month zero-cost collar** (e.g. 85% put / 115% call) on half the position at a time, after confirming with a registered Australian tax agent how assignment or collar rolls are treated.

### 3. Sizing and portfolio Greeks
- Total portfolio beta-weighted exposure = US$1,000,000 × 1.15 = **US$1,150,000** (~1,691 SPY-equivalent shares at SPY $680).
- Core hedge target (75% of core beta-weighted ~$940,000) ≈ US$705,000 → **10 XSP 95/80 put spreads** (notional ~$697,000 at XSP 697).
- **Risk budgets:** Keep net portfolio beta-weighted delta between **+800 and +1,500 SPY shares** (approx. 0.55 to 1.00 effective beta); cap net option theta bleed at **−US$55/day** (2.0%/yr); run a quarterly stress test at −20% SPY and +15 VIX points to confirm hedged drawdown stays near 10%–12%.

### 4. Execution and roll rules
- **Put spreads:** Open at 90 DTE and roll at **30 DTE** (or if the long put reaches 60 delta during a sell-off, monetise half the gain and re-strike lower).
- **Covered calls:** Open at 30–35 DTE at ~20 delta; illustrative exit used in this example: buy back the short option after 50% of the premium received has been captured, or close or roll at **7 DTE**, avoiding ex-dividend dates when calls are near the money. This is one example of a planning choice used in the worked example. It is not a recommended exit, and it is not a statement of the profit a person is likely to make.
- **AWST workflow:** Place GTC limit orders at the mid-price before the US open (9:30–10:30 pm AWST); never use market orders in option spreads.

### 5. Account, tax and currency
- Run in a **US Regulation T margin account** (equity well above the $2,000 minimum) with defined-risk spread and covered-call approval; no uncovered writing.
- Maintain a valid **Form W-8BEN** to claim the Australia–US treaty dividend withholding rate (15%).
- Record every option open, close, expiry and exchange rate in AUD for Australian tax reporting (general information only — confirm CGT/revenue treatment with a registered Australian tax agent).
- Benchmark the overlay in **US dollars**; monitor AUD/USD separately rather than mixing currency swings into overlay attribution.

### 6. Benchmarks and review schedule
- **Plain benchmark:** 60% S&P 500 TR / 40% Nasdaq-100 (or S&P 500 TR for simplicity).
- **Strategy benchmarks:** Cboe **PPUT** (protective puts), **CLL** (collar) and **BXMD** (30-delta overwrite).
- **Measures:** Annualised return, volatility, Sharpe, Sortino, maximum drawdown, and upside/downside capture, all reported **after commissions and bid-ask slippage**.
- **Review cadence:** Quarterly operational check (Greeks, carry vs 2.0% cap); formal strategy review only after a **full 3–5 year cycle** so the hedge is not abandoned mid-bull-market.

</details>

**General advice warning.** This material is general information only and may contain general advice. It has been prepared without taking account of your objectives, financial situation or needs. Before acting on it, consider whether it is appropriate to your objectives, financial situation and needs.
