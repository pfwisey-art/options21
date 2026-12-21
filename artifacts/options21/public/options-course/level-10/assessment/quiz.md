# Level 10 assessment: 25-question quiz

Choose the best answer for each question. Answers and explanations follow the questions. Pass mark: 20/25 (80%).

**1. A market maker's expected profit comes mainly from:** *(Module 1)*

- (a) Edge between its quotes and theoretical value, repeated across many trades
- (b) Predicting direction
- (c) Holding unhedged options to expiry
- (d) Exchange rebates alone

**2. In Module 1's example, delta hedging cut the one-day standard deviation of a 10-call position from about $539 to about:** *(Module 1)*

- (a) $500
- (b) $270
- (c) $5
- (d) $55

**3. If customers persistently buy index puts, dealers tend to:** *(Module 1)*

- (a) Lower put implied volatility
- (b) Raise put implied volatility because they become short gamma and vega
- (c) Stop quoting
- (d) Buy more puts

**4. Dealers who are short gamma hedge by:** *(Module 1)*

- (a) Selling after rallies and buying after falls
- (b) Only trading at the close
- (c) Not hedging
- (d) Buying after rallies and selling after falls

**5. The hedged P&L of a long option over a short step is approximately:** *(Module 2)*

- (a) Delta × move
- (b) ½ Γ S² (σ²realised − σ²implied) Δt
- (c) Vega × change in IV only
- (d) Theta × Δt

**6. Long 10 straddles with gamma 138 shares per $1, S = 100, IV 20%, realised 30%. Day-one expected hedged P&L is about:** *(Module 2)*

- (a) $14
- (b) $1,370
- (c) $137
- (d) $27

**7. Why can a long straddle realise high volatility yet earn little?** *(Module 2)*

- (a) Theta is zero
- (b) The identity only works for puts
- (c) Vega was negative
- (d) The moves happened far from the strike, where gamma is low

**8. Hedging more often:** *(Module 2)*

- (a) Raises expected profit
- (b) Removes all risk
- (c) Cuts P&L variance with diminishing returns while costs rise
- (d) Has no cost

**9. In raw SVI, the parameter ρ mainly controls:** *(Module 3)*

- (a) Tilt of the smile (skew)
- (b) Overall level
- (c) Expiry
- (d) Interest rate

**10. A smile is free of butterfly arbitrage when:** *(Module 3)*

- (a) Total variance falls with expiry
- (b) ρ is positive
- (c) ATM vol exceeds 20%
- (d) The Gatheral-Jacquier function g(k) is non-negative everywhere

**11. Calendar arbitrage is absent when, at each log-moneyness:** *(Module 3)*

- (a) Total implied variance does not fall as expiry lengthens
- (b) Implied vol falls with expiry
- (c) Call prices fall with expiry
- (d) Skew is flat

**12. Which model family most naturally steepens very short-dated smiles?** *(Module 3)*

- (a) Local volatility
- (b) Linear interpolation
- (c) Constant volatility
- (d) Jump models such as Merton's

**13. From 1990 to 2026, VIX exceeded subsequent 21-day S&P 500 realised volatility on about what share of days?** *(Module 4)*

- (a) 86%
- (b) 65%
- (c) 50%
- (d) 99%

**14. A variance swap with vega notional $10,000 and strike 20 realises 25. The buyer receives:** *(Module 4)*

- (a) $50,000
- (b) $56,250
- (c) $43,750
- (d) $10,000

**15. The fair variance swap strike usually sits above ATM implied volatility because:** *(Module 4)*

- (a) Of interest rates
- (b) Options are weighted 1/K², so expensive downside puts count more
- (c) Calls are cheaper
- (d) Of dividends only

**16. A dispersion trade profits when:** *(Module 4)*

- (a) Realised correlation is above implied
- (b) Index vol rises relative to stocks
- (c) Realised correlation is below implied
- (d) VIX futures are in backwardation

**17. In calm markets the VIX futures curve is usually in:** *(Module 4)*

- (a) Contango
- (b) Backwardation
- (c) Flat
- (d) Inversion

**18. Gamma exposure (GEX) estimates depend critically on:** *(Module 5)*

- (a) Nothing; they are observed
- (b) The day of the week
- (c) The exchange fee schedule
- (d) Assumptions about which side dealers hold

**19. Under positive dealer gamma, hedging tends to:** *(Module 5)*

- (a) Amplify moves
- (b) Dampen moves
- (c) Have no effect
- (d) Only affect bonds

**20. Charm is the change in delta with respect to:** *(Module 5)*

- (a) Implied volatility
- (b) Time
- (c) Interest rates
- (d) Price

**21. Cboe's analysis of 0DTE SPX flow found market maker net gamma of roughly:** *(Module 5)*

- (a) 0.04% to 0.17% of S&P futures liquidity
- (b) 5% to 10% of S&P futures liquidity
- (c) More than all futures volume
- (d) Exactly zero

**22. A modelled SPX put-write priced with VIX beat the real Cboe PUT index because:** *(Module 6)*

- (a) The PUT index has errors
- (b) The model used weekly options
- (c) VIX sits above ATM implied vol, overstating the premium
- (d) Costs were too high

**23. Adding Merton jumps to the short-strangle Monte Carlo mainly:** *(Module 6)*

- (a) Raised the win rate
- (b) Removed losses
- (c) Worsened the left tail while barely changing the win rate
- (d) Changed the premium

**24. XYZ at $100 with 30-day IV 22%. The one-standard-deviation expected move is about:** *(Module 7)*

- (a) $6.31
- (b) $2.20
- (c) $22.00
- (d) $11.00

**25. VIX 23.77 with a one-year range of 13.47 to 35.89 has an IV rank of about:** *(Module 7)*

- (a) 66%
- (b) 87%
- (c) 46%
- (d) 24%

## Answers and explanations

1. **(a)** Edge times volume, less the cost of carrying inventory risk.
2. **(d)** Hedging removed most directional noise, leaving about $55 around the $50 edge.
3. **(b)** Demand-based pricing (Garleanu, Pedersen and Poteshman) links end-user demand to option prices.
4. **(d)** Short gamma hedging moves with the market and can amplify moves.
5. **(b)** The gamma-theta identity of Module 2.
6. **(c)** ½ × 138 × 100² × (0.09 − 0.04) ÷ 252 ≈ $137.
7. **(d)** Profit per unit of variance scales with gamma, which is highest near the strike.
8. **(c)** Module 2's frequency chart shows falling noise and rising cost.
9. **(a)** Negative ρ steepens the put wing.
10. **(d)** g(k) ≥ 0 means the implied density is never negative.
11. **(a)** w(k,T) must be non-decreasing in T.
12. **(d)** A single gap matters most when little diffusion time remains.
13. **(a)** Cboe data: about 86%, by about 4.1 points on average.
14. **(b)** Variance notional 250 × (625 − 400) = $56,250.
15. **(b)** Skew plus 1/K² weighting lifts the strike.
16. **(c)** Short index vol, long component vol: wins if stocks move more independently.
17. **(a)** Futures sit above spot and roll down towards it.
18. **(d)** Open interest does not show who is long or short.
19. **(b)** Dealers hedge against the move.
20. **(b)** Vanna is the change in delta with implied volatility.
21. **(a)** About $170m to $670m, small relative to futures liquidity.
22. **(c)** One optimistic input added more than three points a year.
23. **(c)** 1st percentile moved from about −$514 to about −$807.
24. **(a)** 100 × 0.22 × √(30/365) ≈ $6.31.
25. **(c)** (23.77 − 13.47) ÷ (35.89 − 13.47) ≈ 46%.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
