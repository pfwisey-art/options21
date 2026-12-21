# Module 4: Term structure trades

*Level 7: Advanced and specialist structures · Module 4 of 10 · US listed options · about 15 minutes*

Implied volatility varies across expiries as well as strikes. Calendars, diagonals, ratio time spreads and forward-volatility calculations let you trade the slope of the curve and isolate event kinks.

**Learning objectives.** By the end of this module you will be able to:

- Read normal (contango), flat and inverted implied-volatility term structures
- Calculate the forward implied volatility between two expiries from their total variances
- Isolate an event kink in the term structure before earnings or FOMC announcements
- Construct ratio calendars and ratio diagonals and recognise their uncovered risk

**Watch:** [Term structure and forward volatility (animated explainer, 84 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## The implied volatility term structure

Options on the same underlying at different expiries rarely share the same implied volatility. Plotting ATM implied volatility against days to expiry gives the **term structure** [1]:

- **Normal (upward sloping / contango):** short-dated IV sits below long-dated IV. This is the usual state in calm markets because uncertainty accumulates and mean-reverts toward a higher long-run average.
- **Inverted (downward sloping / backwardation):** near-term IV spikes above long-term IV during panics or market sell-offs, when traders bid aggressively for immediate protection.
- **Event kink:** a single expiry containing earnings, an FOMC rate decision or a CPI release juts above its neighbours.

![Three shapes of the implied volatility term structure](images/m04-term-curves.png "Term-structure slope tells you whether near-term volatility is cheap or rich relative to longer expiries.")

## Forward volatility: the hidden price inside a calendar

Because independent return variances add linearly over time, the total variance to a later expiry T2 equals the variance to an earlier expiry T1 plus the **forward variance** between T1 and T2:

**σ2² · T2 = σ1² · T1 + σ_fwd² · (T2 − T1)**

Solving for the **forward implied volatility** σ_fwd:

**σ_fwd = √[ (σ2² · T2 − σ1² · T1) / (T2 − T1) ]**

> **Worked example.** Suppose 30-day SPY IV is **20%** and 60-day SPY IV is **22%**. Because volatility is squared inside variance, the implied forward volatility for days 30 to 60 is √[(0.22² × 60 − 0.20² × 30) / 30] = **23.83%** — nearly four full points above the 30-day IV, even though the 60-day quote is only two points higher.

![Forward volatility amplifies small term-structure slopes](images/m04-forward-vol.png "A modest upward slope in the term structure implies a much higher forward volatility for the second window — which is what a calendar buyer is paying for.")

When you buy a 30/60-day calendar spread, you are effectively **buying forward volatility** between day 30 and day 60 [2].

- If the curve is **inverted** (30-day IV 26%, 60-day IV 22%), forward volatility drops to √[(0.22² × 60 − 0.26² × 30)/30] = **17.1%**. The calendar buys the second month at a steep discount.
- If the curve is **steeply upward sloping**, forward volatility is expensive, and a long calendar overpays for the back month.

## Event kinks: isolating the earnings or macro move

When a scheduled event falls inside expiry T1 (say 7 days), its variance splits into normal daily variance plus a one-day jump variance:

**σ1² · T1 = σ_event² + σ_normal² · (T1 − 1/365)**

You can estimate σ_normal from the **forward volatility** between T1 and the next clean expiry T2. Subtracting that clean background variance from T1 isolates the exact one-standard-deviation move priced for the event — the same variance-extraction method used in Level 6 Module 6 and in institutional earnings models [3].

## Ratio calendars and ratio diagonals

Standard 1×1 calendars and diagonals have defined risk equal to their net debit. Some advanced traders tilt the ratio to **2×1** (short two front-month options, long one back-month option):

- **Ratio calendar:** sell 2 front-month ATM calls, buy 1 back-month ATM call. Can often be opened for a net credit when front-month IV is elevated.
- **Ratio diagonal:** sell 2 front-month OTM calls, buy 1 back-month ATM call. Cuts the debit of a bullish diagonal and peaks at the short strike.

![Ratio calendar and ratio diagonal at front expiry](images/m04-event-kink.png "Adding a second short front-month call lowers cost or creates a credit, but introduces unlimited upside risk above the upper break-even.")

> **Warning.** Under Cboe margin rules, the extra short call in a 2×1 ratio calendar or diagonal is **uncovered** and requires full naked option margin [4]. Furthermore, Cboe notes that firms may not recognise calendar offsets at all on European-style options — especially VIX calendars — because the two legs settle on different underlying futures.

## Summary

- Term structures are normal (calm), inverted (stressed) or kinked (event-driven).
- Forward implied volatility = √[(σ2²T2 − σ1²T1) / (T2 − T1)]. Small slopes in spot IV translate into larger shifts in forward volatility.
- Long calendars buy forward volatility; inverted curves make them cheap.
- Ratio calendars and ratio diagonals trade away defined risk on one side in exchange for extra credit or lower debit.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Ratio calendar spread](card-ratio-calendar.html)
- [Strategy card: Ratio diagonal spread](card-ratio-diagonal.html)
- [Skew stress tool](../tools/skew-stress-tool.html)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
2. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
3. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
4. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
