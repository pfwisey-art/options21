# Level 9 Margin, Sizing and Risk Calculation Exercises

Solve all eight exercises before checking the worked solutions.

---

## Exercise 1 — Fixed-fraction sizing & portfolio heat (Module 2)

Your US$150,000 margin account has a **1.5% max risk per trade** and a **6.0% max correlated equity heat cap**. You already hold US$6,500 of open equity credit-spread risk. You want to sell a $10-wide SPY put credit spread for a US$2.80 net credit.

1. What is the maximum loss per contract?
2. How many contracts does the 1.5% per-trade rule allow?
3. How many contracts does the 6.0% portfolio heat cap allow? Which constraint governs?

<details><summary>Worked solution</summary>

1. Max loss per contract = ($10.00 − $2.80) × 100 = **US$720**.
2. Per-trade risk budget = $150,000 × 1.5% = $2,250 → floor($2,250 ÷ $720) = **3 contracts** ($2,160).
3. Heat cap = $150,000 × 6.0% = $9,000. Remaining heat = $9,000 − $6,500 = $2,500 → floor($2,500 ÷ $720) = **3 contracts** ($2,160). Both allow **3 contracts** (new total heat = $8,660, or 5.77%).

</details>

---

## Exercise 2 — Kelly criterion and fractional Kelly (Module 2)

A defined-risk strategy has a verified **60% win rate** (*p* = 0.60) and an average win-to-loss ratio of **1.25:1** (*b* = 1.25).

1. Calculate the full Kelly fraction (*f*\*).
2. Calculate half-Kelly and quarter-Kelly.
3. Why would an options trader still cap single-trade risk at 1%–2% even though quarter-Kelly is higher?

<details><summary>Worked solution</summary>

1. *f*\* = 0.60 − (0.40 ÷ 1.25) = 0.60 − 0.32 = **28.0%**.
2. Half-Kelly = **14.0%**; Quarter-Kelly = **7.0%**.
3. Real markets have estimation error, non-binary gap risk, and correlated concurrent positions across the book; capping at 1%–2% per trade ensures multiple simultaneous positions never trigger a catastrophic drawdown.

</details>

---

## Exercise 3 — Reg T uncovered equity vs broad-based index margin (Module 5)

Stock XYZ trades at US$200.00. You sell 2 uncovered 30-day $185 puts (OTM amount = $15.00) for US$3.10.

1. Compute the FINRA Rule 4210 / Cboe Rule 10.3 strategy-based margin requirement for 2 contracts (both gross and net of sale proceeds).
2. Now suppose instead this were a broad-based index option at 200.00 (15% factor instead of 20%). What is the gross margin requirement for 2 contracts?

<details><summary>Worked solution</summary>

1. Equity 20% formula = $3.10 + (0.20 × $200) − $15.00 = $3.10 + $40.00 − $15.00 = $28.10/sh.
   Equity 10% floor = $3.10 + (0.10 × $185) = $21.60/sh.
   Greater = $28.10 × 100 × 2 = **US$5,620 gross** (proceeds = $620 → **US$5,000 net buying-power reduction**).
2. Broad-based index 15% formula = $3.10 + (0.15 × $200) − $15.00 = $18.10/sh.
   Index 10% floor = $3.10 + (0.10 × $185) = **$21.60/sh** (the 10% floor governs!).
   Gross requirement = $21.60 × 100 × 2 = **US$4,320**.

</details>

---

## Exercise 4 — Short strangle & LEAPS margin (Module 5)

1. On a $100 stock, you sell 1 uncovered $90 put (gross margin $1,250, premium $2.00) and 1 uncovered $110 call (gross margin $1,180, premium $1.80) as a short strangle. What is the combined Reg T gross margin requirement?
2. You buy 2 SPY 18-month LEAPS calls at US$95.00 each ($19,000 total cost) in a margin account. What is the minimum Regulation T / FINRA 4210 requirement?

