# Level 4 exercises with worked solutions

Try each exercise before opening the solution. Unless stated otherwise, premiums are Black-Scholes values (risk-free rate 4%), not market data; one contract is 100 shares. Use the [income calculator](../tools/income-calculator.html), [collar builder](../tools/collar-builder.html) and [margin estimator](../tools/margin-calculator.html) to check your work.

## Exercise 1: Long call outcomes

XYZ is at US$100. You buy one 45-day 105 call (IV 30%) for 2.42. (a) What is the break-even at expiry? (b) What is the profit or loss if XYZ is at 95, 105 and 115 at expiry?

<details><summary>Worked solution</summary>

(a) Break-even = 105 + 2.42 = **107.42**. (b) At 95 and at 105 the call expires worthless: loss **-US$242**. At 115 the call is worth 10: (10 − 2.42) × 100 = **US$758**.

</details>

## Exercise 2: Reg T margin on an uncovered put

You sell one 55 put on a US stock at US$60 for 2.00. Calculate the Reg T minimum [1].

<details><summary>Worked solution</summary>

The put is 5 points out of the money. Test A = 2 + 20% × 60 − 5 = 9.00. Test B = 2 + 10% × 55 = 7.50. The requirement is the greater, **US$900**; the US$200 premium received can be applied towards it. Your broker may require more.

</details>

## Exercise 3: Covered call returns

You own 100 shares at US$200 and sell the 30-day 210 call (IV 25%) for 2.34. Calculate the static return, the if-called return and their simple annualised equivalents.

<details><summary>Worked solution</summary>

Static = 2.34 ÷ 200 = **1.17%** (annualised × 365/30 = 14.23%). If called = (2.34 + 10) ÷ 200 = **6.17%** (annualised 75.07%). Break-even = 200 − 2.34 = 197.66. Above 210 you give up all further gains.

</details>

## Exercise 4: Cash-secured put

XYZ is at US$100. You sell the 35-day 95 put (IV 28%) for 1.34. What cash must you hold, what is your effective purchase price, and what is the return on cash if the put expires?

<details><summary>Worked solution</summary>

Cash = 95 × 100 = **US$9,500** (less the US$134 premium received). Effective purchase price = 95 − 1.34 = **93.66**. Return on cash = 1.34 ÷ 93.66 = **1.43%** in 35 days.

</details>

## Exercise 5: Collar floor and cap

You own 100 shares bought at US$200 (now US$200). You buy the 90-day 180 put (1.55) and sell the 220 call (2.83), IV 22%. Find the net cost, the worst and best outcomes at expiry.

<details><summary>Worked solution</summary>

Net credit = 1.28. Worst case (at or below 180) = (180 − 200 − -1.28) × 100 = **-US$1,872**. Best case (at or above 220) = (220 − 200 − -1.28) × 100 = **US$2,128**.

</details>

## Exercise 6: Put-call parity

With XYZ at 100, a 91-day 100 call costs 6.45 and the 100 put 5.46 (IV 30%, rate 4%, no dividends). Check put-call parity and state the synthetic purchase price of a long call + short put [2].

<details><summary>Worked solution</summary>

C − P = 0.99. S − PV(K) = 100 − 100 × e^(−0.04 × 91/365) = 100 − 99.01 = **0.99**. They match, so there is no arbitrage. Synthetic purchase price = K + C − P = **100.99**, slightly above the share price because the strike is paid later.

</details>

## Exercise 7: Stock repair

You bought 100 shares at US$90; they are now US$80. Design a stock repair with 90-day options (IV 40%): buy one 80 call at 6.70 and sell two 90 calls at 3.09 each. What is the net cost, the new break-even and the maximum outcome? [3]

<details><summary>Worked solution</summary>

Net debit = 0.52. Between 80 and 90 the position gains US$200 per point (shares plus long call). The original loss of US$1,000 is recovered at 80 + (10 + 0.52) ÷ 2 = **85.26**. At or above 90, the result is fixed at **US$948**; a further fall below 80 is not protected.

</details>

## Exercise 8: Covered call paper programme

Run three monthly covered-call cycles on a US stock, selling the first listed call at least 5% above the price each cycle. Report premium income, assignments and opportunity cost, and compare with buy-and-hold.

<details><summary>Worked solution</summary>

See the [model answer for Task 2](model-answers.html#task-2-three-cycle-covered-call-paper-programme), which runs this programme on AAPL from August to November 2026 with real option prices.

</details>


## Sources

1. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
2. Options Industry Council, *Put/Call Parity*, <https://www.optionseducation.org/advancedconcepts/put-call-parity> (accessed 17 December 2026).
3. Options Industry Council, *Stock Repair (Covered Ratio Spread)*, <https://www.optionseducation.org/strategies/all-strategies/stock-repair> (accessed 17 December 2026).

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
