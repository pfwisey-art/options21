# Level 2 assessment: build and test an option pricer

Build a pricer in a spreadsheet or in code (Python, JavaScript or similar) that returns, for European options, d1, d2, the call and the put under Black-Scholes-Merton with a continuous dividend yield, and the American put from a Cox-Ross-Rubinstein binomial tree with at least 200 steps. Then run the six test cases below and confirm your answers match to the tolerance shown. Days are calendar days ÷ 365; rates and yields are continuously compounded.

Starter files: [pricer.xlsx](pricer.xlsx) (formulas for d1, d2 and BSM prices already entered for case A; extend it) and [pricer.py](pricer.py) (a reference implementation you can read after you finish). The [Black-Scholes and binomial pricer](../tools/bs-binomial-pricer.html) tool gives the same values.

| Case | S | K | Days | r % | q % | IV % |
|---|---|---|---|---|---|---|
| A | 100 | 100 | 365 | 5.00 | 0.00 | 20 |
| B | 100 | 100 | 60 | 4.00 | 0.00 | 25 |
| C | 50 | 55 | 90 | 4.39 | 0.00 | 35 |
| D | 250 | 240 | 180 | 4.39 | 1.50 | 30 |
| E | 80 | 100 | 365 | 4.00 | 0.00 | 30 |
| F | 696.15 | 700 | 30 | 4.39 | 1.20 | 24 |

**Tasks**

1. Compute d1, d2, the European call and the European put for each case (tolerance ±0.01 on prices, ±0.001 on d1 and d2).
2. Check put-call parity for each case: C − P should equal S·e^(−qT) − K·e^(−rT).
3. Compute the American put with your tree and state the early-exercise premium (American minus European).
4. In two or three sentences, explain why case E (deep in the money) has the largest early-exercise premium.

## Worked solutions

| Case | d1 | d2 | Call | Put | Parity check C − P | American put (CRR 500) | Early-exercise premium | BAW approx. |
|---|---|---|---|---|---|---|---|---|
| A | 0.3500 | 0.1500 | 10.45 | 5.57 | 4.88 | 6.09 | 0.52 | 6.10 |
| B | 0.1156 | 0.0142 | 4.36 | 3.71 | 0.66 | 3.76 | 0.05 | 3.75 |
| C | -0.3992 | -0.5730 | 1.83 | 6.24 | -4.41 | 6.34 | 0.11 | 6.32 |
| D | 0.3668 | 0.1561 | 27.59 | 14.30 | 13.30 | 14.52 | 0.23 | 14.53 |
| E | -0.4605 | -0.7605 | 4.33 | 20.41 | -16.08 | 21.65 | 1.24 | 21.55 |
| F | -0.0076 | -0.0765 | 18.12 | 20.14 | -2.02 | 20.28 | 0.14 | 20.24 |

Case A is the textbook example in Hull's *Options, Futures, and Other Derivatives*: the American put is 6.09 [1].

**Task 4 model answer.** In case E the put is 20 dollars in the money with a year to run. Exercising now delivers the strike immediately, so the holder earns interest on US$100 for a year (about US$3.92 at 4%), while the option's remaining time value, the chance that the stock recovers above the strike, is small. The interest gain outweighs the insurance given up, so early exercise becomes optimal at some point in the tree, and the American put is worth 21.65 against 20.41 for the European put.

## Marking

| Criterion | Marks |
|---|---|
| Correct d1, d2 and BSM prices for all six cases | 12 |
| Parity checked and explained | 4 |
| American tree within ±0.02 of the solution | 6 |
| Task 4 explanation | 3 |
| **Total (pass 20)** | **25** |

## Sources

1. Hull, J. C. *Options, Futures, and Other Derivatives*, 11th ed., Pearson, 2022 (binomial trees chapter).