<details><summary>Worked solution</summary>

1. Strangle rule = greater side margin + 100% premium of other side = $1,250 + ($1.80 × 100) = **US$1,430**.
2. Options with >9 months to expiry carry a 75% requirement: 0.75 × $19,000 = **US$14,250** (up to $4,750 loan value).

</details>

---

## Exercise 5 — Portfolio Margin vs Reg T (Module 5)

An account holds 1 short 30-day XSP $646 put (spot $680, premium $4.20). Under FINRA Rule 4210(g) Portfolio Margin (high-cap broad index +6%/−8% stress band), the modelled price of the $646 put at −8% spot ($625.60) is **US$24.50**.

1. What is the estimated Portfolio Margin requirement?
2. How does this compare with the Reg T broad-based index requirement ($7,220)?
3. What is the FINRA minimum equity firms must set for Portfolio Margin eligibility?

<details><summary>Worked solution</summary>

1. Stress loss at −8% = ($24.50 − $4.20) × 100 = **US$2,030** (above the $37.50 per-contract minimum).
2. PM ($2,030) is **72% lower** than Reg T ($7,220) — offering capital efficiency, but requiring strict discipline so lower margin does not invite dangerous over-leveraging.
3. At least **US$100,000** (higher — $150k–$500k — at firms without full real-time monitoring).

</details>

---

## Exercise 6 — Ex-dividend early assignment check (Module 4)

Stock ABC trades at US$140.00 and goes ex-dividend tomorrow for **US$1.10/share**. You are short 3 × ABC $130 calls expiring in 6 days. The ABC $130 call trades at $10.65 and the matching $130 put trades at **$0.45**.

1. What is the remaining extrinsic value of the $130 call?
2. Should you expect early assignment tonight? What happens if you do nothing?

<details><summary>Worked solution</summary>

1. Intrinsic = $140.00 − $130.00 = $10.00. Extrinsic = $10.65 − $10.00 = **US$0.65** (matching put = $0.45).
2. **Yes — very high assignment risk**, because the $1.10 dividend exceeds the $0.45–$0.65 remaining extrinsic value. If assigned tonight without owning shares, you wake up short 300 shares on ex-dividend day and owe **$330** in payment-in-lieu of dividends. Close or roll before today's 4:00 pm ET close.

</details>

---

## Exercise 7 — Annualised slippage drag (Module 6)

You trade a 4-contract credit spread on a Tier-2 stock with a **$0.12** bid-ask spread. Suppose crossing half the spread on entry and half on exit costs 1 full spread ($0.12) per round trip, plus $1.30 per spread in round-trip commissions.

1. What is the total annual transaction cost if rolled monthly (12×/yr)?
2. What is the total annual transaction cost if rolled weekly (52×/yr)?

<details><summary>Worked solution</summary>

1. Cost per spread round-trip = $12.00 slippage + $1.30 commission = $13.30. Monthly (4 contracts × 12) = 48 × $13.30 = **US$638.40/yr**.
2. Weekly (4 contracts × 52) = 208 × $13.30 = **US$2,766.40/yr** — more than 4.3× the monthly cost!

</details>

---

## Exercise 8 — Journal expectancy & profit factor (Module 9)

Over 50 closed trades (1R = US$400), you record 32 winners averaging **+$260** net and 18 losers averaging **−$310** net.

1. Calculate gross profits, gross losses and net P&L.
2. Calculate Expectancy per trade (in US$ and in R-multiples) and Profit Factor.

<details><summary>Worked solution</summary>

1. Gross profits = 32 × $260 = **+$8,320**. Gross losses = 18 × (−$310) = **−$5,580**. Net P&L = **+US$2,740**.
2. Expectancy = (32/50 × $260) − (18/50 × $310) = $166.40 − $111.60 = **+US$54.80/trade** (**+0.137R**). Profit Factor = $8,320 ÷ $5,580 = **1.49**.

</details>
