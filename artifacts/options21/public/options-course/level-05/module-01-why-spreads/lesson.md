# Module 1: Why spreads

*Level 5: Vertical and directional spreads · Module 1 of 8 · US listed options · about 20 minutes*

Why traders combine a bought option with a sold one: defined risk, a lower cost, smaller vega and theta, and the price you pay for all of it, a capped profit.

**Learning objectives.** By the end of this module you will be able to:

- Explain how selling a further out-of-the-money option changes a long option's cost, break-even and maximum profit
- Compare the Greeks of a single option with those of a vertical spread
- Identify the price above which a long call beats a bull call spread
- Map the fourteen Level 5 strategies to the market views they express

**Watch:** [From a long call to a spread (animated explainer, 71 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## One expiry, two strikes

A **spread** is a position that combines options on the same underlying so that one leg pays for, or protects, another. Level 5 is about spreads built from strikes in **one expiry**: the vertical spreads and their directional relatives. A **vertical spread** buys one option and sells another of the same type (both calls or both puts) and the same expiry, at a different strike. The name comes from old exchange price boards, where strikes were listed vertically down the page.

The Options Industry Council (OIC) describes the bull call spread as buying one call and selling another at a higher strike "to help pay the cost", which is the whole idea in one sentence [1]. Everything in this level is a variation on that trade-off: give up something you think is unlikely, in exchange for something you value more.

## A worked comparison: long call versus bull call spread

All of Level 5's teaching examples use the hypothetical stock XYZ at **US$100**, 45 days to expiry, a 4% interest rate, no dividends, and an implied volatility of 25% at the money that rises for lower strikes and falls for higher strikes (a **volatility skew**, covered in Module 5). Prices are Black-Scholes values from that curve: illustrative, not market data.

You are moderately bullish: you think XYZ could reach about US$110 in six weeks.

| | Long 100 call | Bull call spread 100/110 |
|---|---|---|
| Construction | Buy 100 call at 3.74 | Buy 100 call at 3.74, sell 110 call at 0.52 |
| Net cost per contract | US$374 | US$322 |
| Break-even at expiry | US$103.74 | US$103.22 |
| Maximum loss | US$374 | US$322 |
| Maximum profit | Unlimited | US$678 (width 10.00 − debit 3.22, × 100) |
| Profit if XYZ is US$110 at expiry | US$626 | US$678 |

![Long call versus bull call spread](images/m01-call-vs-spread.png "The spread (gold) costs less, breaks even sooner and makes more than the call (teal dashed) everywhere below US$110.52. Above that price the call keeps rising while the spread's profit is capped at US$678.")

The spread wins everywhere below **US$110.52**, the price at which the call's profit (S − 103.74) catches the spread's maximum of 6.78 per share. That is the core trade-off of every vertical: you sell the part of the distribution you do not expect to reach, and in return the position is cheaper and breaks even sooner. If your target is US$110, you are paying for upside beyond your target when you buy the call alone.

> **Key point.** A debit spread's maximum loss is the debit paid; its maximum profit is the strike width minus the debit. The OIC gives the same formulas for the bull call spread: maximum gain = high strike − low strike − net premium paid, maximum loss = net premium paid [1].

## Defined risk, in dollars and in margin

**Defined risk** means the worst case is known when you enter. For a debit spread it is simply what you paid. For a credit spread (Module 2) it is the strike width less the credit received. Compare that with an uncovered short option, where the loss can run far beyond the premium; the OCC's disclosure document warns that writers of uncovered calls face unlimited risk [2].

Defined risk also shows up in the margin rules. Under the strategy-based rules in the Cboe Margin Manual, a spread is margined with a **maximum potential loss computation**: the long leg must be paid for in full, and the requirement is the most the combined position can lose at expiry, provided the long leg expires with or after the short leg [3]. For the 100/110 bull call spread that means paying the US$374 for the long call, applying the US$52 received for the short call, and putting up nothing further: US$322 in total, exactly the maximum loss. Brokers may set higher house requirements, and some only give spread treatment when both legs share an expiry [3].

> **Australian note.** If you trade US options through a US broker from Australia, you will be asked for an options approval level. Spreads normally need a higher level than buying calls and puts, but a lower level than uncovered writing, because the risk is defined. Brokers must approve the account and deliver the OCC's disclosure document before you trade options [4].

## The spread shrinks every Greek

Selling the 110 call offsets part of each Greek of the long 100 call. The figures below are position Greeks for one contract at entry, from the same Black-Scholes model.

| Greek (one contract) | Long 100 call | Bull call spread 100/110 |
|---|---|---|
| Delta (share equivalent) | +54.0 | +40.5 |
| Gamma (delta change per US$1) | +4.52 | +1.78 |
| Theta (US$ per calendar day) | −4.42 | −2.38 |
| Vega (US$ per 1 IV point) | +13.94 | +6.34 |

![Greeks of a call and a spread](images/m01-greeks-compare.png "Every Greek is smaller for the spread. Vega falls by more than half and theta by almost half, while delta keeps three quarters of its size, so the spread is mostly a bet on direction.")

The useful result is the ratio. The spread keeps about **75% of the call's delta** but only about **45% of its vega** and **54% of its theta**. Per dollar of directional exposure, you are paying much less for time and volatility. The OIC makes the same qualitative point: time decay hurts a bull call spread "though not as much as it does a plain long call position", and the volatility impact is slight [1].

## Why that matters: volatility and time

Two things erode a long option even when you are right on direction: **time decay** and a **fall in implied volatility**, for example after an earnings announcement. The spread reduces both.

![Effect of a volatility drop](images/m01-iv-drop.png "If implied volatility falls 10 points the day after entry, the call loses US$139 at an unchanged price of US$100 while the spread loses US$90. The dotted lines show the post-drop P&L across prices.")

With XYZ unchanged at US$100:

- If implied volatility falls **10 points** straight after entry, the call loses about **US$139** and the spread about **US$90**.
- After **14 days** with no change in price or volatility, the call has lost about **US$67** and the spread about **US$40**.

> **Worked example.** Expected move versus target. Suppose your analysis says XYZ will drift to US$108 over six weeks. At US$108 at expiry the call makes 108 − 103.74 = 4.26 per share (US$426), and the spread makes 108 − 103.22 = 4.78 per share (US$478). Being right on a moderate target pays more with the spread, and being wrong costs US$52 less.

## The price of all this: a capped profit

The short call is an obligation. If XYZ rallies to US$130, the long call alone would make US$2,626 but the spread still makes only US$678. That cap is permanent: it does not matter how far the stock runs. A spread is the right tool when you have a **target**; a long option is the right tool when the size of the move matters more than its likelihood.

There are other costs to keep in mind:

- **Two bid-ask spreads.** Each leg has its own bid and ask, so trading a spread can cost more in slippage than one option. Module 8 shows how complex orders, priced as one net amount, reduce this [5].
- **Assignment risk on the short leg.** The short call is American-style on US stocks and ETFs, so it can be assigned early, most often just before an ex-dividend date [6]. Module 8 covers what happens and why the long leg still protects you.
- **Expiry risk.** The OIC notes that holding a spread into expiry adds risk, especially if the stock is close to the short strike [1].

## The Level 5 family

Once you see a spread as "buy what you believe, sell what you don't", the rest of the level follows.

![The Level 5 spread family](images/m01-family.png "Fourteen strategies in three groups: the four verticals; ratios, backspreads, ladders and broken-wing butterflies, which unbalance the legs; and risk reversals, seagulls and fences, which use the volatility skew to fund a directional view.")

- **Modules 2 to 5** cover the four verticals: why a debit spread and a credit spread at the same strikes are nearly the same position, how to choose strikes and width using probability and expected value, how a spread behaves through time, and how the volatility skew changes the pricing.
- **Module 6** unbalances the legs: 1x2 ratio spreads, backspreads, ladders and broken-wing butterflies.
- **Module 7** uses the skew to fund a directional view: risk reversals, seagulls and fences.
- **Module 8** covers execution: complex orders, legging risk and early assignment of the short leg.

> **Try it.** Open the Multi-leg P&L simulator, load a 100 call, then add a short 110 call. Watch the T+0 curve flatten and the Greeks shrink.

## Summary

- A vertical spread buys one option and sells another of the same type and expiry at a different strike; the sold option pays for part of the bought one [1].
- For a debit spread, maximum loss is the debit and maximum profit is the width minus the debit; in the example the 100/110 bull call spread risks US$322 to make US$678.
- The spread keeps most of the delta but roughly halves theta and vega, so time decay and a drop in implied volatility hurt far less.
- The cost is a capped profit: above US$110.52 the plain call would have done better, so spreads suit a price target, not a moonshot.
- Strategy-based margin for a spread is its maximum potential loss, with the long leg paid in full, provided the long leg expires with or after the short [3].

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html)

## Sources

1. Options Industry Council, *Bull Call Spread (Debit Call Spread)*, <https://www.optionseducation.org/strategies/all-strategies/bull-call-spread-debit-call-spread> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
3. Cboe Global Markets, *Margin Manual (strategy-based margin requirements, including spread maximum potential loss computation)*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
4. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).
5. Cboe Global Markets, *Cboe Titanium US Options Complex Book Process (technical specification)*, <https://www.cboe.com/document/tech-spec/document/technical-specifications/cboe-titanium-u.s.-options-complex-book-process> (accessed 17 December 2026).
6. Options Industry Council, *Options Assignment (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
