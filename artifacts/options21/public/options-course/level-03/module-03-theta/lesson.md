# Module 3: Theta

*Level 3: The Greeks · Module 3 of 9 · US listed options · about 18 minutes*

Time decay is not linear: why at-the-money extrinsic value falls roughly with the square root of time, how weekends and holidays are priced, how theta behaves across strikes and expiries, and why theta and gamma are two sides of one trade.

**Learning objectives.** By the end of this module you will be able to:

- Explain why at-the-money time decay accelerates into expiry following the square-root-of-time rule
- Describe how market makers price weekends and holidays rather than waiting for Monday morning
- Compare theta across moneyness and expiry, including why out-of-the-money theta peaks earlier
- Derive the gamma-theta break-even daily move for a delta-neutral position

**Watch:** [Theta and the gamma-theta trade-off (animated explainer, 68 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## What theta measures

**Theta** is the change in an option's value as time passes, with the share price and implied volatility held constant [1]. Most US broker platforms quote theta per **calendar day**, meaning the model divides annual theta by 365. Long options almost always have negative theta (time works against the holder); short options almost always have positive theta (time works for the writer, also called the seller; Australian traders sometimes say taker for buyer) [2].

> **Worked example.** Our reference XYZ 100 call (stock 100, 60 days, IV 25%, r = 4%, no dividends, illustrative) is worth 4.36 and has daily theta of **−0.0390** per share, or **−US$3.90 per contract per day**. The matching 100 put (worth 3.71) has daily theta of **−0.0281** (−US$2.81 per contract). The call decays faster than the put by about US$0.011 a day because holding a call defers paying the strike, and at a 4% interest rate that financing advantage shrinks by r·K·e^(−rT) ÷ 365 ≈ US$0.011 each day.

## Non-linear decay and the square-root-of-time rule

Time decay is not a straight line. For an at-the-money option, extrinsic value is approximately proportional to **√T**, the square root of time remaining [3]. Because the square-root curve gets steeper as T approaches zero, the daily rate of decay accelerates as expiry draws near.

![At-the-money value decays with the square root of time](images/m03-sqrt-decay.png "Value of an at-the-money XYZ 100 call (gold) from 180 days to expiry versus a pure √T curve (teal). The drop from 90 days to 30 days (60 days elapsed) is US$2.41; the drop in the final 30 days is US$3.02.")

| Days remaining | XYZ 100 call value (US$) | Value lost from 180 days | Daily theta (US$/share) |
|---|---|---|---|
| 180 | 7.95 | 0.00 | −0.025 |
| 90 | 5.43 | 2.52 | −0.033 |
| 60 | 4.36 | 3.58 | −0.039 |
| 30 | 3.02 | 4.93 | −0.053 |
| 14 | 2.03 | 5.92 | −0.075 |
| 7 | 1.42 | 6.53 | −0.104 |
| 1 | 0.53 | 7.42 | −0.267 |

Notice the pace. Over the first 90 days (from 180 down to 90), the call loses US$2.52. Over the final 30 days it loses US$3.02, and US$1.42 of that vanishes in the final week alone.

## Theta by moneyness and expiry

The rule that "theta accelerates into expiry" applies only **at the money**. Out-of-the-money and deep in-the-money options behave differently [3].

![Theta by share price and by time to expiry](images/m03-theta-curves.png "Left: daily theta across share prices at 7, 30 and 90 days. Right: theta over time for ATM, 5% OTM and 10% OTM calls. The 10% OTM call's theta peaks around 25 days and then shrinks back towards zero.")

- **At the money (100 call).** Theta grows ever more negative right up to expiry: −0.033 at 90 days, −0.053 at 30 days, −0.104 at 7 days, −0.267 at 1 day.
- **Out of the money (110 call).** With 90 days left, daily theta is −0.025. It peaks near −0.026 around 55 days, then falls to −0.012 at 14 days, −0.003 at 7 days and virtually zero with a day left. Once an option is unlikely to reach the strike, there is almost no premium left to decay.
- **Deep in the money.** Extrinsic value is small, so theta is small. For a **deep in-the-money European put** when interest rates are positive, theta can even turn **positive**: waiting delays receiving the strike cash, so as expiry nears, the present value of the strike rises faster than the tiny remaining time value falls. For example, a 180-day European 100 put with the stock at 70, IV 20% and r = 5% has positive theta (+0.013 per day). An American put would simply be exercised early rather than trade below intrinsic value [2].

## Weekends and holidays

If a platform says an option loses US$4 per calendar day, beginners often assume they can sell options at 3:55 pm ET on Friday, buy them back at 9:35 am ET on Monday, and pocket three days of theta (US$12) for free. Markets do not work that way [4].

![Why there is no free weekend decay](images/m03-weekends.png "Illustrative extrinsic value from Thursday close to Tuesday close. A naive calendar clock deducts a steady slice every day including Saturday and Sunday; professional pricing counts trading days and spreads the weekend's decay across the surrounding sessions.")

Prices move mainly when exchanges are open, so professional market makers measure volatility in **trading days** (roughly 252 a year, adjusted for holidays and scheduled events) rather than calendar days. They gradually reduce implied volatility heading into Friday afternoon (or Thursday afternoon before a long weekend) and nudge it back on Monday morning. The exact timing varies by desk and by whether weekend news risk is elevated, which is why selling Friday options solely for "weekend theta" has no structural edge [5].

> **Warning.** Holding short options over a weekend exposes you to two full days of unhedgeable news, earnings or geopolitical gap risk, for very little genuine extra decay.

## Positive versus negative theta positions

Every multi-leg strategy has a net theta sign that tells you whether time is an ally or a cost:

- **Negative theta (time hurts):** long calls, long puts, long straddles, long strangles, debit vertical spreads when out of the money, and backspreads.
- **Positive theta (time helps):** short calls, short puts, covered calls, cash-secured puts, short straddles and strangles, iron condors, butterflies and long calendar spreads (where the short front-month option decays faster than the long back-month option).

Positive theta is often marketed as "income". It is not risk-free income; it is compensation for taking on negative gamma and tail risk.

## The gamma-theta trade-off

In the Black-Scholes-Merton model, delta, gamma and theta are tied together by a single identity (the Black-Scholes partial differential equation) [6][2]:

**theta_annual + ½·gamma·σ²·S² + r·S·delta − r·V = 0**

For a **delta-neutral** position (delta = 0) and ignoring the small interest-rate term r·V, this simplifies to:

**daily theta ≈ −½·gamma·(S·σ ÷ √365)²**

Look at what that equation says. Every day a delta-hedged long option pays theta, and it earns ½·gamma·(ΔS)² from the stock's move ΔS. Setting the two equal gives the **break-even daily move**:

**ΔS_BE = √(2·|theta| ÷ gamma) ≈ S·σ ÷ √365**

![The gamma-theta trade-off](images/m03-gamma-theta.png "One-day P&L of a delta-hedged long XYZ 100 call (60 days, IV 25%, r = 4%, per contract, illustrative). If XYZ moves less than US$1.41, theta dominates and the position loses; if XYZ moves more than US$1.41 in either direction, gamma pays for theta and more.")

> **Worked example.** For the reference XYZ 100 call, daily theta is −0.0390 and gamma is 0.0391. The break-even move is √(2 × 0.0390 ÷ 0.0391) = **US$1.41** per day (slightly above S·σ ÷ √365 = US$1.31 because of the 4% rate term on a call). Over a trading day (using 252 trading days), 100 × 0.25 ÷ √252 = **US$1.57**. If XYZ actually moves more than that on average, the long gamma trader comes out ahead; if it moves less, the short gamma trader wins.

This is the heart of options pricing. You cannot buy convexity (positive gamma) without paying rent (negative theta), and you cannot collect rent (positive theta) without selling convexity (negative gamma) [3][4].

> **Try it.** Open the [Greeks explorer](../tools/greeks-explorer.html), pick **theta**, and plot it against days to expiry for an ATM strike (100) and an OTM strike (110).

## Summary

- Theta is the daily rate of time decay; platforms quote it per calendar day (annual ÷ 365).
- At the money, extrinsic value decays roughly with √T, so decay accelerates sharply in the final 30 days.
- Out-of-the-money theta peaks well before expiry and then shrinks towards zero as little premium remains.
- Market makers price variance over trading days, so weekends and holidays do not create free theta.
- Gamma and theta are bound together: a delta-neutral long option breaks even when the daily move reaches √(2·|theta| ÷ gamma).

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer (theta by time)](../tools/greeks-explorer.html)

## Sources

1. Options Industry Council, *Understanding Options Greeks*, <https://www.optionseducation.org/advancedconcepts/understanding-options-greeks> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
3. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
4. Euan Sinclair, *Volatility Trading, 2nd edition (Wiley)* (ISBN 978-1-118-41673-0).
5. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/shop/general-finance-investments/dynamic-hedging-managing-vanilla-and-exotic-options-p-9780471152804> (accessed 17 December 2026).
6. Fischer Black and Myron Scholes, *The Pricing of Options and Corporate Liabilities, Journal of Political Economy 81(3), 1973, pp. 637-654*, <https://doi.org/10.1086/260062> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
