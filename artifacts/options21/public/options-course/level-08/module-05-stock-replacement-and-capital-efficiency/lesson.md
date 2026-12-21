# Module 5: Stock replacement and capital efficiency

*Level 8: Options in investment portfolios · Module 5 of 11 · US listed options · about 17 minutes*

Replacing shares with deep in-the-money calls and LEAPS, what the time value of such a call really pays for, and the 90/10 cash-plus-calls structure.

**Learning objectives.** By the end of this module you will be able to:

- Build a stock replacement position with deep in-the-money calls or LEAPS
- Decompose a deep in-the-money call's time value into interest, put value and dividends
- Compare shares, stock replacement and a 90/10 structure across outcomes
- Explain when freed-up capital turns stock replacement into leverage

**Watch:** [Exposure without the full outlay (animated explainer, 66 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## Why replace shares with options

**Stock replacement** means holding call options instead of shares to get similar market exposure with less capital. The investor keeps the upside, limits the worst-case loss to the premium paid, and frees cash that can earn interest. The price is the option's time value, and the risk is that freed-up cash gets spent on more exposure.

Three building blocks are used:

- **Deep in-the-money calls**, with a delta around 0.85 to 0.95, which move almost one-for-one with the shares.
- **LEAPS** (Long-Term Equity AnticiPation Securities): listed calls and puts with expiries up to about three years, so the position needs rolling less often [1].
- **FLEX options**: exchange-listed options on Cboe with customised strikes, expiries and exercise styles, used mainly by institutions and by the buffer ETFs in Module 8 [2].

## Deep in-the-money calls on SPY

> **Worked example.** SPY trades at US$680 (illustrative, not market data). An investor wants exposure equal to 1,000 shares (US$680,000). One-year SPY calls are priced with Black-Scholes at r 3.9% and a 1.1% dividend yield, with implied volatility of 21% for the 550 strike (reflecting skew) and 16% for the 680 strike.
>
> - **Shares:** 1,000 SPY cost **US$680,000**.
> - **Deep in-the-money calls:** ten 550 calls at **151.45** cost **US$151,450**, with a delta of **0.88** each, equivalent to about 884 shares. The other US$528,550 stays in Treasury bills, earning about US$21,021 over the year at 3.9%.

The call costs 151.45, of which 130.00 is intrinsic value (680 − 550) and **21.45 is time value**. That time value is not simply lost. Put-call parity breaks it into three parts:

| Component | Per share | Meaning |
|---|---|---|
| Interest on the strike | +21.04 | The call holder does not pay the US$550 strike until exercise, so keeps that cash earning interest |
| Value of the 550 put | +7.85 | The call can never lose more than its premium: a built-in crash insurance policy |
| Dividends forgone | −7.44 | Call holders do not receive SPY's dividends |
| **Time value** | **21.45** | |

![What a deep in-the-money call costs](images/m05-time-value.png "The 550 call's premium is 130 of intrinsic value plus 21.45 of time value. The time value pays for interest saved on the strike and a built-in put, less dividends forgone.")

So a deep in-the-money call is equivalent to owning the shares with borrowed money and a protective put. If the investor keeps the freed cash in T-bills, the interest earned largely offsets the time value.

## The 90/10 structure

The **90/10 structure** puts 90% of the capital in Treasury bills and about 10% in at-the-money calls. With US$680,000, 10% is US$68,000; at 52.22 per one-year 680 call (delta 0.59), that buys **13 contracts** (US$67,886), leaving **US$612,114** in T-bills earning about US$24,344.

| SPY in one year | 1,000 shares (with dividends) | 10 deep ITM calls + T-bills | 90/10 (13 ATM calls + T-bills) |
|---|---|---|---|
| 544 (−20%) | −US$128,479 | −US$130,429 | −US$43,542 |
| 612 (−10%) | −US$60,479 | −US$68,429 | −US$43,542 |
| 680 (unchanged) | +US$7,521 | −US$429 | −US$43,542 |
| 748 (+10%) | +US$75,521 | +US$67,571 | +US$44,858 |
| 816 (+20%) | +US$143,521 | +US$135,571 | +US$133,258 |

![Three ways to hold SPY exposure](images/m05-replacement.png "One-year profit and loss of 1,000 SPY shares, ten deep in-the-money 550 calls with the remaining cash in T-bills, and a 90/10 structure. The option positions cap the loss; the 90/10 loses its maximum of about US$43,500 if SPY does not rise.")

The deep in-the-money calls track the shares closely in every scenario above, trailing by the time value less the interest earned; below the 550 strike their loss stops while the shares keep falling. The 90/10 has the most limited downside (the premium less interest) but needs a meaningful rise just to break even. It suits investors whose priority is protecting capital while keeping some participation.

> **Key point.** Stock replacement changes the *shape* of exposure, not its cost. The time value of the call is the price of the built-in put and the financing, so compare it with the interest earned on the freed cash, not with zero.

## Managing a replacement position

- **Delta drifts.** If SPY falls towards the strike, the 550 call's delta falls and the position no longer tracks the shares. Roll down to restore the target delta, or accept less exposure.
- **Roll before the last months.** Time decay accelerates near expiry. Most programs roll LEAPS when about three to six months remain.
- **Dividends and early exercise.** A deep in-the-money American-style call with little time value may be worth exercising just before an ex-dividend date to capture the dividend; a short call holder must watch for this too (Level 9). As a holder, the alternative is to roll.
- **Margin.** Listed options with more than nine months to expiry can be bought on margin at 75% of their cost under Cboe and FINRA rules; shorter options must be paid in full [3][4]. Buying stock replacement calls on margin defeats the purpose.

## When capital efficiency becomes leverage

The freed-up US$528,550 is what makes the position safe. If it is used to buy more calls, the "replacement" becomes a leveraged bet: ten calls became forty, and a 20% fall in SPY that cost the share investor US$136,000 would cost about four times as much. Write the rule into the overlay policy: **the notional exposure of the calls may not exceed the capital set aside for them**.

> **Australian note.** For an Australian resident, call premiums, gains on closing calls and the cost base of shares acquired by exercise all have specific Australian tax treatments, and LEAPS held for more than 12 months do not automatically qualify for the capital gains discount in the way shares might. Check the treatment with a registered tax agent before replacing long-held shares.

## Summary

- Deep in-the-money calls and LEAPS give share-like exposure for a fraction of the capital, with the loss capped at the premium.
- A deep call's time value pays for interest on the strike and a built-in put, less dividends forgone.
- The 90/10 structure caps the loss near the call premium but needs a rise to break even.
- Roll before the final months, watch delta drift and ex-dividend dates.
- Freed-up cash must stay in safe assets, or stock replacement becomes leverage.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Options Industry Council, *LEAPS (Long-Term Equity AnticiPation Securities)*, <https://www.optionseducation.org/optionsoverview/leaps-overview> (accessed 17 December 2026).
2. Cboe Global Markets, *FLEX Options*, <https://www.cboe.com/tradable-products/equity-indices/flex-options/specifications> (accessed 17 December 2026).
3. Cboe Global Markets, *Strategy-based Margin (Cboe Rule 10.3 summary)*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
4. FINRA, *Rule 4210. Margin Requirements*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
