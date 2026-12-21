# Module 8: Choosing the right volatility structure

*Level 6: Volatility and time strategies · Module 8 of 8 · US listed options · about 17 minutes*

A decision matrix for Level 6: matching the structure to implied volatility rank, the shape of the term structure and your directional bias, then checking risk, capital and events before you trade.

**Learning objectives.** By the end of this module you will be able to:

- Measure IV rank and IV percentile and explain what each tells you
- Use a decision matrix to map IV level and directional bias to a structure
- Adjust the choice for term structure shape and scheduled events
- Compare the Greek profiles of the Level 6 structures

**Watch:** [Choosing a volatility structure (animated explainer, 79 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## From toolkit to decision

Level 6 has given you a dozen structures: long and short straddles and strangles, butterflies, condors, iron versions, calendars, diagonals and lizards. Each is a different mix of exposures to **price, time and implied volatility**. This module turns them into a repeatable decision process [1].

The process has four questions:

1. **Is implied volatility cheap or rich?** (IV rank and IV versus realised volatility.)
2. **What is my directional bias?** (Bearish, neutral or bullish.)
3. **What does the term structure say?** (Normal, inverted or carrying an event.)
4. **Which Greek profile fits, and what will it cost in capital and worst-case loss?**

## Question 1: is implied volatility cheap or rich?

Absolute IV levels differ by underlying: 20% is high for SPY and low for a small biotech. So traders use **relative** measures [2]:

- **IV rank** = (current IV − 12-month low) ÷ (12-month high − 12-month low) × 100. An IV rank of 80 means IV is 80% of the way from its yearly low to its yearly high.
- **IV percentile** = the percentage of days in the past year on which IV was lower than today.

![IV rank and IV percentile](images/m08-iv-rank.png "A single spike can make IV rank look low for months afterwards, because it stretches the high-low range. IV percentile is less sensitive to one extreme day.")

Two refinements matter:

- **Compare implied with realised.** IV that looks high relative to its own history may still be fair if the stock is currently moving a lot. The volatility risk premium is the gap between implied and subsequent realised volatility, not the level of IV alone [3].
- **Check why IV is high.** IV that is elevated because of a scheduled event (Module 6) will fall after the event regardless of the price move.

## Question 2: the decision matrix

Combining IV level with directional bias gives a simple starting grid.

![The volatility decision matrix](images/m08-matrix.png "Cheap volatility (bottom row) favours buying options or time spreads; rich volatility (top row) favours selling premium with defined risk; mid-range volatility suits spreads and butterflies.")

| IV rank | Bearish | Neutral | Bullish |
|---|---|---|---|
| **High** (rich) | Bear call spread, reverse jade lizard | Iron condor, iron butterfly | Bull put spread, jade lizard |
| **Mid** | Bear put spread, put broken-wing butterfly | Butterfly, double diagonal | Bull call spread, poor man's covered call |
| **Low** (cheap) | Long put, put backspread, put calendar | Long straddle or strangle, calendar, double calendar | Long call, call diagonal, call backspread |

The matrix reflects two principles from the earlier modules. When options are cheap, own them (long gamma and vega) and let movement or an IV rise pay you. When options are rich, sell them, but with wings, because rich IV usually means the market sees real risk.

> **Key point.** The matrix is a starting point, not a signal. It tells you which family of structures fits the conditions; your strike, expiry and size decisions still have to be justified.

## Question 3: the term structure

The shape of implied volatility across expiries refines the choice [4]:

- **Inverted** (front month above back month): calendars and diagonals are cheap, because you sell the expensive front month. Short-dated premium selling is richly paid, but the inversion usually signals stress, so wings matter more.
- **Normal** (upward sloping): calendars are relatively expensive; short-dated premium is cheaper. Longer-dated long-volatility positions cost more per unit of time.
- **Event bump**: if one expiry contains earnings or an FOMC meeting, its IV is inflated. Sell that expiry only if you are deliberately trading the event; avoid holding long options in it unless you expect a larger move than priced.

## Question 4: the Greek profile

Every Level 6 structure is a combination of the same four exposures.

![Greek profiles of the Level 6 structures](images/m08-greeks.png "Long-volatility structures are long gamma and vega and pay theta; short-volatility structures are the reverse; calendars and diagonals are the unusual case of positive theta with positive vega.")

Choose the mix that matches what you actually expect:

- Expect a **big move soon** (and IV fair or cheap): long gamma, long straddle or strangle.
- Expect **calm, and IV to fall**: short gamma and short vega, iron condor or butterfly.
- Expect **calm now, IV to rise later**: short gamma, long vega, calendar or double calendar.
- Expect **a drift in one direction with calm**: diagonal, broken-wing butterfly or jade lizard.

> **Try it.** The [volatility structure selector](../tools/structure-selector.html) asks for IV rank, IV versus realised, term structure shape, bias and event timing, and returns the matching family with the reasons. Use the [volatility strategy simulator](../tools/volatility-strategy-simulator.html) to test the result.

## Final checks before you trade

Whatever the matrix suggests, every trade passes the same filter [5]:

1. **Liquidity.** Bid-ask spreads on every leg; multi-leg structures multiply costs. Index options and the most active ETFs (SPY, QQQ, IWM) usually trade tightest.
2. **Events.** Earnings, ex-dividend dates (early assignment of short calls) and macro releases inside the trade.
3. **Capital.** Reg T or portfolio margin requirement versus your account; leave a buffer for margin expansion.
4. **Worst case.** The maximum loss for defined-risk trades; a realistic stress loss (a 15% to 25% gap for a stock, a 10% fall for an index) for undefined-risk trades.
5. **Exit plan.** Profit target, stop and time stop written down before entry.

> **Worked example.** SPY's IV rank is 85 after a sharp fall, the term structure is inverted and you are neutral. The matrix says iron condor or iron butterfly; the inverted curve also makes a calendar cheap. You prefer to be short vega because you expect volatility to normalise, so you choose a 30-day iron condor with short strikes at the expected move and wings 10 points beyond, sized so the maximum loss is 2% of the account.

> **Australian note.** Many Australian traders review US positions in the evening before the 10:30 pm AWST open (December) and set orders for the night. Build the four questions into that routine; the assessment for this level asks you to apply them to a real earnings season.

## Summary

- Choose structures by IV level, directional bias, term structure and Greek profile, in that order.
- IV rank and IV percentile measure whether IV is cheap or rich relative to its own history; compare with realised volatility too.
- Cheap IV favours buying volatility or time spreads; rich IV favours defined-risk premium selling.
- Inverted term structures make calendars and diagonals cheap; event bumps show where the extra premium sits.
- Final checks on liquidity, events, capital, worst-case loss and exits apply to every structure.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Volatility structure selector](../tools/structure-selector.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
3. Peter Carr and Liuren Wu, The Review of Financial Studies 22(3), *Variance Risk Premiums (2009)*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
4. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
5. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
