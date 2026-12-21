# Module 2: No-arbitrage bounds and early exercise

*Level 2: Pricing and volatility · Module 2 of 11 · US listed options · about 17 minutes*

The limits logic places on any option price, why an American call on a non-dividend stock should never be exercised early, and when calls before ex-dividend dates and deep in-the-money puts should be.

**Learning objectives.** By the end of this module you will be able to:

- State the upper and lower bounds for European and American calls and puts
- Explain why early exercise of a call on a non-dividend stock destroys value
- Decide whether to exercise an in-the-money call before an ex-dividend date
- Explain why deep in-the-money puts may be exercised early and European puts can trade below intrinsic value

**Watch:** [When early exercise makes sense (animated explainer, 70 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Why prices have boundaries

Before any model, simple logic limits what an option can be worth. If a price broke one of these limits, a trader could lock in a riskless profit, an **arbitrage**, and the buying or selling that followed would push the price back. These **no-arbitrage bounds** were set out by Merton in 1973 and hold whatever you believe about volatility [1][2].

| Option | Lower bound | Upper bound |
|---|---|---|
| European call (no dividends) | max(S − K·e^(−rT), 0) | S |
| American call | max(S − K, S − K·e^(−rT), 0) | S |
| European put | max(K·e^(−rT) − S, 0) | K·e^(−rT) |
| American put | max(K − S, 0) | K |

Here **K·e^(−rT)** is the present value of the strike: the amount you would need to invest today at the risk-free rate to have K at expiry. With a 4% rate and six months to go, the present value of a 95 strike is 95 × e^(−0.04 × 0.5) = **US$93.12**.

## The call bounds in practice

A call can never be worth more than the stock: why pay more for the right to buy a share than the share itself costs? And a European call on a non-dividend stock can never be worth less than **S − K·e^(−rT)**. If it were, you could buy the call, short the stock and invest the proceeds; at expiry you would be ahead in every scenario.

> **Worked example.** XYZ is at US$100. A six-month 95 call (25% volatility, 4% rate) has a lower bound of 100 − 93.12 = **US$6.88**, slightly more than its intrinsic value of US$5.00, because the call lets you pay the 95 later. Black-Scholes values it at **US$10.79**, comfortably inside the bounds. Per contract, the bound is US$688 and the model value US$1,079 (illustrative).

![Call price bounds](images/m02-call-bounds.png "A six-month XYZ call priced by Black-Scholes always lies between the upper bound S (the share itself) and the lower bound S − K·e^(−rT). The gap between the gold curve and the lower bound is volatility value.")

## Why you should not exercise a call early on a non-dividend stock

That lower bound has a striking consequence. An American call on a stock that pays no dividend before expiry is worth at least S − K·e^(−rT), which is more than its exercise value S − K whenever rates are positive. Exercising early therefore throws money away: you give up the remaining time value and you pay the strike sooner than you need to [1]. If you no longer want the call, **sell it** rather than exercise it. This is why an American call on a non-dividend stock is priced exactly like a European call.

## Early exercise of calls before an ex-dividend date

Dividends change the answer. A call holder does not receive the dividend; a shareholder does. On the ex-dividend date the share price drops by about the dividend, and the call drops with it. So the night before the ex-date, the holder of an in-the-money call compares two things:

- **What exercising gains:** the dividend.
- **What exercising costs:** the call's remaining time value (extrinsic value), plus the interest on paying the strike early.

If the dividend is larger, exercising the day before the ex-date (the last day you can buy the stock and receive the dividend) is rational [3][2].

> **Worked example.** XYZ is at US$100 and goes ex-dividend tomorrow with a US$3.00 dividend. A deep in-the-money 80 call with 30 days left trades around **US$20.26** (25% volatility), of which only **US$0.26** is time value. Exercising captures the US$3.00 dividend and sacrifices US$0.26, so the holder exercises. A writer short that call should expect to be assigned, and if they are, they will owe the dividend on the shares they deliver short.

![Dividend versus time value by strike](images/m02-dividend-exercise.png "Time value of 30-day XYZ calls across strikes (S=100, 25% volatility) compared with a US$3.00 dividend. Where the bar sits below the dividend line, early exercise the day before the ex-date is rational.")

This is the main reason short calls are assigned early in practice. Check the ex-dividend calendar for every stock where you are short in-the-money calls.

## Early exercise of deep in-the-money puts

For puts the logic runs the other way, and dividends make early exercise *less* likely. A deep in-the-money put holder who exercises receives the strike now and can earn interest on it. If the put is so deep in the money that it has almost no chance of finishing out of the money, waiting only delays the cash. That is why an American put can be worth more than a European put, and why the European put's lower bound is only K·e^(−rT) − S, which can sit *below* intrinsic value.

> **Worked example.** XYZ collapses to US$60. A one-year European 100 put (25% volatility, 4% rate) is worth only **US$36.30**, less than its US$40.00 intrinsic value, because the US$100 is received a year from now. The equivalent American put is worth the full **US$40.00**: the binomial model in Module 4 says exercise immediately.

![European versus American put](images/m02-put-bounds.png "A one-year 100 put. At low share prices the European put (teal) falls below intrinsic value (grey), while the American put (gold, binomial tree) never does: below the early-exercise boundary it equals intrinsic value.")

Equity and ETF options listed in the US are American-style, so these rules matter for SPY, AAPL and every other stock or ETF option. Most broad index options such as SPX and XSP are European-style and cash-settled, so they can never be exercised early and are never assigned early [4][5].

> **Key point.** Early exercise has a simple test. Exercise only when what you gain (a dividend for calls, interest on the strike for puts) is worth more than the time value you give up. Otherwise selling the option is better than exercising it.

> **Try it.** In the pricer, set S = 60, K = 100, one year, 25% volatility, 4% rate, and compare the European and American put values. Switch to tree view to see which nodes are marked for early exercise.

## Summary

- No-arbitrage bounds limit option prices whatever volatility is; a price outside them offers riskless profit.
- A European call is worth at least S − K·e^(−rT), so an American call on a non-dividend stock should never be exercised early; sell it instead.
- Calls may be exercised the day before an ex-dividend date when the dividend exceeds the remaining time value, which is when short calls get assigned early.
- Deep in-the-money puts can be worth exercising early to receive the strike sooner; a European put can trade below intrinsic value.
- US stock and ETF options are American-style; SPX and XSP are European-style and cannot be exercised early.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-Scholes and binomial pricer](../tools/bs-binomial-pricer.html)

## Sources

1. Robert C. Merton, *Theory of Rational Option Pricing, Bell Journal of Economics and Management Science 4(1), 1973*, <https://doi.org/10.2307/3003143> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
3. Options Industry Council, *Options Exercise (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-exercise> (accessed 17 December 2026).
4. The Options Clearing Corporation, *Equity Options product specifications*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications> (accessed 17 December 2026).
5. Cboe Global Markets, *SPX Index Options fact sheet*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
