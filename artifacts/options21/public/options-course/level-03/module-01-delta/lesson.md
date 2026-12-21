# Module 1: Delta

*Level 3: The Greeks · Module 1 of 9 · US listed options · about 19 minutes*

Delta three ways (price sensitivity, hedge ratio and share-equivalent exposure), why it is only roughly a probability, how it shifts with moneyness, time and volatility, and how to add it up across a portfolio with dollar and beta-weighted delta.

**Learning objectives.** By the end of this module you will be able to:

- Interpret delta as price sensitivity, hedge ratio and share-equivalent exposure
- Explain why delta only approximates the probability of finishing in the money
- Describe how delta changes with moneyness, time to expiry and implied volatility
- Calculate position delta, dollar delta and SPY beta-weighted delta for a mixed portfolio
- Build a delta-neutral position and explain why neutral does not mean riskless

**Watch:** [Delta, three ways (animated explainer, 71 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Why the Greeks matter

An option's price depends on the share price, time to expiry, implied volatility, interest rates and dividends. The **Greeks** measure how much the option's value changes when one of those inputs changes and the others stay put [1]. They turn an option from a price on a screen into a set of risk exposures you can measure, add up and manage. The OIC stresses that the Greeks are theoretical estimates from a pricing model, not guarantees [1].

The unifying idea of this level is that over a short interval an option's change in value splits into Greek contributions:

**ΔV ≈ delta·ΔS + ½·gamma·ΔS² + theta·Δt + vega·Δσ + rho·Δr**

Each term gets its own module. Module 7 adds them up across a portfolio and Module 9 shows where the approximation breaks. Throughout, we use the reference option from Level 2: an **XYZ 100 call** with the stock at US$100, 60 days to expiry, implied volatility (IV) 25%, a 4% interest rate and no dividends. Its Black-Scholes-Merton value is 4.36 (US$436 per contract) and the matching put is 3.71 [2][3]. These are illustrative, not market data.

## Three readings of delta

**Delta** is the change in an option's value for a US$1 rise in the underlying. For a call it runs from 0 to 1; for a put from 0 to −1. Under Black-Scholes-Merton, call delta is e^(−qT)·N(d1) and put delta is −e^(−qT)·N(−d1), where q is the dividend yield [4]. You can read the same number three ways.

| Reading | What it says | Reference call (delta 0.546) |
|---|---|---|
| Price sensitivity | Dollars of option value per US$1 move | +US$0.55 per share, +US$55 per contract, for +US$1 |
| Hedge ratio | Shares needed to offset one option | Short 54.6 shares per contract hedges a small move |
| Share equivalent | How many shares the position behaves like | 10 contracts ≈ 546 shares |

> **Worked example.** Delta is a slope, so it is exact only for tiny moves. If XYZ rises from 100 to 101, delta predicts a gain of 0.546. Full revaluation gives 0.565, because delta itself rose along the way (that is gamma, Module 2). Adding half of gamma (0.0391 ÷ 2) gives 0.546 + 0.020 = 0.566, almost exactly right. For a US$5 move the option gains 3.19, against 2.73 from delta alone.

Delta also explains why buying an at-the-money call is not the same as buying 100 shares. One reference contract costs US$436 but moves like about 55 shares at first. That ratio changes as the stock moves, which is why traders track position delta continuously rather than counting contracts [5].

## How delta moves with moneyness, time and volatility

![How delta changes with price and time](images/m01-delta-curves.png "Each line is the delta of an XYZ 100 call (left) or put (right) at a different time to expiry. With 90 days left the curve is gentle; with 7 days it is almost a step, so a small move near the strike swings delta a long way. Call and put deltas at the same strike differ by about 1.")

Three patterns are worth learning by heart:

- **Moneyness.** Deep in-the-money calls have deltas near 1 and behave like shares; far out-of-the-money calls have deltas near 0. At the money, call delta sits a little above 0.5 (0.546 for the reference option) because of the interest rate and the lognormal shape of prices [4].
- **Time.** As expiry approaches, deltas are pushed towards 0 or 1. A 110 call has a delta of 0.46 with a year to go, 0.27 with 90 days, 0.11 with 30 days and 0.003 with 7 days.
- **Volatility.** Higher IV pulls deltas towards the middle. The 60-day 110 call has a delta of 0.08 at 15% IV, 0.21 at 25% and 0.37 at 50%; the 90 call moves the other way, from 0.97 to 0.74. More volatility makes a far strike more reachable and a near one less certain.

A call and a put with the same strike and expiry are linked by put-call parity, so their deltas differ by e^(−qT), which is exactly 1 with no dividends: 0.546 − (−0.454) = 1.000.

> **Try it.** Open the [Greeks explorer](../tools/greeks-explorer.html), choose **delta** and chart it by days to expiry, then by IV, and watch the curves above form.

## Delta as a probability, and why it is only approximate

Many platforms label delta as the probability of an option finishing in the money. It is a handy shortcut, but it is not quite right. Under Black-Scholes-Merton the risk-neutral probability that a call finishes in the money is N(d2), not N(d1), and d2 = d1 − σ√T is always smaller [4].

![Delta overstates the chance of finishing in the money](images/m01-delta-vs-prob.png "For each 60-day XYZ call, delta (gold) is higher than N(d2), the risk-neutral probability of finishing in the money (teal). The gap is a few points here and grows with volatility and time to expiry.")

For the reference 110 call, delta is 0.21 but N(d2) is 0.18. Two further cautions apply. Both numbers are **risk-neutral** probabilities that assume the stock drifts at the interest rate, not real-world forecasts. And the chance of the stock merely touching the strike before expiry is roughly twice the chance of finishing beyond it. Use delta as a quick ranking of strikes, not as a forecast [5].

## Position delta, dollar delta and beta-weighted delta

**Position delta** is the sum of each leg's delta × contracts × multiplier, plus any shares (each share has delta 1). It tells you how many shares of that one stock your position behaves like. To compare positions in different stocks you need two more steps:

- **Dollar delta** = position delta × share price: the dollars of stock exposure.
- **Beta-weighted delta** converts dollar delta into an equivalent number of shares of a benchmark, usually SPY or SPX: dollar delta × beta ÷ benchmark price. Beta measures how much a stock tends to move for a 1% move in the benchmark.

![Adding up delta across a portfolio](images/m01-beta-weighted.png "A mixed book of AAPL calls, short NVDA puts, MSFT shares and short TSLA calls. Left: dollar delta by holding. Right: the same exposure in SPY shares after beta-weighting. NVDA's small dollar delta counts for much more once its high beta is applied.")

> **Worked example.** Using closing prices on 16 December 2026 (SPY 696.15) and one-year daily betas we computed from consolidated market data [6]: long 5 AAPL 330 calls (delta 0.51, so 255 shares, US$83,118, beta 0.58) is 69 SPY shares; short 3 NVDA 120 puts (118 shares, US$14,601, beta 2.40) is 50 SPY shares; 200 MSFT shares (US$84,458, beta 0.94) is 114 SPY shares; short 2 TSLA 380 calls (−95 shares, −US$34,693, beta 2.04) is −102 SPY shares. The book's dollar delta is about US$147,500 and its beta-weighted delta is about **132 SPY shares**, roughly US$92,000 of S&P 500 exposure. Option IVs here are illustrative.

Beta-weighting is an estimate. Betas change over time and with the measurement window, and a single stock's own news can swamp its market sensitivity. Treat the result as a guide to market direction risk, not a full risk measure. For SPX-based hedging, one SPX contract carries 100 × the index, and Cboe's XSP (one-tenth of the index, same US$100 multiplier) suits smaller books [7].

## Delta-neutral, and why neutral is not riskless

A position is **delta neutral** when its position delta is zero, so a small move in either direction leaves it almost unchanged. Market makers hedge to delta neutral so they earn the bid-ask spread rather than bet on direction [8].

![Delta neutral does not mean riskless](images/m01-delta-neutral.png "Long 10 XYZ 100 calls hedged with 546 short shares. Today the position gains on a large move either way (gold). After 30 days with the stock unchanged it is down about US$1,340 from time decay (teal). A 5-point fall in IV costs about US$800 today (violet).")

The hedge removes only the first term of the equation above. The other Greeks remain:

- **Gamma.** The position gains about US$1,700 if XYZ jumps to 110 and US$1,930 if it falls to 90, because the calls' delta changes as the stock moves.
- **Theta.** If XYZ sits at 100 for 30 days, the position loses about US$1,340.
- **Vega.** A 5-point drop in IV costs about US$800 immediately.

Delta also drifts as time passes and as the stock moves, so the hedge has to be adjusted. How often to adjust, and what it costs, is the subject of gamma (Module 2) and the limits of hedging (Module 9) [9].

> **Warning.** "Delta neutral" describes a position at one price and one moment. A short straddle can be delta neutral at the open and carry a large directional exposure by lunch.

## Summary

- Delta is the option's change in value per US$1 move; read it as price sensitivity, hedge ratio or share-equivalent exposure.
- Delta moves with moneyness, time (curves steepen into expiry) and volatility (higher IV pulls deltas towards the middle).
- Delta is close to, but above, the risk-neutral probability of finishing in the money, N(d2); neither is a forecast.
- Add up delta across stocks with dollar delta and beta-weighted SPY-equivalent delta.
- Delta neutral removes only small-move direction risk; gamma, theta and vega remain.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer](../tools/greeks-explorer.html)

## Sources

1. Options Industry Council, *Understanding Options Greeks*, <https://www.optionseducation.org/advancedconcepts/understanding-options-greeks> (accessed 17 December 2026).
2. Fischer Black and Myron Scholes, *The Pricing of Options and Corporate Liabilities, Journal of Political Economy 81(3), 1973, pp. 637-654*, <https://doi.org/10.1086/260062> (accessed 17 December 2026).
3. Robert C. Merton, *Theory of Rational Option Pricing, Bell Journal of Economics and Management Science 4(1), 1973*, <https://doi.org/10.2307/3003143> (accessed 17 December 2026).
4. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
5. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
6. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for prices and betas)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
7. Cboe Global Markets, *XSP (Mini-SPX) Index Options product specifications*, <https://www.cboe.com/tradable-products/sp-500/xsp-options/specifications/> (accessed 17 December 2026).
8. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/shop/general-finance-investments/dynamic-hedging-managing-vanilla-and-exotic-options-p-9780471152804> (accessed 17 December 2026).
9. Phelim P. Boyle and David Emanuel, *Discretely Adjusted Option Hedges, Journal of Financial Economics 8(3), 1980, pp. 259-282*, <https://doi.org/10.1016/0304-405X(80)90003-3> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
