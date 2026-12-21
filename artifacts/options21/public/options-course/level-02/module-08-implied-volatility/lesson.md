# Module 8: Implied volatility

*Level 2: Pricing and volatility · Module 8 of 11 · US listed options · about 17 minutes*

Backing implied volatility out of an option price, why IV is the market's quoting unit, IV rank versus IV percentile, and how volatility mean-reverts, with real VIX history.

**Learning objectives.** By the end of this module you will be able to:

- Solve for implied volatility by bisection or Newton-Raphson
- Explain why options are quoted and compared in implied volatility
- Calculate IV rank and IV percentile and explain why they can disagree
- Describe the mean reversion and spike behaviour of volatility

**Watch:** [Solving for implied volatility (animated explainer, 59 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## Running the model backwards

Black-Scholes takes six inputs and returns a price. **Implied volatility (IV)** reverses the process: take the option's market price, keep the five observable inputs, and find the volatility that makes the model reproduce the price. That number is the market's consensus estimate of future volatility for that option, plus whatever premium sellers demand for bearing the risk [1][2].

## Backing IV out of a price

There is no formula that gives volatility directly, so IV is found numerically. Two common methods:

- **Bisection.** Pick a low and a high volatility, check which side the market price falls on, halve the interval, and repeat. Slow but foolproof.
- **Newton-Raphson.** Start with a guess and improve it with σ_new = σ_old − (model price − market price) ÷ vega, where **vega** is the price change per unit of volatility. It converges in a few steps.

> **Worked example.** The XYZ 105 call with 60 days to expiry (S = 100, r = 4%) trades at **3.10**. Start at 25%: the model price is 2.33 and vega is 15.13 per unit (0.15 per vol point), so the next guess is 0.25 − (2.33 − 3.10) ÷ 15.13 = **30.12%**. That prices at 3.11; one more step gives **30.04%**, which reproduces 3.10 exactly. The market is pricing XYZ to move at about 30% a year over the next 60 days (illustrative).

![Solving for implied volatility](images/m08-iv-solve.png "Black-Scholes value of the XYZ 105 call (60 days, S=100, r=4%) for volatilities from 5% to 60%. The market price of 3.10 crosses the curve at 30.04%, the implied volatility. Dots show the Newton-Raphson steps from a 25% starting guess.")

Use the **mid-price** between bid and ask; IV from the bid and the ask can differ by several vol points in illiquid options. For American options, platforms back IV out of a tree or approximation rather than Black-Scholes, and dividend assumptions change the answer, which is one reason two platforms can show different IVs for the same option.

## IV as the market's quoting unit

Dollar premiums are hard to compare: a US$3.10 option on a US$100 stock and a US$18 option on SPY tell you nothing side by side. IV puts every option on the same scale, which is why professional market makers quote and think in volatility. "The 30-day SPY puts are 24 bid, 25 offered" is a statement about vol points, and the dollar price follows from the model [3].

Useful rules of thumb:

- For an at-the-money option, **price ≈ 0.4 × S × σ × √T**, so price is roughly proportional to IV. The reference XYZ option: 0.4 × 100 × 0.25 × √(60/365) = 4.05, against the exact 4.36 (the difference is mostly interest).
- **One vol point** changes the reference call's price by its vega, about **US$0.16** per share (US$16 per contract).

> **Key point.** Comparing IV with realised volatility (Module 7) is the core question of options pricing: is the market charging more or less for movement than the stock is likely to deliver?

## IV rank and IV percentile

A stock with an IV of 40% might be calm by its own standards; another at 20% might be unusually excited. Two common measures put today's IV in the context of its own past year:

- **IV rank** = (current IV − 52-week low) ÷ (52-week high − 52-week low) × 100
- **IV percentile** = percentage of days in the past year when IV was below today's level

> **Worked example (historical data).** Treat the VIX as the 30-day implied volatility of the S&P 500. Over the 252 trading days to 16 December 2026 the VIX ranged from a low of **13.60** (26 December 2025) to a high of **35.89** (20 November 2026), and closed at **23.77** on 16 December 2026 [4]. IV rank = (23.77 − 13.60) ÷ (35.89 − 13.60) = **45.6**. Yet IV percentile was **86.5**: the VIX had been lower than 23.77 on 86.5% of days.

![VIX rank versus percentile](images/m08-iv-rank.png "VIX closes for the 252 trading days to 16 December 2026 (historical data). One spike to 35.89 stretches the range, so IV rank (45.6) understates how elevated the VIX is; IV percentile (86.5) captures it better.")

The example shows why both measures exist. A single spike inflates the 52-week high and drags IV rank down, while percentile counts days and is less sensitive to one extreme. Neither is a signal by itself.

## Mean reversion of volatility

Volatility tends to **revert to a long-run level**. Spikes fade, and very calm periods eventually end. Since January 1990 the VIX has averaged **19.43** with a median of **17.59**. It has closed above 30 on only 7.9% of days, with a record close of **82.69** on 16 March 2020 and a low of **9.14** on 3 November 2017 [4].

![VIX since 1990](images/m08-mean-reversion.png "Daily VIX closes from 2 January 1990 to 16 December 2026 (historical data) with the long-run mean (19.43) and median (17.59). Spikes are sharp and short; calm periods are long.")

Two features of the chart matter for traders. First, spikes are **fast and asymmetric**: the VIX can double in days, while declines take weeks. Second, mean reversion says nothing about timing. In 2008 the VIX's yearly average was 32.7, and it averaged 31.5 the following year. Selling options purely because IV "should" fall has caught out many traders.

> **Australian note.** US volatility spikes often begin during the US session, which runs from 1:30 am to 8:00 am AWST while the US is on daylight time and 10:30 pm to 5:00 am AWST during US standard time. Positions that rely on IV falling need a plan for moves that happen while you sleep.

> **Try it.** In the implied volatility and expected move calculator, enter the XYZ example (price 3.10, S = 100, K = 105, 60 days, 4%) and confirm the 30.04% IV. Then paste a year of IV readings into the IV rank panel.

## Summary

- Implied volatility is the volatility that makes the model reproduce the option's market price; it is found numerically.
- IV is the market's quoting unit because it compares options across strikes, expiries and underlyings.
- IV rank uses the 52-week range; IV percentile counts days below today's level; one spike can make them disagree sharply.
- Volatility mean-reverts over time, but spikes are fast and timing is unpredictable.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Implied volatility and expected move calculator](../tools/iv-expected-move.html)

## Sources

1. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
2. Options Industry Council, *Volatility and the Greeks*, <https://www.optionseducation.org/advancedconcepts/volatility-the-greeks> (accessed 17 December 2026).
3. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
4. Cboe Global Markets, *VIX Index historical data (daily VIX, VIX1D, VIX9D, VIX3M, VIX6M, VIX1Y files)*, <https://www.cboe.com/tradable_products/vix/vix_historical_data/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
