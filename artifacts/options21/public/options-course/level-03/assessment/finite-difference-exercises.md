# Exercise 1: Computing Greeks by finite difference and by formula

**Goal:** Verify that analytic Black-Scholes-Merton Greek formulas match central finite differences (bump-and-reprice) across both a non-dividend call and a dividend-paying SPY put.

## Tasks

1. **Reference XYZ 100 call** (S = 100, K = 100, T = 60/365, IV = 25%, r = 4%, q = 0%): compute delta, gamma, theta (per calendar day), vega (per +1 vol pt), rho (per +1% rate), vanna and charm by closed-form formula and by central finite differences (h = 0.2% of S, dIV = 1 bp, dr = 1 bp, dt = 1 calendar day). Explain why central differences beat one-sided forward differences.
2. **SPY 670 put** (S = 696.15, K = 670, T = 45/365, IV = 20%, r = 4%, q = 1.2%, illustrative IV): compute delta, gamma, theta, vega, rho, psi and vanna both analytically and by finite difference, and explain how omitting q distorts delta and rho.
3. Download and run [greeks_check.py](greeks_check.py) or verify in the [Greeks explorer](../tools/greeks-explorer.html).

## Worked solutions

### Part 1: XYZ 100 call (value US$4.3649)

| Greek | Analytic formula | Central finite diff. | Absolute difference |
|---|---|---|---|
| Delta | 0.54600 | 0.54599 | 0.00001 |
| Gamma | 0.03910 | 0.03910 | 0.00000 |
| Theta | -0.03898 | -0.03898 | 0.00000 |
| Vega | 0.16067 | 0.16067 | 0.00000 |
| Rho | 0.08258 | 0.08258 | 0.00000 |
| Vanna | -0.00022 | -0.00022 | 0.00000 |
| Charm | -0.00038 | -0.00038 | 0.00000 |

Central differences cancel the second-order Taylor error term (½·gamma·h), leaving O(h²) accuracy instead of O(h).

### Part 2: SPY 670 put (value US$8.1407)

| Greek | Analytic formula | Central finite diff. | Absolute difference |
|---|---|---|---|
| Delta | -0.26413 | -0.26416 | 0.00003 |
| Gamma | 0.00668 | 0.00668 | 0.00000 |
| Theta | -0.16249 | -0.16249 | 0.00000 |
| Vega | 0.79870 | 0.79870 | 0.00000 |
| Rho | -0.23672 | -0.23672 | 0.00000 |
| Psi | 0.22669 | 0.22669 | 0.00000 |
| Vanna | -0.00914 | -0.00914 | 0.00000 |

Including dividend yield q = 1.2% multiplies delta by e^(−qT) and shifts d1 and d2 downward, making the put slightly more valuable and its delta slightly more negative.

## Marking rubric

| Criterion | Full marks require |
|---|---|
| Analytic formulas (40%) | Correct BSM d1, d2 and all seven Greeks for both contracts within 0.001 |
| Finite differences (35%) | Correct central-difference perturbations, proper unit scaling (/365, /100), agreement within 1% |
| Conceptual explanation (25%) | Clear explanation of central vs one-sided error and dividend yield q |

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
