# Module 1: Buying calls and puts

*Level 4: Single-leg and stock-plus-option strategies · Module 1 of 7 · US listed options · about 25 minutes*

Strike and expiry selection for long calls and puts, the trade-off between leverage and probability, and when to close before expiry rather than hold.

**Learning objectives.** By the end of this module you will be able to:

- Choose a strike and expiry for a long call or put to match a view
- Compare leverage with the probability of profit across strikes
- Calculate break-even, maximum loss and return on premium
- Decide when to close a long option before expiry

**Watch:** [Strike, expiry and timing (animated explainer, 78 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)

**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)

## The trade-off you are buying

Buying an option is the simplest way to take a position with a known maximum loss. The holder of a call has the right to buy 100 shares at the strike price until expiry; the holder of a put has the right to sell. Either way the most you can lose is the **premium** you paid [1][2]. The OCC's *Characteristics and Risks of Standardized Options* is blunt about the other side of that bargain: an option is a wasting asset, and a buyer who neither sells nor exercises before expiry loses the entire investment [3].

So a long option is a bet on three things at once:

- **Direction**: the stock must move the right way.
- **Size**: it must move far enough to cover the premium.
- **Timing**: it must do so before expiry, ideally well before.

The rest of this module is about choosing the strike and expiry so that those three requirements match your view.

## Choosing the strike

All examples in this module use the hypothetical stock XYZ at **US$100**, 45 days to expiry, implied volatility (**IV**) of 30% and a 4% interest rate. The prices below are Black-Scholes values, so they are internally consistent but illustrative, not market data. Suppose your target is US$115 at expiry.

| Option | Premium (per contract) | Delta | Chance of finishing in the money* | Break-even | P&L at target | Return on premium |
|---|---|---|---|---|---|---|
| 95 call | 7.39 (US$739) | 0.72 | 68% | 102.39 | US$1,261 | +171% |
| 100 call | 4.44 (US$444) | 0.54 | 50% | 104.44 | US$1,056 | +238% |
| 105 call | 2.42 (US$242) | 0.36 | 32% | 107.42 | US$758 | +313% |
| 110 call | 1.19 (US$119) | 0.21 | 18% | 111.19 | US$381 | +320% |

*The chance of finishing in the money is the risk-neutral probability from the model (N(d2)), a reasonable first guide but not a forecast.

![Four long calls compared](images/m01-strike-choice.png "Expiry P&L of four calls on XYZ. The in-the-money 95 call has the smallest loss zone above US$95 but costs the most; the 110 call is cheap but loses everything unless XYZ rallies more than 10%.")

Three patterns show up in every option chain:

1. **Lower strikes cost more but need less.** The 95 call costs 7.39 (it already has US$5 of intrinsic value) and starts making money at expiry above 95 plus the premium.
2. **Higher strikes are cheaper but need a bigger move.** The 110 call costs only 1.19, but XYZ must rise more than 10% just to reach the strike.
3. **Delta approximates the odds.** The 105 call has a delta of about 0.36 and roughly a 32% chance of finishing in the money. Traders often use delta as a quick proxy for probability.

> **Key point.** A cheap option is cheap because it is unlikely to pay. Leverage and probability are two ends of the same see-saw: you cannot have both.

## Leverage versus probability

**Leverage** here means the percentage return on the premium for a given move in the stock. If XYZ reaches the target, the out-of-the-money calls earn the highest percentage returns. If XYZ only drifts up a few dollars, the in-the-money call is the one that still makes money.

![Leverage versus probability](images/m01-leverage-probability.png "As the strike rises, the cost per contract falls, but so does the chance of finishing in the money: about 68% for the 95 call against 18% for the 110 call.")

A practical way to choose: decide where you think the stock will be and by when, then compare each strike's P&L at that price, not its best case. Many experienced buyers settle on calls with a delta between about 0.50 and 0.70 for directional trades, accepting a higher cost in return for a better chance of being paid. That is a convention, not a rule.

The same logic applies to puts. With a downside target of US$85:

| Option | Premium (per contract) | Delta | Chance of finishing in the money* | Break-even | P&L at target | Return on premium |
|---|---|---|---|---|---|---|
| 105 put | 6.90 (US$690) | -0.64 | 68% | 98.10 | US$1,310 | +190% |
| 100 put | 3.95 (US$395) | -0.46 | 50% | 96.05 | US$1,105 | +280% |
| 95 put | 1.92 (US$192) | -0.28 | 32% | 93.08 | US$808 | +421% |
| 90 put | 0.76 (US$76) | -0.14 | 16% | 89.24 | US$424 | +558% |

