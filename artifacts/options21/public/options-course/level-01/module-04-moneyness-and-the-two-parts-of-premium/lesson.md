# Module 4: Moneyness and the two parts of premium

*Level 1: Foundations · Module 4 of 11 · US listed options · about 17 minutes*

In, at and out of the money for calls and puts; splitting premium into intrinsic and extrinsic value; and why extrinsic value always decays to zero by expiry.

**Learning objectives.** By the end of this module you will be able to:

- Classify calls and puts as ITM, ATM or OTM
- Calculate intrinsic and extrinsic value from a premium
- Explain where extrinsic value is largest and why
- Describe the non-linear pattern of time decay

**Watch:** [Time value melts away (animated explainer, 68 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Moneyness: where the strike sits relative to the price

**Moneyness** describes the relationship between an option's strike price and the current price of the underlying. It tells you whether the option would be worth anything if exercised right now.

| | **Call** (right to buy at K) | **Put** (right to sell at K) |
|---|---|---|
| **In the money (ITM)** | Underlying price **above** strike (S > K) | Underlying price **below** strike (S < K) |
| **At the money (ATM)** | Underlying price at or very near the strike (S ≈ K) | Underlying price at or very near the strike (S ≈ K) |
| **Out of the money (OTM)** | Underlying price **below** strike (S < K) | Underlying price **above** strike (S > K) |

Calls and puts are mirror images. With SPY at US$600, a 580 call is in the money (you could buy at 580 something worth 600), while a 580 put is out of the money (nobody would choose to sell at 580 something worth 600). A strike far from the current price is described as **deep** in or out of the money. "Near the money" is used loosely for strikes close to the current price [1].

![Moneyness map for calls and puts](images/m04-moneyness.png "With the underlying at US$100, strikes below 100 are in the money for calls and out of the money for puts; strikes above 100 are the reverse.")

## The two parts of premium

Every option premium can be split into two pieces:

**Premium = intrinsic value + extrinsic (time) value**

**Intrinsic value** is what the option would be worth if exercised immediately, and it can never be negative:

- Call intrinsic value = max(S − K, 0)
- Put intrinsic value = max(K − S, 0)

**Extrinsic value** (also called **time value**) is everything else: the amount buyers are willing to pay above intrinsic value for the *possibility* that the option becomes more valuable before expiry. It is never negative for a fairly priced option, and it is what makes an out-of-the-money option worth anything at all. (A deep in-the-money European put, or a European option on an underlying paying a large dividend, can trade slightly below intrinsic value. That is a Level 2 topic.)

> **Worked example.** Suppose XYZ trades at US$105.
> - A 100 call trading at US$7.40 has intrinsic value of 105 − 100 = **US$5.00** and extrinsic value of 7.40 − 5.00 = **US$2.40**.
> - A 110 call trading at US$1.90 has **zero** intrinsic value (105 is below 110), so all **US$1.90** is extrinsic.
> - A 110 put trading at US$6.30 has intrinsic value of 110 − 105 = **US$5.00** and extrinsic value of **US$1.30**.
> In dollars per contract, the 100 call costs US$740, of which US$500 is intrinsic and US$240 is time value.

![Intrinsic and extrinsic value across strikes](images/m04-intrinsic-extrinsic.png "Black-Scholes call prices across strikes with the stock at US$100, 45 days to expiry and 25% implied volatility. Gold is intrinsic value; teal is extrinsic value, which peaks at the money.")

Three patterns are worth memorising, and the chart above shows all of them:

1. **Extrinsic value is largest at the money.** That is where the outcome is most uncertain: the option could finish worth a lot or nothing.
2. **Deep in-the-money options are mostly intrinsic value.** They behave much like the underlying itself.
3. **Out-of-the-money options are all extrinsic value.** Their price is entirely a bet on movement before expiry.

## What determines extrinsic value

Level 2 covers option pricing properly, but you should know the main drivers now:

- **Time to expiry.** More time means more chance of a large move, so more extrinsic value.
- **Volatility.** The more the market expects the underlying to move (its **implied volatility**), the more an option is worth.
- **Interest rates and dividends.** Higher interest rates slightly raise call values and lower put values; expected dividends lower call values and raise put values.

## Why extrinsic value decays to zero at expiry

At the moment of expiry there is no time left for anything to change, so an option is worth exactly its intrinsic value: max(S − K, 0) for a call, max(K − S, 0) for a put. Every cent of extrinsic value must therefore disappear by expiry. OCC's disclosure document describes options as wasting assets for exactly this reason [2]. This erosion is called **time decay**, and it is measured by the Greek **theta** (Level 3).

Time decay is not linear. For an at-the-money option, extrinsic value is roughly proportional to the **square root** of time remaining, so it shrinks slowly when expiry is months away and very quickly in the final weeks and days. Under Black-Scholes, an at-the-money option with a quarter of the time left is worth roughly half as much in extrinsic value, not a quarter.

![Extrinsic value decaying to expiry](images/m04-time-decay.png "Extrinsic value of 100-strike calls with the stock held at US$100 (ATM), US$108 (ITM) and US$92 (OTM), 25% volatility. Decay accelerates for the at-the-money option as expiry approaches.")

> **Key point.** Option buyers pay for extrinsic value and lose it as time passes unless the underlying moves enough. Option writers collect extrinsic value and earn it as time passes, but carry the risk of a large move. Every strategy in this course is a trade-off between those two sides.

## Moneyness changes with the market

Moneyness is not a fixed feature of a contract. As the underlying moves, the same option can go from out of the money to at the money to in the money and back again. A call bought out of the money that ends in the money at expiry has intrinsic value; one that ends out of the money expires worthless, no matter how close it came along the way.

> **Try it.** In the option chain explorer tool, set the underlying to US$100 and 60 days to expiry. Note the extrinsic value of the 100 call. Then change days to expiry to 15, and then to 1. Compare how much extrinsic value disappeared in each step.

## Summary

- Calls are in the money when S > K; puts are in the money when S < K. At the money means S ≈ K.
- Premium = intrinsic value + extrinsic value. Intrinsic is max(S − K, 0) for calls and max(K − S, 0) for puts.
- Extrinsic value is largest at the money and falls to zero at expiry, accelerating as expiry nears.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Option chain explorer](../../tools/option-chain-explorer.html)

## Sources

1. Options Industry Council, *What is an Option?*, <https://www.optionseducation.org/optionsoverview/what-is-an-option> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
