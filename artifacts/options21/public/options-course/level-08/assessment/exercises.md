# Level 8 Calculation Exercises

Work through all eight exercises before opening the worked solutions. All option prices below are illustrative Black-Scholes figures unless noted as real Cboe benchmark data.

---

## Exercise 1 — Covered call overwrite (Module 2)

You hold 1,000 shares of SPY at US$680.00 (value US$680,000). You sell 10 one-month 30-delta SPY $698 calls for US$5.37 per share.

1. What is the gross premium received in US dollars and as a percentage of the stock value?
2. What is the maximum total return over the 30-day cycle (ignoring dividends and commissions), and at what SPY price is it reached?
3. What is your breakeven SPY price at expiry?

<details><summary>Worked solution</summary>

1. Gross premium = 10 × 100 × $5.37 = **US$5,370**, which is $5,370 ÷ $680,000 = **0.79%** for the month.
2. Maximum gain per share = ($698.00 − $680.00) + $5.37 = $23.37, or **US$23,370** total (**+3.44%**), reached at any SPY price **≥ US$698.00** at expiry.
3. Breakeven = $680.00 − $5.37 = **US$674.63**.

</details>

---

## Exercise 2 — Cash-secured put entry (Module 3)

You want to buy 200 shares of MSFT (trading at US$475.00) and sell 2 one-month MSFT $460 puts for US$7.19 per share.

1. How much cash must be set aside to keep the position 100% cash-secured?
2. If MSFT finishes at US$450.00 at expiry and you are assigned, what is your effective purchase price per share and your unrealised P&L at expiry?
3. If MSFT finishes at US$470.00, what is your return on cash set aside for the month?

<details><summary>Worked solution</summary>

1. Cash required = 2 × 100 × $460.00 = **US$92,000** (or $90,562 net of the $1,438 premium received, depending on broker convention).
2. Effective entry = $460.00 − $7.19 = **US$452.81** per share. At $450.00, unrealised loss = ($450.00 − $452.81) × 200 = **−US$562**.
3. Premium kept = $7.19 × 200 = **US$1,438**. Return on $92,000 cash = $1,438 ÷ $92,000 = **+1.56%** for the month (plus T-bill interest on the cash).

</details>

---

## Exercise 3 — Beta-weighted index hedge sizing (Module 4)

A US$1,000,000 equity portfolio has a weighted beta of **1.15** to the S&P 500. SPX is at **6,974.08**, so XSP (1/10 SPX) is at **697.41**. A 90-day 95% XSP put (strike 662.5) costs **US$10.59**.

1. How many XSP puts are required to hedge 100% of the beta-weighted exposure?
2. What is the upfront cost of those puts in dollars, as a percentage of the portfolio, and annualised?
3. If the S&P 500 falls 15% over the 90 days (so the portfolio falls 15% × 1.15 = 17.25%, and XSP ends at 592.80), what is the net portfolio value with and without the hedge?

<details><summary>Worked solution</summary>

1. Beta-weighted value = $1,000,000 × 1.15 = $1,150,000. Per XSP contract = 697.41 × 100 = $69,741. Contracts = $1,150,000 ÷ $69,741 = 16.49 → **16 XSP contracts**.
2. Cost = 16 × 100 × $10.59 = **US$16,944**, which is **1.69%** of the portfolio, or 1.69% × (365 ÷ 90) = **6.87%/yr** annualised carry.
3. Unhedged portfolio = $1,000,000 × (1 − 0.1725) = **US$827,500** (−17.25%). Put payoff at expiry = (662.50 − 592.80) × 100 × 16 = $111,520. Net hedge P&L = $111,520 − $16,944 = +$94,576. Hedged portfolio = $827,500 + $94,576 = **US$922,076** (**−7.79%**).

</details>

---

## Exercise 4 — LEAPS stock replacement decomposition (Module 5)

SPY trades at US$680.00. A 1-year SPY $550 call (delta 0.884) trades at **US$151.45**.

1. Split the call price into intrinsic value and time value.
2. How much capital does 1 contract control, and what is the capital outlay compared with buying 100 shares of SPY?
3. If SPY rises 10% to US$748.00 at expiry (ignoring dividends), compare the dollar and percentage return of 100 shares versus 1 call contract.

<details><summary>Worked solution</summary>

1. Intrinsic value = $680.00 − $550.00 = **US$130.00**. Time value = $151.45 − $130.00 = **US$21.45** (reflecting financing cost on the $550 strike plus the embedded $550 put minus expected dividends).
2. Outlay for 100 shares = **US$68,000**; outlay for 1 call = **US$15,145** (22.3% of share cost), freeing **US$52,855** to earn Treasury bill interest.
3. At $748.00: shares gain ($748 − $680) × 100 = **+US$6,800 (+10.0%)**. Call value at expiry = $748 − $550 = $198.00; gain = ($198.00 − $151.45) × 100 = **+US$4,655 (+30.7% on option outlay)**, plus T-bill interest on the $52,855 (~$2,061 at 3.9%, bringing combined gain to **+$6,716**).

