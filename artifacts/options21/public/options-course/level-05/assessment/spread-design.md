# Level 5 assessment: spread-design exercise

## The brief

SPY trades at **US$600**. Your analysis gives a price target of **US$620 in 45 days**, with support near US$590. At-the-money implied volatility is 18%, with an equity-style skew; the 45-day historical (realised) volatility has been about **15%**. All prices below are illustrative, not market data, and come from the skewed Black-Scholes curve used throughout Level 5.

| Strike | Call | Put | IV |
|---|---|---|---|
| 570 | 37.96 | 5.16 | 20.4% |
| 580 | 30.05 | 7.19 | 19.5% |
| 590 | 22.87 | 9.97 | 18.7% |
| 600 | 16.61 | 13.66 | 18.0% |
| 610 | 11.40 | 18.40 | 17.3% |
| 620 | 7.32 | 24.27 | 16.7% |
| 630 | 4.35 | 31.25 | 16.1% |
| 640 | 2.37 | 39.22 | 15.6% |

**Task.** Design **three** spreads for this target and date. For each, state the legs, net debit or credit, maximum profit, maximum loss and break-even(s). Then compare each spread's probability of profit and expected value under the market-implied pricing and under the historical volatility assumption (with and without a bullish drift), and choose one structure. You may use the [Vertical spread analyser](../tools/vertical-spread-analyser.html) and the [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html).

## Worked solution

### Step 1: three candidate spreads

- **Spread 1, bull call spread 600/620 (debit).** Buy the 600 call at 16.61, sell the 620 call at 7.32. The short strike sits at the target.
- **Spread 2, bull put spread 590/570 (credit).** Sell the 590 put at 9.97, buy the 570 put at 5.16. The short strike sits at support, below the market.
- **Spread 3, broken-wing call butterfly 600/615/640 (small debit).** Buy the 600 call at 16.61, sell 2 of the 615 calls at 9.22, buy the 640 call at 2.37. The peak is just below the target.

![Three candidate spreads](images/design-three-spreads.png "Expiry P&L of the three candidates. The bull call spread (gold) reaches its maximum at 620; the bull put spread (teal) makes its smaller maximum anywhere above 590; the broken-wing butterfly (violet) peaks at 615 and loses on both sides, more on the upside.")

| Spread | Net | Max profit | Max loss | Break-even(s) | P&L at 600 | P&L at 620 |
|---|---|---|---|---|---|---|
| Spread 1: bull call spread 600/620 | Debit 9.29 | US$1,071 | -US$929 | 609.29 | -US$929 | US$1,071 |
| Spread 2: bull put spread 590/570 | Credit 4.81 | US$481 | -US$1,519 | 585.19 | US$481 | US$481 |
| Spread 3: broken-wing call butterfly 600/615/640 | Debit 0.54 | US$1,446 | -US$1,054 | 600.54, 629.46 | -US$54 | US$946 |

![Spread 1](images/design-call-spread.png "Bull call spread 600/620 with T+0 and mid-life curves.")

![Spread 2](images/design-put-spread.png "Bull put spread 590/570 with T+0 and mid-life curves.")

![Spread 3](images/design-bwb.png "Broken-wing call butterfly 600/615/640 with T+0 and mid-life curves.")

### Step 2: probability and expected value

| Spread | Market-implied POP | POP, 15% historical vol | EV, 15% historical vol, no drift | POP, 15% vol + 20%/yr drift | EV, 15% vol + 20%/yr drift |
|---|---|---|---|---|---|
| Spread 1: bull call spread 600/620 | 48% | 41% | -US$120 | 56% | US$172 |
| Spread 2: bull put spread 590/570 | 72% | 71% | -US$3 | 82% | US$195 |
| Spread 3: broken-wing call butterfly 600/615/640 | 32% | 32% | US$41 | 34% | -US$45 |

"No drift" means the forecast distribution grows at the 4% risk-free rate, so it tests only the volatility assumption. The drift case adds a bullish view of +20% a year, roughly +2.5% over 45 days, consistent with a move towards 620.

### Step 3: reading the comparison

- **Under market pricing, every spread has an expected value near zero.** Differences between the market-implied POP figures reflect the trade-off between probability and payoff (Module 3), not an edge.
- **With historical volatility of 15% and no directional view,** the debit bull call spread has a clearly negative expected value (-US$120), because a quieter market makes it less likely to reach 620. The bull put spread is close to zero (-US$3), and the broken-wing butterfly is slightly positive (US$41) because it is short volatility around its peak.
- **Adding the bullish drift** turns the bull call spread (US$172) and the bull put spread (US$195) positive, while the broken-wing butterfly becomes negative (-US$45): a drift to 620 and beyond pushes SPY through its upper break-even of 629.46.
- **At the target itself,** the bull call spread makes US$1,071, the butterfly US$946 and the bull put spread US$481. If SPY goes nowhere, the bull put spread still makes US$481 while the call spread loses US$929.

### Step 4: choosing

There is no single right answer; marks are for reasoning. A sound choice depends on the view:

- If you believe the **target and the drift**, the **bull call spread 600/620** pays the most at 620 and has the best expected value under the drift forecast, but it loses its full debit if SPY is flat.
- If you believe mainly that **volatility is overpriced** and are only mildly bullish, the **bull put spread 590/570** profits if SPY stays above 590, with a higher probability of profit but a smaller reward and a larger maximum loss.
- The **broken-wing butterfly** is cheapest and targets 615 precisely, but it is hurt if the bullish drift carries SPY beyond about 629.

A complete answer states the view, matches the structure to it, quotes the expected values, and names the main risk (for example, assignment or a gap) and an exit plan.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
