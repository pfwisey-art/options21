# Module 1: The pricing inputs

*Level 2: Pricing and volatility · Module 1 of 11 · US listed options · about 18 minutes*

The six inputs behind every option price, which five you can observe, and why the sixth, volatility, is the market's estimate that the rest of the course revolves around.

**Learning objectives.** By the end of this module you will be able to:

- List the six inputs to an option pricing model and the direction each moves calls and puts
- Distinguish observable inputs from volatility, the market's estimate
- Explain how interest rates, dividends and borrow cost enter option prices
- Quantify each input's effect on a reference option using Black-Scholes

**Watch:** [Six dials of an option price (animated explainer, 78 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Six inputs decide every option price

An option's price is not a matter of opinion about direction. It is set by a small number of inputs, and once you know them you can explain why one contract costs US$4.36 and another US$2.33. The standard pricing models, from Black-Scholes-Merton to the binomial tree, use the same six inputs [1][2][3]:

| Input | Symbol | Observable? | Effect on a call | Effect on a put |
|---|---|---|---|---|
| Underlying price | S | Yes, on screen | Higher S raises value | Higher S lowers value |
| Strike price | K | Yes, fixed in the contract | Higher K lowers value | Higher K raises value |
| Time to expiry | T | Yes, from the calendar | More time usually raises value | More time usually raises value |
| Volatility | σ | **No**, must be estimated | Higher σ raises value | Higher σ raises value |
| Risk-free interest rate | r | Yes, from Treasury bills | Higher r raises value | Higher r lowers value |
| Dividends (and borrow cost) | q or D | Mostly, from announcements | Higher dividends lower value | Higher dividends raise value |

Five of the six are facts you can look up. The sixth, volatility, is the market's estimate of how much the underlying will move. That single unobservable input is why the rest of this level is about volatility.

> **Worked example.** Our reference option throughout Level 2 is on the hypothetical stock XYZ: share price US$100, strike 100, 60 days to expiry, volatility 25%, interest rate 4%, no dividends. Black-Scholes values the call at **US$4.36** and the put at **US$3.71** per share, or US$436 and US$371 per contract. Every figure in this module starts from these values (illustrative, not market data).

![How each input moves the reference option](images/m01-input-effects.png "Change in value of the reference XYZ 100 call (gold) and 100 put (teal) when one input changes and the others are held fixed. Volatility and the share price dominate; rates and dividends matter far less for a 60-day option.")

## Underlying price and strike: the intrinsic part

The share price and the strike work together through moneyness, which you met in Level 1. If XYZ rises from US$100 to US$105, the call rises from 4.36 to **7.56** and the put falls from 3.71 to **1.90**. Moving the strike up to 105 instead has close to the mirror effect: the call falls to **2.33** and the put rises to **6.64**. What matters is the distance between S and K, not either number alone.

## Time: more time, more possibility

More time gives the underlying more chance to make a large move, so both calls and puts are usually worth more with longer to run. Cut the reference option to 30 days and the call falls to **3.02**; stretch it to 120 days and it rises to **6.35**. Notice that doubling time from 60 to 120 days does not double the price. At the money, option value grows roughly with the **square root** of time, a pattern Level 3 explores as theta.

There is one exception to "more time is worth more": a deep in-the-money European put, which can be worth less with more time because the holder must wait to receive the strike. Module 2 explains why.

## Volatility: the only input you cannot see

**Volatility** is the annualised standard deviation of the underlying's returns. A 25% volatility means that, roughly, a one-year move of about plus or minus 25% is one standard deviation. Raise the reference option's volatility to 35% and the call jumps from 4.36 to **5.97**; lower it to 15% and the call falls to **2.76**. Both calls and puts gain from higher volatility, because an option's loss is capped at the premium while its gain grows with the size of the move [4].

Because volatility cannot be observed in advance, traders work backwards: they take the option's market price and ask which volatility makes the model produce that price. The answer is **implied volatility (IV)**, covered in Module 8. Professionals quote options in IV rather than dollars, because IV allows like-for-like comparison across strikes, expiries and underlyings [5].

> **Key point.** When people say an option is "expensive" or "cheap", they almost always mean its implied volatility is high or low compared with what they expect the stock to actually do, not that the dollar premium is large.

## Interest rates: the cost of carrying stock

A call lets you control the upside of 100 shares without paying for them today, so you keep the cash and earn interest until you exercise. Higher rates make that deferral more valuable, so they raise call values. A put is the reverse: you receive the strike only later, so higher rates lower put values. The usual proxy is the yield on a Treasury bill of similar maturity. On 16 December 2026 the 13-week bill yielded 4.39% on a coupon-equivalent basis [6], which is why this course uses 4% in most examples.

For a 60-day option the effect is small: moving the rate from 2% to 6% lifts the reference call only from **4.20** to **4.53**. Rates matter much more for long-dated options such as LEAPS, as you will see with rho in Level 3.

## Dividends and borrow cost

When a stock goes ex-dividend its price drops by about the dividend, but standard US equity options are not adjusted for ordinary cash dividends [7]. So an expected dividend lowers call values and raises put values. Models handle this either as a continuous **dividend yield** (q) or as discrete cash amounts on known ex-dates. With a 2% yield, the reference call falls from 4.36 to **4.19** and the put rises to **3.86**.

**Borrow cost** works the same way. For a hard-to-borrow stock, short sellers pay a fee to borrow shares. Market makers who hedge by shorting stock pass that cost into prices, so the stock behaves as if it paid a dividend equal to the borrow rate. With a 10% annual borrow cost the reference call falls to **3.53** and the put rises to **4.50**: puts trade richer than calls at the same strike. If you see put-call parity apparently "broken" in a heavily shorted stock, borrow cost is usually the reason (Module 3).

> **Australian note.** US interest rates, not the RBA cash rate, drive US option prices, because the hedges are financed in US dollars. Your own funding is in Australian dollars, so currency moves add a separate layer of gain or loss on any US option position.

## Putting the inputs together

![Option value against each input](images/m01-price-vs-inputs.png "Black-Scholes values of the reference XYZ call and put as each input varies across a realistic range, with the other inputs fixed at S=100, K=100, 60 days, 25% volatility, 4% rate.")

The chart above shows the shape of each relationship. Price and strike produce curves that bend; volatility produces an almost straight line for an at-the-money option (which is why IV works as a quoting unit); time produces a square-root-shaped curve; rates and dividends produce gentle slopes.

> **Try it.** Open the Black-Scholes and binomial pricer, load the reference option and change one input at a time. Then set the dividend yield to 10% and confirm that the put becomes more expensive than the call at the 100 strike.

## Summary

- Six inputs set an option's price: underlying price, strike, time, volatility, interest rate, and dividends or borrow cost.
- Five inputs are observable; volatility is the market's estimate, so options are quoted and compared in implied volatility.
- Higher volatility and more time raise both calls and puts; higher rates help calls and hurt puts; dividends and borrow cost hurt calls and help puts.
- For short-dated options, the share price and volatility dominate; rates and dividends matter most for long-dated and deep in-the-money options.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-Scholes and binomial pricer](../tools/bs-binomial-pricer.html)

## Sources

1. Fischer Black and Myron Scholes, *The Pricing of Options and Corporate Liabilities, Journal of Political Economy 81(3), 1973, pp. 637-654*, <https://doi.org/10.1086/260062> (accessed 17 December 2026).
2. Robert C. Merton, *Theory of Rational Option Pricing, Bell Journal of Economics and Management Science 4(1), 1973*, <https://doi.org/10.2307/3003143> (accessed 17 December 2026).
3. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
4. Options Industry Council, *Volatility and the Greeks*, <https://www.optionseducation.org/advancedconcepts/volatility-the-greeks> (accessed 17 December 2026).
5. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
6. US Department of the Treasury, *Daily Treasury Bill Rates (2026)*, <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_bill_rates&field_tdr_date_value=2026> (accessed 17 December 2026).
7. The Options Clearing Corporation, *Equity Options product specifications*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
