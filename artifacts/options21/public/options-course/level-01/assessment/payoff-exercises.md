# Level 1 assessment: eight payoff diagrams

For each position, draw the profit and loss diagram at expiry by hand or in a spreadsheet (one contract = 100 shares unless stated). Label the strike(s), break-even, maximum profit and maximum loss. Ignore commissions. Solutions follow.

1. Long 1 MSFT 450 call at 12.40
2. Long 1 QQQ 500 put at 9.10
3. Write (short) 1 XYZ 60 call at 1.85, uncovered
4. Write (short) 1 XYZ 40 put at 1.20
5. Long 2 AMD 150 calls at 6.50
6. Long 1 SPX 6,000 put at 45.00 (cash-settled, $100 multiplier)
7. Own 100 XYZ shares bought at $50 and write 1 XYZ 55 call at 1.60 (covered call)
8. Own 100 XYZ shares bought at $80 and buy 1 XYZ 75 put at 2.10 (protective put)

## Solutions

### Exercise 1: Long 1 MSFT 450 call at 12.40

![Exercise 1 solution](images/payoff-ex01.png "Solution to exercise 1")

- Break-even: **$462.40**
- Maximum profit: **Unlimited**
- Maximum loss: **-$1,240**

### Exercise 2: Long 1 QQQ 500 put at 9.10

![Exercise 2 solution](images/payoff-ex02.png "Solution to exercise 2")

- Break-even: **$490.90**
- Maximum profit: **$49,090**
- Maximum loss: **-$910**

### Exercise 3: Write (short) 1 XYZ 60 call at 1.85, uncovered

![Exercise 3 solution](images/payoff-ex03.png "Solution to exercise 3")

- Break-even: **$61.85**
- Maximum profit: **$185**
- Maximum loss: **Unlimited**

### Exercise 4: Write (short) 1 XYZ 40 put at 1.20

![Exercise 4 solution](images/payoff-ex04.png "Solution to exercise 4")

- Break-even: **$38.80**
- Maximum profit: **$120**
- Maximum loss: **-$3,880**

### Exercise 5: Long 2 AMD 150 calls at 6.50

![Exercise 5 solution](images/payoff-ex05.png "Solution to exercise 5")

- Break-even: **$156.50**
- Maximum profit: **Unlimited**
- Maximum loss: **-$1,300**

### Exercise 6: Long 1 SPX 6,000 put at 45.00 (cash-settled, $100 multiplier)

![Exercise 6 solution](images/payoff-ex06.png "Solution to exercise 6")

- Break-even: **$5955.00**
- Maximum profit: **$595,500**
- Maximum loss: **-$4,500**

### Exercise 7: Own 100 XYZ shares bought at $50 and write 1 XYZ 55 call at 1.60 (covered call)

![Exercise 7 solution](images/payoff-ex07.png "Solution to exercise 7")

- Break-even: **$48.40**
- Maximum profit: **$660**
- Maximum loss: **-$4,840**

### Exercise 8: Own 100 XYZ shares bought at $80 and buy 1 XYZ 75 put at 2.10 (protective put)

![Exercise 8 solution](images/payoff-ex08.png "Solution to exercise 8")

- Break-even: **$82.10**
- Maximum profit: **Unlimited**
- Maximum loss: **-$710**

## Marking notes

1. Break-even = 450 + 12.40. Loss limited to the premium ($1,240).
2. Break-even = 500 − 9.10. Maximum profit if QQQ fell to zero: (500 − 9.10) × 100.
3. Profit capped at the $185 premium; loss unlimited above $61.85.
4. Effectively agreeing to buy at $40 less $1.20. Worst case at zero: (40 − 1.20) × 100.
5. Two contracts double the dollar figures: risk 2 × $650 = $1,300. Break-even per share unchanged at $156.50.
6. Same shape as any long put, with a $100-per-point multiplier: (6,000 − 45) × $100 = $595,500 if the index went to zero; loss limited to $4,500.
7. Stock gain capped at $55: (55 − 50 + 1.60) × 100 = $660. Break-even 50 − 1.60. Below that the position loses like stock, cushioned by the premium. Level 4 covers covered calls.
8. Below $75 the put limits the loss to (80 − 75 + 2.10) × 100 = $710. Break-even 80 + 2.10. Level 4 covers protective puts.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).