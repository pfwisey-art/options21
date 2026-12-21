# Module 5: Diagonals and the poor man's covered call

*Level 6: Volatility and time strategies · Module 5 of 8 · US listed options · about 18 minutes*

Calendars with different strikes: the diagonal spread, the poor man's covered call built on a deep in-the-money LEAPS call, its capital efficiency, and the early-assignment risk of the short leg.

**Learning objectives.** By the end of this module you will be able to:

- Construct call and put diagonals and the double diagonal
- Compare the capital and risk of a poor man's covered call with a stock covered call
- Choose the long LEAPS strike by delta and the short strike by the expected move
- Manage early assignment of the short leg without destroying the long option's time value

**Watch:** [Diagonals and the poor man's covered call (animated explainer, 80 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## A calendar with two strikes

A **diagonal spread** buys an option in a later expiry and sells an option of the same type in a nearer expiry at a **different strike**. It combines a calendar (two expiries) with a vertical spread (two strikes), so it is a time trade with a directional tilt [1].

The usual construction is a **long diagonal**: the long option is further out in time and closer to (or in) the money; the short option is nearer in time and further out of the money. The short option pays for part of the long option, and the strike gap gives you room to profit if the price moves your way.

Examples use SPY at **US$600**, 18% IV and a 4% rate (Black-Scholes, illustrative).

| Leg | Expiry | Strike | Price |
|---|---|---|---|
| Buy call | 60 days | 590 | 25.07 |
| Sell call | 30 days | 610 | 8.84 |
| **Net debit** | | | **16.23 (US$1,623)** |

![Long call diagonal](images/m05-diagonal.png "At the front expiry the diagonal peaks near the short 610 strike. Unlike a calendar, its profit zone is skewed to the upside because the long call is in the money.")

At entry the diagonal has a delta of about **+23 shares**, positive theta (about US$5 per day) and positive vega (about US$24 per IV point). Its break-even at the front expiry is about **595.45** if IV is unchanged, and the modelled maximum profit is about **US$1,004** near 610.

> **Key point.** A diagonal is a calendar that also has a view on direction. Choose the short strike at the price you expect by the front expiry, and the long strike for the delta you want to carry.

## The poor man's covered call

The **poor man's covered call (PMCC)** is a long call diagonal taken to its extreme: the long leg is a deep in-the-money **LEAPS** call, a long-term option with up to about three years to expiry [2], used as a substitute for 100 shares. You then sell shorter-dated calls against it, just as a covered call writer would.

| | Covered call | Poor man's covered call |
|---|---|---|
| Long leg | 100 SPY units at 600 (US$60,000) | 1-year SPY 500 call at 124.63 (US$12,463), delta about 0.91 |
| Short leg | 30-day 630 call at 3.29 | 30-day 630 call at 3.29 |
| Capital | US$59,671 | US$12,134 |
| Maximum loss | US$59,671 if SPY went to zero | US$12,134 (the debit) |
| Receives SPY distributions | Yes | No |

![Poor man's covered call versus covered call](images/m05-pmcc-vs-cc.png "Near the money the two positions move together because the LEAPS delta is about 0.91. Far below, the PMCC's loss stops at the debit while the covered call keeps losing.")

The PMCC appeals because of **capital efficiency**: about a fifth of the capital for a similar payoff around the current price.

![Capital efficiency cuts both ways](images/m05-capital.png "Measured on capital, the PMCC's returns are magnified in both directions. A 10% fall costs the covered call about 9.5% of capital but the PMCC far more.")

> **Worked example.** At the front expiry SPY is at 630. The covered call gains 30 on the units plus 3.29 premium: US$3,329, or 5.6% on US$59,671. The PMCC's short call expires at the money, worthless; the 500 call, now with 335 days left, is worth about 150.5, a gain of about US$2,585; adding the US$329 premium, the PMCC makes about US$2,914, or 24% on US$12,134. The PMCC makes less in dollars because its long call has delta below 1 and is losing time value, but far more on capital.

### How the PMCC differs from stock

- **Time decay on the long leg.** The LEAPS has extrinsic value (here 124.63 − (600 − 500 discounted at 4% for a year) ≈ 5.0 points of time value). That decays, slowly at first. Buying deep in the money keeps this cost small.
- **Vega.** The long call has more vega than the short call, so the PMCC gains if IV rises and loses if it falls.
- **No distributions** and no voting rights.
- **Delta drift.** If SPY falls sharply, the LEAPS delta falls too, so the position becomes less stock-like just when you might want protection to stop.

**Choosing strikes.** A common approach is a long call delta of 0.80 to 0.90 with 6 to 12 months or more to expiry, and a short call near 0.20 to 0.30 delta, at or beyond the one-month expected move. Check that the long call's extrinsic value is small relative to the monthly premium you expect to collect, or the structure has little edge.

## Early assignment of the short leg

The main operational risk in any diagonal is early assignment of the short option. A short in-the-money call is most likely to be assigned the day before an ex-dividend date, when its remaining time value is less than the dividend. Research on US equity options found that many holders fail to exercise when they should before ex-dates, which shows how this mechanism transfers value between holders and writers [3].

If your short call is assigned:

1. You are now **short 100 shares** (SPY units) and still long the LEAPS call.
2. **Do not automatically exercise the LEAPS** to deliver. Exercise captures only intrinsic value and throws away its remaining time value.
3. Instead, **buy 100 units** to close the short stock and keep the LEAPS, or **sell the LEAPS** and buy the units. Compare the two using live prices.

> **Warning.** If you are assigned on a short call and do nothing, your broker will hold a short stock position, which may incur borrow fees, dividend liabilities and margin calls. US assignments are notified overnight in Australia, so check your account each morning during the last weeks of a short call's life.

## The double diagonal

A **double diagonal** places a put diagonal below the market and a call diagonal above it: buy a 60-day 570 put and 630 call, sell a 30-day 580 put and 620 call, for a debit of **3.25**.

![Double diagonal](images/m05-double-diagonal.png "A range trade with two profit peaks near the short strikes and positive vega: a long-volatility cousin of the iron condor.")

It behaves like an iron condor during the front month, collecting time decay inside the range, but it is long vega rather than short vega, because the long options are in the later expiry. Each month the short strangle can be rolled forward to collect another month of decay while the long wings remain.

## Margin

Under the Cboe rules, a short call is covered by a long call on the same underlying that expires at the same time or later; if the long call's strike is higher than the short call's, the difference in strikes must also be deposited [4]. For a long diagonal with the long strike below the short strike, the requirement is the net debit. LEAPS with more than nine months to run can be purchased on margin at 75% of cost under the Cboe rules, though spread treatment often requires payment in full [5].

> **Australian note.** For an Australian investor who wants US equity exposure but holds most capital in AUD, the PMCC ties up less USD. The leverage is real, though: a 20% fall in SPY could cost most of the debit. Tax treatment of options versus shares differs; see the US regulatory, tax and practical module and a registered tax agent.

## Summary

- A diagonal buys a later-dated option and sells a nearer-dated one at a different strike: a directional calendar.
- The poor man's covered call replaces 100 shares with a deep in-the-money LEAPS call (delta 0.80 to 0.90) and sells monthly calls against it.
- The PMCC needs about a fifth of the capital of a covered call and caps the loss at the debit, but carries time decay and vega on the long leg and receives no distributions.
- Early assignment of the short leg is handled by buying the shares or selling the long option, not by exercising the long option.
- The double diagonal is a long-vega range trade that collects front-month decay.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Long call diagonal](card-call-diagonal.html)
- [Strategy card: Poor man's covered call](card-poor-mans-covered-call.html)
- [Strategy card: Double diagonal](card-double-diagonal.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
2. Cboe Global Markets, *LEAPS Options*, <https://www.cboe.com/tradable_products/equity_indices/leaps_options/> (accessed 17 December 2026).
3. Veronika Pool, Hans Stoll and Robert Whaley, Journal of Financial Markets 11(1), *Failure to Exercise Call Options: An Anomaly and a Trading Game (2008)*, <https://doi.org/10.1016/j.finmar.2007.09.001> (accessed 17 December 2026).
4. Cboe Global Markets, *Strategy-based Margin*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
5. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
