# Level 6 assessment: eight strategy exercises

For each position, draw the profit and loss at expiry (one contract = 100 shares). Label the break-even(s), maximum profit and maximum loss, and state the position's Greek profile at entry (sign of delta, gamma, theta and vega) and the volatility view it expresses. Ignore commissions. Solutions follow.

1. Long straddle: buy 1 XYZ 100 call at 2.95 and 1 XYZ 100 put at 2.76
2. Short strangle: sell 1 XYZ 95 put at 2.29 and 1 XYZ 105 call at 2.71
3. Iron condor on SPY: buy 555 put 1.50, sell 565 put 2.80, sell 635 call 2.60, buy 645 call 1.30
4. Long call butterfly on SPY: buy 1 580 call at 24.10, sell 2 600 calls at 13.34, buy 1 620 call at 5.85
5. Iron butterfly: buy 570 put 3.00, sell 600 put 11.37, sell 600 call 13.34, buy 630 call 2.90
6. Broken-wing put butterfly: buy 1 100 put at 3.40, sell 2 95 puts at 1.60, buy 1 85 put at 0.30
7. Jade lizard: sell 100 put 4.40, sell 105 call 2.71, buy 110 call 1.44
8. Long strangle: buy 1 QQQ 500 put at 6.10 and 1 QQQ 540 call at 5.20

## Solutions

### Exercise 1: Long straddle: buy 1 XYZ 100 call at 2.95 and 1 XYZ 100 put at 2.76

![Exercise 1 solution](images/strategy-ex01.png "Solution to exercise 1")

- Break-even(s): **$94.29, $105.71**
- Maximum profit: **unlimited**
- Maximum loss: **-$571**
- Greeks and view: +gamma, +vega, −theta, delta ≈ 0: expects a large move or rising IV.

### Exercise 2: Short strangle: sell 1 XYZ 95 put at 2.29 and 1 XYZ 105 call at 2.71

![Exercise 2 solution](images/strategy-ex02.png "Solution to exercise 2")

- Break-even(s): **$90.00, $110.00**
- Maximum profit: **$500**
- Maximum loss: **unlimited**
- Greeks and view: −gamma, −vega, +theta: expects a range and falling or stable IV.

### Exercise 3: Iron condor on SPY: buy 555 put 1.50, sell 565 put 2.80, sell 635 call 2.60, buy 645 call 1.30

![Exercise 3 solution](images/strategy-ex03.png "Solution to exercise 3")

- Break-even(s): **$562.40, $637.60**
- Maximum profit: **$260**
- Maximum loss: **-$740**
- Greeks and view: −gamma, −vega, +theta, defined risk: rich IV, range-bound view.

### Exercise 4: Long call butterfly on SPY: buy 1 580 call at 24.10, sell 2 600 calls at 13.34, buy 1 620 call at 5.85

![Exercise 4 solution](images/strategy-ex04.png "Solution to exercise 4")

- Break-even(s): **$583.27, $616.73**
- Maximum profit: **$1,673**
- Maximum loss: **-$327**
- Greeks and view: −gamma, slightly −vega, +theta near 600: expects SPY to settle near 600.

### Exercise 5: Iron butterfly: buy 570 put 3.00, sell 600 put 11.37, sell 600 call 13.34, buy 630 call 2.90

![Exercise 5 solution](images/strategy-ex05.png "Solution to exercise 5")

- Break-even(s): **$581.19, $618.81**
- Maximum profit: **$1,881**
- Maximum loss: **-$1,119**
- Greeks and view: −gamma, −vega, +theta: expects a pin near 600; larger credit than the condor, narrower profit zone.

### Exercise 6: Broken-wing put butterfly: buy 1 100 put at 3.40, sell 2 95 puts at 1.60, buy 1 85 put at 0.30

![Exercise 6 solution](images/strategy-ex06.png "Solution to exercise 6")

- Break-even(s): **$90.50, $99.50**
- Maximum profit: **$450**
- Maximum loss: **-$550**
- Greeks and view: Mildly bearish: 0.50 debit; maximum profit at 95, only $50 at risk above 100, larger risk below 85 because the lower wing is twice as wide.

### Exercise 7: Jade lizard: sell 100 put 4.40, sell 105 call 2.71, buy 110 call 1.44

![Exercise 7 solution](images/strategy-ex07.png "Solution to exercise 7")

- Break-even(s): **$94.33**
- Maximum profit: **$567**
- Maximum loss: **-$9,433**
- Greeks and view: −vega, +theta, bullish delta: no upside risk because the credit exceeds the 5-point call spread; downside risk like a short put.

### Exercise 8: Long strangle: buy 1 QQQ 500 put at 6.10 and 1 QQQ 540 call at 5.20

![Exercise 8 solution](images/strategy-ex08.png "Solution to exercise 8")

- Break-even(s): **$488.70, $551.30**
- Maximum profit: **unlimited**
- Maximum loss: **-$1,130**
- Greeks and view: +gamma, +vega, −theta: cheaper than a straddle but needs a larger move.

## Marking notes

- Award 1 mark each for correct break-evens, maximum profit, maximum loss, a correctly shaped diagram and the Greek profile (5 marks per exercise, 40 total).
- Exercise 6: net debit = 3.40 + 0.30 − 2 × 1.60 = 0.50. Below 85 the position is short a 10-point put spread and long a 5-point one, so the loss is (5 + 0.50) × 100 = $550.
- Accept break-evens within ±0.05 of the solution. Diagrams in this solution set are computed in code.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).