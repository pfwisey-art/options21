# Model answers

## Task 1: Fifteen strategy cards on one US stock

The model answer uses **Apple (AAPL)**, which closed at **US$326.52** on 2026-12-16 (IEX feed). Option prices are the closing trades for that session from Alpaca's indicative options feed, with implied volatility and delta from the same snapshot. Days to expiry are counted from 17 December 2026. Your own answer will use different dates and prices; what matters is that every number comes from a quote you record and that each card's maths is consistent.

### Contracts used

| OCC symbol | Expiry / type | Strike | Price used | Bid | Ask | IV |
|---|---|---|---|---|---|---|
| AAPL270115C00325000 | 2027-01-15 call | 325.00 | 12.08 | 11.50 | 12.80 | 27.3% |
| AAPL270115C00345000 | 2027-01-15 call | 345.00 | 3.00 | 2.90 | 3.80 | 24.4% |
| AAPL270115P00310000 | 2027-01-15 put | 310.00 | 3.89 | 2.99 | 4.20 | 29.2% |
| AAPL270115P00325000 | 2027-01-15 put | 325.00 | 8.25 | 7.10 | 7.70 | 25.3% |
| AAPL270219C00325000 | 2027-02-19 call | 325.00 | 18.65 | 17.95 | 19.65 | 29.4% |
| AAPL270219C00360000 | 2027-02-19 call | 360.00 | 4.10 | 3.60 | 5.35 | 25.8% |
| AAPL270219P00325000 | 2027-02-19 put | 325.00 | 14.55 | 12.55 | 14.30 | 29.4% |
| AAPL270319C00280000 | 2027-03-19 call | 280.00 | 54.89 | 54.80 | 58.25 | 37.1% |
| AAPL270319C00330000 | 2027-03-19 call | 330.00 | 19.21 | 18.55 | 20.40 | 28.6% |
| AAPL270319C00340000 | 2027-03-19 call | 340.00 | 14.50 | 13.75 | 15.70 | 28.0% |
| AAPL270319C00360000 | 2027-03-19 call | 360.00 | 6.88 | 6.05 | 7.90 | 25.7% |
| AAPL270319P00300000 | 2027-03-19 put | 300.00 | 8.50 | 7.35 | 8.90 | 32.0% |
| AAPL270319P00310000 | 2027-03-19 put | 310.00 | 10.95 | 9.75 | 11.60 | 30.7% |
| AAPL270319P00330000 | 2027-03-19 put | 330.00 | 18.35 | 17.20 | 19.10 | 28.8% |
| AAPL280121C00270000 | 2028-01-21 call | 270.00 | 83.83 | 82.80 | 86.35 | 32.4% |

Bid and ask are the latest indicative quotes at the time of retrieval, which can be wider than the regular-session market. Always use the live bid-ask spread when placing a real order.

### The fifteen cards

- [Long call](model-cards/card-aapl-long-call.html)
- [Long put](model-cards/card-aapl-long-put.html)
- [Short (uncovered) call](model-cards/card-aapl-short-call.html)
- [Covered call](model-cards/card-aapl-covered-call.html)
- [Cash-secured put](model-cards/card-aapl-cash-secured-put.html)
- [Protective put](model-cards/card-aapl-protective-put.html)
- [Collar](model-cards/card-aapl-collar.html)
- [Zero-cost collar](model-cards/card-aapl-zero-cost-collar.html)
- [Synthetic long stock](model-cards/card-aapl-synthetic-long.html)
- [Synthetic short stock](model-cards/card-aapl-synthetic-short.html)
- [Stock replacement (deep in-the-money call)](model-cards/card-aapl-stock-replacement.html)
- [Deep in-the-money LEAPS call](model-cards/card-aapl-leaps-call.html)
- [Stock repair](model-cards/card-aapl-stock-repair.html)
- [Covered strangle](model-cards/card-aapl-covered-strangle.html)
- [Covered combination (covered straddle)](model-cards/card-aapl-covered-combo.html)

### What a strong answer notices

- **Strike selection follows a rule.** Covered call and covered strangle calls are the first strike at least 5% above the price; protective puts the first strike at least 5% below; the stock replacement call is the strike with delta nearest 0.85 and the LEAPS call nearest 0.80.
- **Skew shows up in the zero-cost collar.** The 310 put costs more than any call above 340, so the highest strike that pays for the put is 340: protection 5% below costs a cap only about 4% above.
- **Check parity with real prices.** Call minus put at the 330 strike is 0.86, against S − PV(K) of -0.17 at a 4% rate. The gap of about US$1.03 reflects closing trades at different moments and the bid-ask spread, so use live midpoints when you test parity.
- **The stock repair** (hypothetical purchase at US$350) opens for a net credit of 9.79 because the two strikes are only 10 points apart, so the two 340 calls sold bring in more than the 330 call costs. At 340 at expiry it shows US$979, compared with a US$1,000 loss on the shares alone.

## Task 2: Three-cycle covered call paper programme

**Rules.** Buy 100 AAPL at the close on the Monday after a monthly expiry. Sell the first listed monthly call at least 5% above the close, at that day's closing option price. Hold to expiry. If assigned, buy back 100 shares at the next entry close. Commissions, dividends and taxes are ignored.

| Cycle | Entry | Expiry | AAPL at entry | Strike | Premium | AAPL at expiry | Assigned? | Opportunity cost |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-08-24 | 2026-09-18 | 310.38 | 330 | 2.00 | 335.73 | Yes, at 330 | US$573 |
| 2 | 2026-09-21 | 2026-10-16 | 339.00 | 360 | 1.70 | 343.39 | No | US$0 |
| 3 | 2026-10-19 | 2026-11-20 | 342.99 | 365 | 2.95 | 343.40 | No | US$0 |

**Results (one contract)**

- **Premium income:** US$665 over three cycles (US$222 average per cycle).
- **Assignments:** 1. Cycle 1 was assigned at 330 with AAPL at 335.73, so US$573 of gains above the strike were given up. AAPL then rose a further US$3.27 before the shares were bought back at the next entry.
- **Programme total:** US$3,066, compared with **US$3,301** for buy-and-hold over the same period (US$310.38 to US$343.40).
- **Opportunity cost:** buy-and-hold beat the programme by US$235. The premiums did not make up for the capped rally in September and the higher price paid to buy the shares back.

**Lesson.** Covered calls trade upside for income. In a strongly rising market the cap costs more than the premium earns. In a flat market (cycles 2 and 3, when AAPL finished almost where it started) the premium is pure extra return. Cboe's BXM research finds a similar pattern over long periods [1].

## Sources

1. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXY, BXMD)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
2. Alpaca Markets, *Market Data API: option snapshots (indicative feed) and stock bars (IEX feed)*, <https://docs.alpaca.markets/docs/historical-option-data> (data retrieved 17 December 2026).

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
