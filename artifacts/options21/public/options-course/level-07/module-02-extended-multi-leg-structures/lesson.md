# Module 2: Extended multi-leg structures

*Level 7: Advanced and specialist structures · Module 2 of 10 · US listed options · about 16 minutes*

Customising standard volatility shapes: strips and straps tilt a straddle, albatrosses widen a condor, skip-strike and time butterflies reshape risk, and big lizards and twisted sisters extend the jade lizard.

**Learning objectives.** By the end of this module you will be able to:

- Construct strips and straps and explain when to tilt a long-volatility bet
- Compare an albatross and a skip-strike butterfly with standard condors and butterflies
- Explain how a time butterfly combines butterfly shape with calendar vega
- Build a big lizard and a twisted sister and verify their zero-risk side

**Watch:** [Extended multi-leg structures (animated explainer, 86 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Why bend a symmetrical structure?

The Level 6 structures — straddles, strangles, butterflies and condors — are mostly symmetrical. Markets rarely are. Equities tend to fall faster than they rise, implied volatility skew makes puts pricier than calls, and your own view may lean bullish or bearish even when your main bet is on volatility.

Extended multi-leg structures start from a familiar building block and **tilt, widen, skip or stagger** its legs [1]. Each adds flexibility at a price: more legs mean wider combined bid-ask spreads and more ways to get filled poorly.

## Strips and straps

A **strip** buys **one ATM call and two ATM puts** at the same strike and expiry. A **strap** buys **two ATM calls and one ATM put**.

- Both are long volatility (+gamma, +vega, −theta) with defined risk equal to the net debit.
- A **strip** earns twice as fast on a sell-off as on a rally — fitting a trader who expects a big move and thinks a crash is more likely than a melt-up.
- A **strap** earns twice as fast on a rally — fitting a bullish catalyst where you still want downside protection.

![Strips and straps: tilting a long straddle](images/m02-strip-strap.png "Both structures have V-shaped payoffs with a 2:1 slope in the favoured direction, at the cost of a larger debit and steeper theta than a straddle.")

## Albatross and skip-strike butterflies

An **albatross** is simply a **wide-body condor**: you buy a far OTM wing, sell an inner strike, leave a wide gap across the middle, sell another inner strike and buy a far wing (for example, SPY 560/570/630/640 calls). Because the profit plateau is so wide, the probability of finishing inside it is high, but the debit is close to the wing width — leaving a small reward for the risk.

A **skip-strike butterfly** (a cousin of the broken-wing butterfly from Level 6) omits one standard strike interval on one side — for example, buying the 95 call, selling two 100 calls, and buying the 110 call (skipping 105). That cuts the debit (or produces a small credit), limits risk on the narrow side, and accepts extra risk on the skipped side.

![Albatross and skip-strike butterfly](images/m02-albatross-skip.png "An albatross trades reward size for a wide profit zone; a skip-strike butterfly lowers cost by accepting larger defined risk on one wing.")

## Time (calendar) butterflies

A **time butterfly** (or calendarized butterfly) sells two near-term ATM options and buys longer-dated wings on either side — for example, selling two 30-day SPY 600 calls and buying one 60-day 580 call and one 60-day 620 call.

Why use two expiries? A standard single-expiry butterfly is slightly short vega near the middle strike. Moving the long wings to a later expiry flips the vega **positive**, while keeping the tent-shaped payoff near 600 at the front expiry [2]. It works best when IV is low or the term structure is flat to inverted.

## Ratio calendars and ratio diagonals

Two more calendar variants appear in Module 4 alongside term structure:

- A **ratio calendar** sells more front-month contracts than it buys in the back month (for example, short 2 front-month calls, long 1 back-month call at the same strike) to collect extra near-term decay — at the cost of uncovered risk on the extra short leg.
- A **ratio diagonal** does the same across different strikes. Because the extra short leg introduces undefined risk, brokers margin it as an uncovered option under Cboe rules [3].

## Big lizard and twisted sister

Level 6 introduced the **jade lizard** (short OTM put + short OTM call spread, with credit > call-spread width so there is no upside risk). Two variants extend the idea:

- **Big lizard:** sell an **ATM straddle** and buy an OTM call. Because the ATM straddle brings in much more premium than an OTM strangle, you can place the protective call further out and still keep the credit above the call-spread width — eliminating upside risk while raising the maximum profit at the centre strike.
- **Twisted sister** (reverse jade lizard): flip the jade lizard bearish by selling a call and selling an OTM put spread. When the credit exceeds the put-spread width, there is **no downside risk**, while upside risk remains unlimited above the short call.

![Big lizard and twisted sister](images/m02-lizards.png "Both structures use a high-IV credit to remove risk on one side entirely while keeping large exposure on the other.")

> **Key point.** Never confuse "no risk on one side" with "low risk". A big lizard still carries full downside risk below the break-even, and a twisted sister carries unlimited upside risk.

> **Warning.** Four-leg structures (albatrosses, iron condors) and three-leg structures (butterflies, lizards) multiply execution cost. If the bid-ask spread is $0.10 per leg, a four-leg trade can easily cost $0.30 to $0.40 in slippage on entry and again on exit. Trade them on liquid underlyings such as SPX, SPY, QQQ or the most active US equities.

## Summary

- **Strips** (1 call, 2 puts) and **straps** (2 calls, 1 put) tilt a long straddle 2:1 in one direction.
- **Albatrosses** widen a condor's body for a higher probability of profit and smaller reward; **skip-strike butterflies** cut cost by adding risk to one wing.
- **Time butterflies** push the long wings to a later expiry to add positive vega.
- **Big lizards** and **twisted sisters** remove risk on one side when total credit exceeds the vertical spread width, while keeping large risk on the other side.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Strip](card-strip.html)
- [Strategy card: Strap](card-strap.html)
- [Strategy card: Albatross (wide condor)](card-albatross.html)
- [Strategy card: Skip-strike butterfly](card-skip-strike-butterfly.html)
- [Strategy card: Time butterfly](card-time-butterfly.html)
- [Strategy card: Big lizard](card-big-lizard.html)
- [Strategy card: Twisted sister](card-twisted-sister.html)

## Sources

1. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
2. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
