# Module 6: Probability and expected move

*Level 2: Pricing and volatility · Module 6 of 11 · US listed options · about 17 minutes*

Lognormal returns, N(d2) as the risk-neutral probability of finishing in the money, probability of touching versus probability at expiry, and the one-standard-deviation expected move the market prices.

**Learning objectives.** By the end of this module you will be able to:

- Explain lognormal price distributions and the σ√T rule
- Interpret N(d2) and compare it with delta
- Estimate the probability of touching a level and why it is about twice the expiry probability
- Calculate a one-standard-deviation expected move and relate it to the straddle price

**Watch:** [From volatility to expected move (animated explainer, 60 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## From volatility to a range of outcomes

An implied volatility is more than a pricing input: it describes the range of prices the market is pricing in. This module turns volatility into the probabilities and expected moves traders use every day, and shows where those numbers can mislead.

## Lognormal prices

Black-Scholes assumes that the stock's continuously compounded return over a period is normally distributed. A normal return means a **lognormal** price: prices can never fall below zero, and the distribution has a longer right tail than left. Over T years, with volatility σ, the standard deviation of the log return is **σ√T** [1].

Two consequences follow. First, the most likely price (the median) is slightly below the average price. For the reference XYZ stock at US$100 with 25% volatility and 60 days to go, the risk-neutral median is US$100.14 while the mean is the forward price, US$100.66. Second, an equal percentage move up and down are not equally likely in dollar terms; the model allows bigger dollar gains than losses.

![Lognormal distribution of XYZ at expiry](images/m06-lognormal.png "Risk-neutral distribution of XYZ in 60 days (S=100, IV 25%, r=4%). The shaded area to the right of 110 is N(d2) for the 110 call, 17.7%. The teal band marks the one-standard-deviation range implied by 25% volatility.")

## N(d2): the probability of finishing in the money

In the Black-Scholes formula, **N(d2)** is the risk-neutral probability that a call finishes in the money, and **N(−d2)** is the same for a put. For the XYZ 110 call with 60 days left, N(d2) = **17.7%**.

Traders often use **delta** as a quick stand-in for that probability. It is close but not equal: the 110 call's delta (N(d1)) is **0.205**, a little higher than N(d2), because d1 is always larger than d2 by σ√T. The gap grows with volatility and time, so for long-dated or high-IV options delta overstates the probability noticeably. Level 3, Module 1 returns to this.

| XYZ call strike (S = 100, 60 days, 25% IV) | Delta N(d1) | P(finish ITM) N(d2) | P(touch before expiry) |
|---|---|---|---|
| 90 | 0.876 | 85.4% | 29.4% (to fall to 90) |
| 100 | 0.546 | 50.6% | 100% (already there) |
| 105 | 0.357 | 32.0% | 63.5% |
| 110 | 0.205 | 17.7% | 35.2% |

> **Warning.** These are **risk-neutral** probabilities. They are what the option prices imply if the stock drifts at the risk-free rate; they are not forecasts. Real-world probabilities differ by the stock's expected return and, more importantly, by the volatility risk premium (Module 10). Use them as the market's pricing, not as your edge.

## Probability of touching versus probability at expiry

A price that finishes above 110 must have touched 110 on the way, but plenty of paths touch 110 and then fall back. For a stock with little drift, the probability of touching a level before expiry is roughly **twice** the probability of finishing beyond it. For the 110 strike the continuous-time formula gives a touch probability of **35.2%** against 17.7% at expiry.

This matters for anyone who uses stops or adjusts when a short strike is tested. If you sell the 110 call and plan to act whenever XYZ trades at 110, expect to act in about a third of cases, not one in six. Checking only daily closes lowers the figure: a 200,000-path simulation with one observation per day gave 31.5%.

![Touch versus expiry probabilities](images/m06-touch.png "For XYZ calls with 60 days left (S=100, IV 25%), the probability of the share price touching the strike before expiry (teal) is about twice the probability of finishing above it (gold, N(d2)).")

## The one-standard-deviation expected move

The most widely used rule in options is the **expected move**:

**Expected 1-SD move ≈ S × σ_IV × √(days ÷ 365)**

It gives the size of a one-standard-deviation move over the period, inside which the price finishes about 68% of the time under the model.

> **Worked example.** SPY closed at US$696.15 on 16 December 2026 [2]. With an implied volatility of 24% (close to the VIX close of 23.77 that day [3]), the 30-day expected move is 696.15 × 0.24 × √(30/365) = **US$47.90**, a range of roughly 648 to 744. Over one week (7 days) it is **US$23.14**. The IV of 24% is an illustrative round figure, not a quote for a particular SPY option.

Some traders use 252 trading days instead of 365 calendar days when estimating a one-day move: SPY's one-day move at 24% would be 696.15 × 0.24 ÷ √252 = **US$10.52**. Use calendar days with calendar-day IVs and trading days with trading-day IVs; mixing them overstates or understates the move.

## The market's priced range: the straddle

A quick market-based estimate of the expected move is the price of the **at-the-money straddle** (the call plus the put at the same strike). Under Black-Scholes an ATM straddle is worth about **0.8 × S × σ√T**, because the average absolute move of a normal variable is about 0.8 standard deviations. For the SPY example, the model straddle is **US$38.15**, about 80% of the 47.90 one-SD move. Many platforms quote the straddle (or 85% of it) as the "expected move", so check which definition your platform uses.

![SPY expected-move cone](images/m06-expected-move.png "One and two standard-deviation ranges for SPY from its 16 December 2026 close of US$696.15, using an illustrative 24% implied volatility. The range widens with the square root of time, not linearly.")

> **Australian note.** US expiries settle in US Eastern Time. A weekly SPY expiry at 4:00 pm ET on a Friday is 5:00 am AWST on Saturday while the US is on standard time (November to March), and 4:00 am AWST during US daylight time.

> **Try it.** In the implied volatility and expected move calculator, enter SPY at 696.15, 24% IV and 30 days. Compare the one-SD move, the straddle estimate, and the probabilities of finishing beyond and touching a strike 5% away.

## Summary

- Black-Scholes treats prices as lognormal; the one-SD log move over T years is σ√T.
- N(d2) is the risk-neutral probability of a call finishing in the money; delta is a slightly higher approximation.
- The probability of touching a level before expiry is roughly twice the probability of finishing beyond it.
- Expected 1-SD move ≈ S × IV × √(days ÷ 365); the ATM straddle prices about 0.8 of that move.
- These probabilities are risk-neutral pricing, not forecasts.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Implied volatility and expected move calculator](../tools/iv-expected-move.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
2. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for the realised volatility examples)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
3. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y files)*, <https://www.cboe.com/tradable_products/vix/vix_historical_data/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