![Long put](images/m01-long-put.png "Long 95 put bought for 1.92. The dashed curves show its Black-Scholes value today and halfway to expiry; the gold line is the P&L at expiry. Maximum profit is reached if XYZ falls to zero.")

## Choosing the expiry

More time costs more in dollars but less per day. The XYZ 100 call costs 3.59 with 30 days left, 5.17 with 60 days and 7.48 with 120 days: that is about US$0.120, US$0.086 and US$0.062 per share per day of time bought. Time value decays fastest in the final weeks, so short-dated options give the stock the least time to work and suffer the steepest decay [1].

> **Worked example.** You expect XYZ to rally after an earnings report in three weeks. A 30-day option leaves only nine days after the event, so a slow reaction could still cost you. A 60-day option costs more but gives the trade room. A rule of thumb used by many traders is to buy at least twice the time you think the move needs.

Implied volatility also matters. Before a known event such as earnings, IV is usually elevated, and it often falls sharply after the announcement. A buyer can be right on direction and still lose if the fall in IV outweighs the move. Level 2 covers implied volatility, and Level 6 covers trading earnings events.

## When to close before expiry

The OIC notes that most call buyers plan to resell the option rather than exercise it, and that timing is everything because all the value has to be realised before expiry [1]. Selling the option rather than exercising it also captures any remaining time value.

![Time decay with the stock unchanged](images/m01-time-decay.png "If XYZ stays at US$100, the 105 call bought for 2.42 is worth about 1.15 with 21 days left (down 52%) and 0.14 with five days left (down 94%).")

Write three exit rules before you buy:

- **Profit target.** For example, close at a 50% or 100% gain on premium, or when the stock reaches your target.
- **Thesis stop.** Close if the stock breaks the level that proves your view wrong. Do not use the option's price alone; a 50% fall in premium can happen on a quiet week.
- **Time stop.** Review the trade when about 21 days remain. If the move has not started, closing usually recovers more than holding into the steepest decay.

> **Warning.** If an equity option finishes at least US$0.01 in the money, OCC exercises it automatically unless you instruct otherwise. One in-the-money 105 call becomes a purchase of 100 shares, or US$10,500, settled the next business day. Close the position before the final bell if you cannot fund the shares (Level 1, Module 7).

> **Australian note.** US regular trading closes at 4:00 pm ET, which is 5:00 am AWST the next morning while the US is on standard time (November to March) and 4:00 am AWST during US daylight time. Expiry-day decisions therefore fall in the Perth early morning; set alerts or place closing orders the evening before.

## Position sizing for buyers

Because the premium can go to zero, size each long option position so that losing all of it is acceptable. Many traders cap the premium at risk on any one idea at 1% to 2% of their account. A US$20,000 account risking 1.5% per idea could buy two of the 105 calls at US$242 each, not twenty. Level 9 covers sizing in depth.

> **Try it.** Load the long call into the [payoff diagram builder](../../tools/payoff-builder.html) and change the strike and premium to see how break-even and maximum loss move.

The strategy cards for this module apply the same analysis to real US underlyings: a [long AAPL call](card-long-call.html) and a [long QQQ put](card-long-put.html).

## Summary

- A long call or put risks only the premium, but needs the right direction, size and timing [3].
- Lower strikes cost more and need a smaller move; higher strikes are cheap because they rarely pay.
- Buy enough time: dollars per day fall as expiry lengthens, and decay is steepest in the last weeks.
- Set a profit target, a thesis stop and a time stop before you enter, and close rather than exercise in most cases.
- Size so that losing the whole premium is acceptable.

## Resources

- [Strategy card: Long call](card-long-call.html)
- [Strategy card: Long put](card-long-put.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Payoff diagram builder](../../tools/payoff-builder.html)
- [Option chain explorer](../../tools/option-chain-explorer.html)

## Sources

1. Options Industry Council, *Long Call*, <https://www.optionseducation.org/strategies/all-strategies/long-call> (accessed 17 December 2026).
2. Options Industry Council, *Long Put*, <https://www.optionseducation.org/strategies/all-strategies/long-put> (accessed 17 December 2026).
3. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