</details>

---

## Exercise 5 — Concentrated-stock zero-cost collar (Module 7)

An executive holds 20,000 shares of a single stock at US$185.00 (US$3,700,000). A 1-year $160 put costs **US$21.75** and a 1-year $210 call bids **US$21.58**.

1. How many contracts collar the full position, and what is the net upfront cash cost?
2. What are the guaranteed floor value and the upside cap value of the collared holding at expiry?
3. Why might the holder collar in four tranches of 5,000 shares rather than all 20,000 at once?

<details><summary>Worked solution</summary>

1. Contracts = 20,000 ÷ 100 = **200 puts long and 200 calls short**. Net debit = ($21.75 − $21.58) × 100 × 200 = **US$3,400** (0.09% of holding — near zero cost).
2. Floor = 20,000 × $160 = **US$3,200,000** (−13.5% before the $3,400 debit). Cap = 20,000 × $210 = **US$4,200,000** (+13.5%).
3. Staged tranches reduce timing risk (locking in one volatility regime and spot level), improve execution in thin single-stock chains, and align with multi-year tax-year disposal plans.

</details>

---

## Exercise 6 — Portfolio beta-weighted delta (Module 9)

A portfolio holds three stock positions with SPY at US$680.00:
- Stock A: value US$300,000, beta 1.25
- Stock B: value US$250,000, beta 0.80
- Stock C: value US$200,000, beta 1.50
Plus 10 short SPY calls with delta −0.30 each (multiplier 100).

1. Calculate the SPY-equivalent beta-weighted delta of the shares alone.
2. Calculate the net beta-weighted delta after the 10 short SPY calls.
3. Estimate the linear P&L for a −5% move in SPY (from $680 to $646), and name two reasons actual P&L will differ.

<details><summary>Worked solution</summary>

1. Beta-weighted dollars = $300,000(1.25) + $250,000(0.80) + $200,000(1.50) = $375,000 + $200,000 + $300,000 = **US$875,000**. In SPY shares = $875,000 ÷ $680 = **+1,286.8 SPY shares**.
2. Short call delta = 10 × 100 × (−0.30) = **−300 SPY shares**. Net beta-weighted delta = 1,286.8 − 300 = **+986.8 SPY shares** (dollar delta ≈ US$671,000).
3. Linear P&L for −$34 move in SPY = 986.8 × (−$34) = **−US$33,551**. Actual P&L differs because (a) **gamma** reduces the short call delta as SPY falls, increasing net long delta, and (b) individual stock betas and correlations shift during sharp sell-offs.

</details>

---

## Exercise 7 — Currency translation for an Australian investor (Module 10)

An Australian investor invests A$500,000 into a US equity overlay when AUD/USD is **0.6500**. Over 12 months, the US-dollar portfolio returns **+8.0%**.

1. What is the ending value and percentage return in Australian dollars if AUD/USD rises to **0.7100**?
2. What is the ending value and percentage return in Australian dollars if AUD/USD falls to **0.6000**?

<details><summary>Worked solution</summary>

1. Starting US$ = A$500,000 × 0.6500 = US$325,000. Ending US$ = $325,000 × 1.08 = US$351,000. At 0.7100: A$351,000 ÷ 0.7100 = **A$494,366** (**−1.13%** A$ return).
2. At 0.6000: US$351,000 ÷ 0.6000 = **A$585,000** (**+17.00%** A$ return).

</details>

---

## Exercise 8 — Evaluating an overlay against Cboe benchmarks (Module 11)

Over a 10-year cycle, Treasury bills averaged 2.0% p.a. Compare two strategies:
- Plain S&P 500 TR: 11.0% p.a. return, 15.0% volatility, −34.0% max drawdown
- Protective overlay: 9.2% p.a. return, 11.0% volatility, −19.0% max drawdown, 76% upside capture, 64% downside capture

1. Calculate the Sharpe ratio of each.
2. Which single measure best explains why an investor nearing retirement might prefer the overlay despite its lower annual return?
3. What second benchmark (besides the S&P 500 TR) should be included in the review?

<details><summary>Worked solution</summary>

1. S&P 500 TR Sharpe = (11.0% − 2.0%) ÷ 15.0% = **0.60**. Overlay Sharpe = (9.2% − 2.0%) ÷ 11.0% = **0.65**.
2. **Maximum drawdown** (−19% vs −34%) alongside the favourable **capture asymmetry** (76% up vs 64% down): smaller drawdowns reduce sequence-of-returns risk when drawing cash.
3. The **matching Cboe strategy index** (e.g., PPUT for a 5% OTM protective put program or CLL for a collar), to separate strategy-choice performance from execution and cost drag.

</details>
