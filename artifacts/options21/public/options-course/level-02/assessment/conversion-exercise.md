# Level 2 assessment: conversion and reversal

XYZ (no dividends expected) trades at US$50.00. The 91-day 50-strike options are quoted: call 2.55 bid / 2.60 ask, put 1.95 bid / 2.00 ask. The 13-week Treasury bill yields 4.39%. Ignore commissions; one contract covers 100 shares.

1. Using put-call parity, what should the call minus the put be worth? How does the mid-market difference compare?
2. Price a **conversion** (buy stock, buy put, sell call) at the quoted bid and ask. What is your locked-in return, simple annualised?
3. Price a **reversal** (short stock, sell put, buy call). What financing rate does it imply?
4. Would either trade be worth doing for a retail trader? Discuss costs, borrow fees, early assignment, dividends and pin risk.

## Model answers

**1.** Parity: C − P = S − K·e^(−rT) = 50.00 − 50 × e^(−0.0439 × 91/365) = **0.544**. The mid-market difference is 2.575 − 1.975 = **0.600**, so calls look about 5.6 cents rich relative to puts at mid. That gap is smaller than the 5-cent spreads on each leg.

**2.** Cost = 50.00 + 2.00 − 2.55 = **US$49.45** per share (US$4,945 per conversion). At expiry the position is worth exactly the US$50 strike whatever happens, so the return is 50 ÷ 49.45 − 1 = 1.112% over 91 days, or **4.46%** simple annualised, against the T-bill's 4.39%. The edge is about 0.07 percentage points a year before commissions.

**3.** Cash received = 50.00 + 1.95 − 2.60 = **US$49.35**. You must pay US$50 at expiry, so you are borrowing at 50 ÷ 49.35 − 1 = 1.317% over 91 days, **5.28%** annualised. That is above the T-bill rate, and a retail broker would typically pay little or no interest on short-sale proceeds, so the reversal is unattractive here.

**4.** No, not for a retail trader. Four commissions plus any exchange and clearing fees on a 100-share position would consume an edge of about US$1 per conversion. The short-call leg can be assigned early if the call goes deep in the money before an ex-dividend date. An unexpected dividend or a change in borrow cost moves fair value. If XYZ closes near 50 at expiry, pin risk leaves you unsure whether your short call will be assigned. Professional firms run these trades at scale with low costs and financing near the risk-free rate; for everyone else their value is as a way to read rates, dividends and borrow costs out of option prices (Module 3).

## Rubric

| Criterion | Excellent (4) | Adequate (2) | Weak (0) |
|---|---|---|---|
| Parity and fair value | Correct formula and number, compares to mid | Formula right, arithmetic slip | Missing or wrong |
| Conversion return | Correct cost, return and annualisation | Cost right, annualisation wrong | Missing |
| Reversal financing | Correct implied rate and interpretation | Number only | Missing |
| Practical discussion | Costs, borrow, early assignment, dividends and pin risk | Two or three of these | One or none |

Pass: 11 of 16.
