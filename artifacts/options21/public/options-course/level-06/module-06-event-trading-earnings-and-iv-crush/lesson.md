# Module 6: Event trading: earnings, macro events and IV crush

*Level 6: Volatility and time strategies · Module 6 of 8 · US listed options · about 18 minutes*

How options price scheduled events: extracting the earnings-implied move from the term structure, why implied volatility collapses after the announcement, and how long and short volatility structures behave through an event.

**Learning objectives.** By the end of this module you will be able to:

- Estimate the expected move for an event from the at-the-money straddle
- Separate the event's implied move from normal daily volatility using two expiries
- Explain IV crush and calculate its effect on a long straddle
- Choose between long and short volatility structures for an earnings or macro event

**Watch:** [Earnings, the expected move and IV crush (animated explainer, 76 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Volatility you can see coming

Most volatility arrives unannounced. Scheduled events are different: company **earnings**, US inflation (CPI) releases, employment reports and **Federal Open Market Committee (FOMC)** decisions all have known dates. Option prices build the expected reaction in ahead of time, so event trading is about one question: **will the move be bigger or smaller than the one already priced?** [1]

Research on US equity options shows that implied volatility rises into earnings announcements and falls sharply afterwards, and that option prices embed a distinct jump for the announcement on top of normal volatility [2].

## Reading the expected move

The simplest estimate is the at-the-money straddle in the first expiry after the event. Using a hypothetical stock XYZ at **US$100** that reports after the close, with a weekly expiry seven days away priced at **60% implied volatility** (Black-Scholes, illustrative):

| | Value |
|---|---|
| 100 call (7 days, IV 60%) | 3.35 |
| 100 put (7 days, IV 60%) | 3.27 |
| **Straddle** | **6.62 (US$662)** |
| Expected move | about ±6.6% (break-evens 93.38 and 106.62 at expiry) |

Many platforms quote this directly as the "expected move". It is the market's estimate of the average absolute move, including the normal day-to-day volatility over the week.

> **Try it.** The [expected move and IV crush calculator](../tools/expected-move-calculator.html) turns any price, IV and days to expiry into the straddle, the expected move and the value after an IV collapse.

## Isolating the event: the term-structure kink

An expiry that contains an event carries extra variance. If you know the stock's normal volatility, you can separate the event's share. Variance (volatility squared times time) adds up:

**Total variance = normal variance on the ordinary days + event variance**

For XYZ, 0.60² × 7/365 = 0.00690 of total variance. If normal volatility is 25% on the six ordinary days, that accounts for 0.25² × 6/365 = 0.00103. The event therefore carries 0.00588 of variance, a **one-standard-deviation event move of √0.00588 ≈ 7.7%**, or an expected absolute move of about 0.8 × 7.7 ≈ 6.1% [3].

![An event lifts the near expiries most](images/m06-event-term.png "The same 7.7% event is spread over more days in longer expiries, so its effect on implied volatility fades with time. The kink in the curve is the event's fingerprint.")

This is why near-dated IV can look extreme before earnings (60% here) while later expiries look calm. Comparing two expiries that both contain the event, or one before and one after it, lets you back out the event move even when you do not know the normal volatility. Level 7 develops this into forward-volatility trades.

## IV crush

Once the announcement is out, the uncertainty it represented is gone. Implied volatility collapses back towards normal levels, usually at the next open. This is **IV crush**.

![IV crush](images/m06-crush.png "If XYZ opens unchanged, the straddle bought for 6.62 is worth only 2.56 once IV falls from 60% to 25%: a loss of US$406 with no price move at all.")

The table shows the long straddle's P&L the morning after for different overnight moves, with IV back at 25% and six days left:

| XYZ move | Straddle value | P&L per contract |
|---|---|---|
| None | 2.56 | −US$406 |
| US$3 | 3.67 | −US$295 |
| US$5 | 5.24 | −US$138 |
| US$8 | 8.08 | +US$146 |
| US$10 | 10.07 | +US$345 |

The straddle buyer needs a move of more than about US$6.40, roughly the implied move, just to break even the next morning. Buying options before an event means paying for the event in full.

> **Warning.** "The stock always moves a lot on earnings" is not an edge. The market knows that too and prices it. You need evidence that this event will be larger than what the straddle is charging.

## Short volatility through an event

The seller collects the inflated premium and benefits from the crush. A defined-risk way to do it is an iron condor with short strikes beyond the expected move. Here, selling the 92 put and 108 call and buying the 87 put and 113 call collects **1.06 (US$106)**.

![Through the event: long versus short volatility](images/m06-event-pnl.png "The iron condor (teal) keeps most of its credit on small and moderate moves, while the long straddle (gold) loses unless XYZ moves beyond roughly the implied move.")

The morning after, the condor is worth about +US$105 if XYZ is unchanged and +US$70 after a US$5 move, but −US$119 after a US$10 move and −US$332 after US$15. The risk is the surprise: a move several times the implied move, which happens occasionally on profit warnings, takeovers or guidance shocks.

> **Key point.** Event trades are bets on realised versus implied movement compressed into one night. Long volatility wins if the move exceeds the implied move; short volatility wins if it falls short. Dubinsky and co-authors find that, on average, the earnings jump risk is priced, so neither side has a free lunch [2].

## Macro events and index options

The same logic applies to index options around CPI and FOMC releases. Cboe lists SPX options with expiries on every trading day of the week, so you can buy or sell an expiry that contains exactly one macro event [4]. A one-day SPX straddle on a CPI morning is a direct quote of the expected index move for that release. Short-dated index options are covered in Level 7.

## An event-trading process

![Event-trading checklist](images/m06-checklist.png "Five steps: find the implied move, compare it with history, choose the structure, define the risk and exit after the event.")

1. **Find the implied move** from the first expiry after the event.
2. **Compare it with history**: the stock's past announcement moves (many data services list them). If the implied move is well above the typical past move, premium may be rich; if below, cheap.
3. **Choose the structure.** Cheap premium: long straddle, strangle or a calendar that sells the event expiry against a later one only if you expect the move to be large. Rich premium: iron condor or iron butterfly with defined risk.
4. **Define the risk** and size so that a surprise move costs no more than you planned.
5. **Exit after the event.** Most of the volatility edge is realised at the open; holding on turns an event trade into a directional one.

> **Australian note.** US companies usually report before the open (around 7:00 am to 9:30 am ET) or after the close (4:00 pm ET). In December, after-the-close results arrive at about 5:00 am AWST and the reaction trades from 10:30 pm AWST that evening. You must have orders and risk limits in place before you go to bed.

## Summary

- Options price scheduled events in advance; the first post-event at-the-money straddle is the market's expected move.
- Total variance equals normal variance plus event variance, so two expiries let you isolate the event's implied move.
- IV crush after the event can make a long straddle lose money even on a sizeable move.
- Short-volatility structures benefit from the crush but carry surprise risk; define it with wings.
- The edge comes only from judging the move better than the market; on average the event is priced fairly.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Expected move and IV crush calculator](../tools/expected-move-calculator.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Andrew Dubinsky, Michael Johannes, Andreas Kaeck and Norman Seeger, The Review of Financial Studies 32(2), *Option Pricing of Earnings Announcement Risks (2019)*, <https://doi.org/10.1093/rfs/hhy060> (accessed 17 December 2026).
3. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
4. Cboe Global Markets, *Cboe to Add Tuesday and Thursday Expirations for SPX Weeklys Options (13 April 2022)*, <https://ir.cboe.com/news/news-details/2022/Cboe-to-Add-Tuesday-and-Thursday-Expirations-for-SPX-Weeklys-Options-04-13-2022/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
