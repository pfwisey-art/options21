# Module 5: Black-Scholes-Merton

*Level 2: Pricing and volatility · Module 5 of 11 · US listed options · about 18 minutes*

The Black-Scholes-Merton formula term by term, its assumptions and where each breaks, Black-76 for options on futures, approximations for American options, and how to build your own pricer.

**Learning objectives.** By the end of this module you will be able to:

- Calculate a Black-Scholes-Merton call and put value by hand
- Interpret N(d1) and N(d2)
- Explain each model assumption and how real markets depart from it
- Apply Black-76 to options on futures and choose a method for American options
- Build a pricer in Excel or Python

**Watch:** [Inside the Black-Scholes formula (animated explainer, 71 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## The formula that launched modern options trading

In 1973, the same year the Chicago Board Options Exchange opened, Fischer Black and Myron Scholes published a formula for the value of a European option, and Robert Merton extended it, including to stocks paying a continuous dividend [1][2]. The **Black-Scholes-Merton (BSM)** model is still the common language of options: every broker's implied volatility and Greeks start from it.

For a European call and put on a stock with continuous dividend yield q:

- **C = S·e^(−qT)·N(d1) − K·e^(−rT)·N(d2)**
- **P = K·e^(−rT)·N(−d2) − S·e^(−qT)·N(−d1)**
- d1 = [ln(S/K) + (r − q + σ²/2)·T] ÷ (σ√T), and d2 = d1 − σ√T

N(·) is the cumulative standard normal distribution: N(x) is the probability that a standard normal variable is below x.

## Reading the formula

The call formula has two parts. **S·N(d1)** is the present value of the shares you expect to receive if the call finishes in the money, weighted in a particular way; **K·e^(−rT)·N(d2)** is the present value of the strike you expect to pay. **N(d1)** is the call's delta, the number of shares in the replicating portfolio from Module 4. **N(d2)** is the risk-neutral probability that the call finishes in the money (Module 6).

> **Worked example.** For the reference XYZ option (S = 100, K = 100, 60 days, 25% volatility, 4% rate, no dividends): T = 60/365 = 0.1644, d1 = **0.1156**, d2 = **0.0142**, N(d1) = **0.5460** and N(d2) = **0.5057**. So C = 100 × 0.5460 − 100 × e^(−0.04 × 0.1644) × 0.5057 = 54.60 − 50.23 = **US$4.36**, matching Module 1. By put-call parity the put is **US$3.71**.

![Anatomy of the Black-Scholes call](images/m05-bsm-anatomy.png "The call value (gold) is the gap between S·N(d1), the stock leg (teal), and K·e^(−rT)·N(d2), the strike leg (violet). Far in the money both legs approach their maximum and the call approaches S − K·e^(−rT).")

## The assumptions, and where each one breaks

BSM is derived by showing that a continuously adjusted hedge of shares and cash replicates the option. That requires assumptions, and knowing where they fail is as important as knowing the formula [3][4].

| Assumption | Reality | What it means for you |
|---|---|---|
| Volatility is constant | Volatility changes over time and differs by strike and expiry | Each strike trades at its own IV: the volatility surface (Module 9) |
| Prices move continuously (no jumps) | Earnings, news and crashes cause gaps | Out-of-the-money puts and short-dated options before events trade above flat-volatility prices |
| Returns are normally distributed (prices lognormal) | Real returns have fat tails | Large moves happen far more often than the model says |
| Trading is continuous and costless | Hedging is discrete; spreads and commissions exist | Hedges leave residual risk; market makers need a margin (Level 3, Module 9) |
| Constant, known interest rate and dividends | Both change, and dividends can be cut | Long-dated options carry rate and dividend risk (rho, Level 3) |
| European exercise | US stock and ETF options are American | Use a tree or an approximation for American options |

The fat-tail problem is easy to see in real data. From January 2016 to 16 December 2026, SPY had 2,754 daily returns with an annualised volatility of 17.6%. A normal distribution predicts about seven days with moves beyond three standard deviations and fewer than one beyond four. SPY actually had **40** beyond three and **22** beyond four, including an 11.4% fall on 16 March 2020 [5]. Merton's 1976 jump-diffusion model was an early attempt to add such jumps [6].

![SPY daily returns versus the normal curve](images/m05-fat-tails.png "Histogram of SPY daily log returns, January 2016 to 16 December 2026 (adjusted daily bars, historical data), against a normal curve with the same volatility. The real distribution is more peaked and has far fatter tails.")

> **Key point.** Traders keep using Black-Scholes not because they believe its assumptions, but because it turns any option price into one number, implied volatility, and the departures from the assumptions show up as patterns in that number.

## Black-76 for options on futures

Fischer Black adapted the model in 1976 for options on futures and forwards [7]. Because a futures contract costs nothing to enter, the futures price F replaces S·e^(−qT) and the drift disappears:

- **C = e^(−rT)·[F·N(d1) − K·N(d2)]**, with d1 = [ln(F/K) + σ²T/2] ÷ (σ√T)

This is the standard model for CME options on E-mini S&P 500 futures, Treasury futures, crude oil and gold. It is also how SPX options are often analysed: price them against the implied forward rather than the index.

> **Example.** An at-the-money option on a futures price of 7,000 with 30 days to expiry, 22% volatility and a 4.39% rate is worth **175.47 points** under Black-76 (illustrative).

## Approximations for American options

There is no closed-form formula for an American put. Practitioners use trees (Module 4) or fast analytical approximations. The best known is **Barone-Adesi and Whaley (1987)**, which adds an early-exercise premium to the European value [8][9].

> **Worked example.** One-year XYZ 100 put, 25% volatility, 4% rate. European (BSM): **7.92**. American by a 500-step tree: **8.31**. American by Barone-Adesi-Whaley: **8.31**. For a deeper put with the stock at 80, the tree gives 20.59 and the approximation 20.50, both well above the European 19.03.

![American put approximations](images/m05-american-approx.png "Early-exercise premium on a one-year XYZ 100 put: American value from a 500-step tree and from the Barone-Adesi-Whaley approximation, minus the European Black-Scholes value. The premium grows as the put goes deeper in the money.")

## Building your own pricer

You should build a pricer once, by hand, so that the numbers on your platform are never a black box. The Level 2 assessment asks you to do exactly this. In Excel, with S, K, T (years), r, q and σ in cells B1 to B6:

    d1:   =(LN(B1/B2)+(B4-B5+B6^2/2)*B3)/(B6*SQRT(B3))
    d2:   =d1-B6*SQRT(B3)
    Call: =B1*EXP(-B5*B3)*NORM.S.DIST(d1,TRUE)-B2*EXP(-B4*B3)*NORM.S.DIST(d2,TRUE)
    Put:  =B2*EXP(-B4*B3)*NORM.S.DIST(-d2,TRUE)-B1*EXP(-B5*B3)*NORM.S.DIST(-d1,TRUE)

In Python, the same thing takes a few lines with scipy:

    from math import log, sqrt, exp
    from scipy.stats import norm
    def bsm(S, K, T, r, sigma, kind="call", q=0.0):
        d1 = (log(S/K) + (r - q + sigma**2/2)*T) / (sigma*sqrt(T)); d2 = d1 - sigma*sqrt(T)
        if kind == "call": return S*exp(-q*T)*norm.cdf(d1) - K*exp(-r*T)*norm.cdf(d2)
        return K*exp(-r*T)*norm.cdf(-d2) - S*exp(-q*T)*norm.cdf(-d1)

Test it: bsm(100, 100, 60/365, 0.04, 0.25) should return 4.36.

> **Try it.** The Black-Scholes and binomial pricer shows d1, d2, N(d1) and N(d2) for any inputs, and prices Black-76 and American options side by side.

## Summary

- Black-Scholes-Merton: C = S·e^(−qT)·N(d1) − K·e^(−rT)·N(d2); N(d1) is the call delta, N(d2) the risk-neutral probability of finishing in the money.
- Its assumptions (constant volatility, no jumps, lognormal prices, costless continuous hedging) all fail to some degree; real returns have fat tails.
- Traders use the model as a quoting device: deviations from its assumptions appear as the volatility surface.
- Black-76 prices options on futures; trees or Barone-Adesi-Whaley price American options.
- Build a pricer yourself in Excel or Python and check it against known values.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-Scholes and binomial pricer](../tools/bs-binomial-pricer.html)

## Sources

1. Fischer Black and Myron Scholes, *The Pricing of Options and Corporate Liabilities, Journal of Political Economy 81(3), 1973, pp. 637-654*, <https://doi.org/10.1086/260062> (accessed 17 December 2026).
2. Robert C. Merton, *Theory of Rational Option Pricing, Bell Journal of Economics and Management Science 4(1), 1973*, <https://doi.org/10.2307/3003143> (accessed 17 December 2026).
3. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
4. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
5. Alpaca Markets, *Historical Stock Data API (consolidated SIP daily bars used for the realised volatility examples)*, <https://docs.alpaca.markets/docs/historical-stock-data-1> (accessed 17 December 2026).
6. Robert C. Merton, *Option Pricing When Underlying Stock Returns Are Discontinuous, Journal of Financial Economics 3(1-2), 1976*, <https://doi.org/10.1016/0304-405X(76)90022-2> (accessed 17 December 2026).
7. Fischer Black, *The Pricing of Commodity Contracts, Journal of Financial Economics 3(1-2), 1976, pp. 167-179*, <https://doi.org/10.1016/0304-405X(76)90024-6> (accessed 17 December 2026).
8. Giovanni Barone-Adesi and Robert E. Whaley, *Efficient Analytic Approximation of American Option Values, Journal of Finance 42(2), 1987*, <https://doi.org/10.1111/j.1540-6261.1987.tb02569.x> (accessed 17 December 2026).
9. Espen Gaarder Haug, *The Complete Guide to Option Pricing Formulas, 2nd edition (McGraw-Hill)*, <https://openlibrary.org/books/OL7299213M/The_Complete_Guide_to_Option_Pricing_Formulas> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
