# Level 7 assessment: eight structure exercises

For each advanced structure, calculate the break-even(s), maximum profit, maximum loss and key Greek or structural risk. Ignore commissions. Solutions follow.

1. SPX long box spread: buy 5800c (350.00), sell 6200c (110.00), buy 6200p (280.00), sell 5800p (128.72)
2. Strip on XYZ: buy 1 100 call (2.95) and 2 100 puts (2.76 each)
3. Strap on XYZ: buy 2 100 calls (2.95 each) and 1 100 put (2.76)
4. Skip-strike call butterfly: buy 1 95c (6.20), sell 2 100c (2.95), buy 1 110c (0.35)
5. Big lizard on XYZ: sell 1 100p (4.40), sell 1 100c (4.73), buy 1 107c (2.12)
6. Bullish risk reversal on SPY: sell 1 560p (3.50), buy 1 630c (1.80)
7. 1×2 Put ratio spread on SPY: buy 1 590p (8.50), sell 2 565p (4.60 each)
8. Tight-vertical digital proxy on SPY: buy 1 599c (13.90), sell 1 601c (12.87)

## Solutions

### Exercise 1: SPX long box spread: buy 5800c (350.00), sell 6200c (110.00), buy 6200p (280.00), sell 5800p (128.72)

![Exercise 1 solution](images/l7-ex01.png "Solution to exercise 1")

- Break-even(s): **None (locked profit across all expiry levels)**
- Maximum profit: **$872**
- Maximum loss: **$872**
- Key risk & view: Fixed payout = 400.00 points minus debit 391.28 = +8.72 points (US$872) at every SPX level; zero directional risk (European SPX only).

### Exercise 2: Strip on XYZ: buy 1 100 call (2.95) and 2 100 puts (2.76 each)

![Exercise 2 solution](images/l7-ex02.png "Solution to exercise 2")

- Break-even(s): **$95.76, $108.47**
- Maximum profit: **unlimited**
- Maximum loss: **-$847**
- Key risk & view: Bearish-tilted long vol: +gamma, +vega, −theta. Pays 2× on drops, 1× on rallies.

### Exercise 3: Strap on XYZ: buy 2 100 calls (2.95 each) and 1 100 put (2.76)

![Exercise 3 solution](images/l7-ex03.png "Solution to exercise 3")

- Break-even(s): **$91.34, $104.33**
- Maximum profit: **unlimited**
- Maximum loss: **-$866**
- Key risk & view: Bullish-tilted long vol: +gamma, +vega, −theta. Pays 2× on rallies, 1× on drops.

### Exercise 4: Skip-strike call butterfly: buy 1 95c (6.20), sell 2 100c (2.95), buy 1 110c (0.35)

![Exercise 4 solution](images/l7-ex04.png "Solution to exercise 4")

- Break-even(s): **$95.65, $104.35**
- Maximum profit: **$435**
- Maximum loss: **-$565**
- Key risk & view: Net debit 0.65 ($65). Peaks at 100 ($435); only $65 at risk below 95, but $565 at risk above 110 due to the 10-point skipped upper wing.

### Exercise 5: Big lizard on XYZ: sell 1 100p (4.40), sell 1 100c (4.73), buy 1 107c (2.12)

![Exercise 5 solution](images/l7-ex05.png "Solution to exercise 5")

- Break-even(s): **$92.99**
- Maximum profit: **$701**
- Maximum loss: **-$9,299**
- Key risk & view: Net credit 7.01 ($701) exceeds the 7-point call-spread width, leaving +$1 profit above 107 (no upside risk) and short-put risk below 92.99.

### Exercise 6: Bullish risk reversal on SPY: sell 1 560p (3.50), buy 1 630c (1.80)

![Exercise 6 solution](images/l7-ex06.png "Solution to exercise 6")

- Break-even(s): **$558.30**
- Maximum profit: **unlimited**
- Maximum loss: **-$55,830**
- Key risk & view: Net credit 1.70 ($170). Bullish delta and short downside skew; vanna compounds losses if SPY falls and put IV jumps together.

### Exercise 7: 1×2 Put ratio spread on SPY: buy 1 590p (8.50), sell 2 565p (4.60 each)

![Exercise 7 solution](images/l7-ex07.png "Solution to exercise 7")

- Break-even(s): **$539.30**
- Maximum profit: **$2,570**
- Maximum loss: **-$53,930**
- Key risk & view: Net credit 0.70 ($70). Keeps $70 above 590, peaks at 565 ($2,570), naked downside risk below 539.30.

### Exercise 8: Tight-vertical digital proxy on SPY: buy 1 599c (13.90), sell 1 601c (12.87)

![Exercise 8 solution](images/l7-ex08.png "Solution to exercise 8")

- Break-even(s): **$600.03**
- Maximum profit: **$97**
- Maximum loss: **-$103**
- Key risk & view: Net debit 1.03 ($103) for a $200 max payout (~51.5% implied probability). Extreme pin/gamma risk between 599 and 601 near expiry.

## Marking notes

- Award 5 marks per exercise (40 total): 1 each for break-evens, max profit, max loss, diagram shape and structural/Greek explanation.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).