# Module 4: Time spreads: calendars and term structure

*Level 6: Volatility and time strategies · Module 4 of 8 · US listed options · about 18 minutes*

Selling a near expiry and buying a later one: why calendars are long vega and short gamma, how front and back month implied volatility drive their price, and the term-structure risk they carry.

**Learning objectives.** By the end of this module you will be able to:

- Build call, put and double calendars and read their profit curve at the front expiry
- Explain why a calendar is long vega, short gamma and long theta
- Use the IV term structure to judge whether a calendar is cheap or expensive
- Identify term-structure, event and early-assignment risks in time spreads

**Watch:** [How a calendar spread earns time (animated explainer, 78 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Two expiries, one strike

A **calendar spread** (also called a **time spread** or **horizontal spread**) sells an option in a near expiry and buys an option with the same strike in a later expiry. A **long calendar** is opened for a debit, because the later option always has more time value [1].

The trade exploits a basic property of time value: it decays roughly in proportion to the square root of time remaining, so an option loses value faster as expiry approaches. The calendar sells the fast-decaying near option and owns the slow-decaying far one [2].

All examples use SPY at **US$600**, 18% implied volatility in both months unless stated, and a 4% rate (Black-Scholes values, illustrative).

| Leg | Expiry | Price |
|---|---|---|
| Sell 600 call | 30 days | 13.34 |
| Buy 600 call | 60 days | 19.44 |
| **Net debit** | | **6.10 (US$610)** |

## Reading the calendar's profit curve

A calendar has no single expiry, so its "expiry" diagram is drawn at the **front expiry**: the short option is worth its intrinsic value and the long option is valued with Black-Scholes, assuming IV is unchanged.

![Long call calendar](images/m04-call-calendar.png "At the front expiry (gold) the calendar peaks at the strike, where the short call expires worthless and the long call keeps the most time value. Far from 600, both options converge and most of the debit is lost.")

- **At 600 at the front expiry**: the short call expires worthless; the long call, now a 30-day option, is worth about 13.34. Profit ≈ 13.34 − 6.10 = **7.24 (about US$724)**.
- **Far from the strike**: deep in or out of the money, both calls have little time value, so the spread is worth little and you lose most of the US$610.
- **Break-evens** at the front expiry are about **583.03 and 621.61**, if implied volatility does not change. They move outward if IV rises and inward if it falls.

![Time decay is faster near expiry](images/m04-decay.png "From 60 to 30 days, the 600 call loses 6.10; from 30 days to expiry it loses all 13.34. The calendar is short the steep part of the curve and long the flat part.")

## The Greek profile: long vega, short gamma, long theta

At entry, the call calendar's position Greeks (per spread, from the strategy card) are approximately:

| Greek | Value | Meaning |
|---|---|---|
| Delta | +1.5 shares | Almost neutral |
| Gamma | −0.38 | Short gamma: large moves hurt |
| Theta | +US$6.03 per day | Time passing helps |
| Vega | +US$27.92 per IV point | A rise in IV helps |

The combination is unusual. Most positive-theta trades, such as short straddles and iron condors, are short vega. The calendar is **long vega and long theta at the same time**, because the long back-month option has more vega than the short front-month option (vega grows with the square root of time), while the short front-month option has more theta [3].

The price for that combination is **short gamma**. A big move in either direction in the first weeks hurts, because both options converge towards intrinsic value or zero.

> **Key point.** A calendar is not a "neutral" trade. It is a bet that the price stays near the strike over the short term and that implied volatility, especially in the back month, holds up or rises.

## Front versus back month IV: the term structure

The **term structure** of implied volatility is the curve of at-the-money IV across expiries. Its shape decides whether a calendar is cheap or expensive [4].

![The implied volatility term structure](images/m04-term-structure.png "In calm markets the curve usually slopes upward. In stress it inverts, with near-dated options most expensive. Scheduled events create bumps in the expiries that contain them.")

- **Normal (upward sloping)**: back-month IV above front-month IV. Calendars look expensive because you buy the higher volatility.
- **Inverted**: front-month IV above back-month IV, typical after a shock. Calendars are cheap because you sell the rich front month. In our example, with the front month at 22% and the back at 18%, the same calendar costs only **3.36** instead of 6.10.
- **Event bumps**: an earnings date or Federal Reserve meeting lifts IV only in the expiries that include it (Module 6).

The VIX itself is built from a 30-day blend of SPX options and is quoted alongside longer-dated measures, so its relationship with the VIX futures curve is a quick read of the index term structure [5].

> **Worked example.** After a sell-off, 30-day SPY IV is 22% and 60-day IV is 18%. You buy the 600 calendar for 3.36. Two weeks later markets calm, front IV falls to 18% and SPY is still near 600. The short call has lost both time value and its extra volatility premium, while the long call has lost little. The term structure has normalised in your favour.

## Term-structure and event risk

Calendars lose when the term structure moves against them:

1. **Back-month IV collapses.** If you buy a calendar whose long leg contains an earnings date, the back month's IV can fall sharply once the event passes, even if the price does not move.
2. **Front-month IV spikes.** A shock lifts near-dated IV most, raising the value of the option you are short.
3. **A large move.** The short-gamma risk: a quick 5% move can wipe out most of the debit regardless of IV.

## Put calendars and double calendars

A **put calendar** works the same way with puts. A calendar struck away from the money is directional: the 590 put calendar (debit 4.03) peaks at about US$714 if SPY drifts to 590 by the front expiry.

A **double calendar** combines a put calendar below and a call calendar above, here at 580 and 620, for a debit of 8.90. It has a wider profit zone and about twice the vega (+US$63 per IV point).

![Double calendar](images/m04-double-calendar.png "Two calendar peaks near 580 and 620 create a broad profit zone between about 574 and 634 at the front expiry, with positive vega throughout.")

## Assignment and margin

If the short front option goes in the money, it can be assigned early, especially a short call just before an SPY ex-distribution date. You do not have to exercise your long option to cover; doing so discards its time value. It is usually better to buy or sell the SPY units, or simply close the spread [6].

Under the Cboe rules, a short option is treated as covered by a long option of the same type that expires at the same time or later, so a long calendar requires only the net debit. The Cboe Margin Manual adds that some brokers do not recognise calendars built from European-style options, treating the short leg as uncovered, and that this matters most for VIX calendars [7].

> **Australian note.** Calendars on SPY or individual stocks involve two expiries and possible early assignment overnight in Perth. Check whether your broker auto-closes expiring short legs and what it does with an unhedged long leg after the front expiry.

## Summary

- A calendar sells a near-dated option and buys the same strike further out; it profits as the short option decays faster than the long.
- Its profit curve is drawn at the front expiry and peaks at the strike; large moves lose most of the debit.
- Calendars are long vega, long theta and short gamma: a rare combination.
- Calendars are cheapest when the front month is rich relative to the back (an inverted term structure) and riskiest when the back month contains an event.
- Early assignment of the short leg is managed by trading the underlying or closing the spread, not by exercising the long option.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Long call calendar](card-call-calendar.html)
- [Strategy card: Long put calendar](card-put-calendar.html)
- [Strategy card: Double calendar](card-double-calendar.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
3. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
4. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
5. Cboe Global Markets, *Cboe Volatility Index (VIX) Methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf> (accessed 17 December 2026).
6. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
7. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
