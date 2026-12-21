# Module 1: Long volatility: straddles, strangles and guts

*Level 6: Volatility and time strategies · Module 1 of 8 · US listed options · about 20 minutes*

Buying movement rather than direction: when implied volatility is cheap relative to the move you expect, how the long straddle, strangle and guts work, and why the straddle's break-even is the market's expected move.

**Learning objectives.** By the end of this module you will be able to:

- Construct a long straddle, long strangle and long guts and calculate their break-evens and maximum loss
- Compare a straddle's break-even with the one-standard-deviation expected move implied by its volatility
- Explain why a long-volatility position is long gamma and vega and short theta
- Decide when implied volatility is cheap relative to the movement you expect

**Watch:** [Buying movement: the long straddle (animated explainer, 92 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## From direction to movement

Levels 4 and 5 asked one main question: which way will the price go? Level 6 asks a different one: **how far will it go, and has the options market priced that distance correctly?** A **long-volatility** position profits when the underlying moves more than the move already built into option prices, whichever way it goes [1].

The price of that expected movement is **implied volatility (IV)**, the volatility number that makes a pricing model match the option's market price. The movement the stock actually delivers is **realised volatility**. Long volatility is a bet that realised volatility will exceed implied volatility, or that implied volatility itself will rise before you sell [2].

> **Key point.** A long straddle is not a bet that "something will happen". Something always happens. It is a bet that more will happen than the market is already charging you for.

## The three long-volatility structures

All three structures below buy one call and one put on the same underlying and expiry. They differ only in which strikes they use. The teaching example is the hypothetical stock XYZ at **US$100**, 30 days to expiry, 25% implied volatility and a 4% interest rate. Every price is a Black-Scholes value (illustrative, not market data).

| Structure | Legs | Debit (per share) | Per contract | Break-evens at expiry | Maximum loss |
|---|---|---|---|---|---|
| **Long straddle** | Buy 100 call (3.02) + buy 100 put (2.69) | 5.71 | US$571 | 94.29 and 105.71 | US$571 at exactly 100 |
| **Long strangle** | Buy 95 put (0.90) + buy 105 call (1.17) | 2.07 | US$207 | 92.93 and 107.07 | US$207 between 95 and 105 |
| **Long guts** | Buy 95 call (6.21) + buy 105 put (5.82) | 12.03 | US$1,203 | 92.97 and 107.03 | US$203 between 95 and 105 |

![Three ways to buy movement](images/m01-three-structures.png "The straddle has the deepest but narrowest loss; the strangle and guts have the same shape, a flat floor between the strikes, and need a bigger move to profit.")

The **long straddle** buys the at-the-money call and put. It has the most sensitivity to movement and the highest cost of the at-the-money structures. The OIC describes the maximum loss as the total premium paid, reached if the stock is exactly at the strike at expiry, and the profit as unlimited on the upside [3].

The **long strangle** buys an out-of-the-money put and an out-of-the-money call. It costs far less, US$207 instead of US$571, but the stock must travel further, past 92.93 or 107.07, before it pays [4].

**Long guts** buys the in-the-money call and put. It costs US$1,203, but at expiry the pair is always worth at least the US$10 gap between the strikes: if XYZ finishes at 100, the 95 call is worth 5 and the 105 put is worth 5. The real risk is therefore 12.03 − 10.00 = 2.03, about the same as the strangle. In Level 7 you will see why: guts is a strangle plus a box spread, which is just a loan priced at the interest rate.

> **Worked example.** XYZ finishes at US$112 at expiry. The straddle's 100 call is worth 12.00 and the put expires worthless: profit (12.00 − 5.71) × 100 = **US$629**. The strangle's 105 call is worth 7.00: profit (7.00 − 2.07) × 100 = **US$493**. If XYZ finishes at 101, the straddle loses (5.71 − 1.00) × 100 = US$471 and the strangle loses its full US$207.

## The straddle price is the expected move

The at-the-money straddle is the cleanest reading of how far the market expects the stock to move by expiry. The **one-standard-deviation move** implied by a volatility is approximately:

**Expected 1 SD move ≈ S × IV × √(days ÷ 365)**

For XYZ: 100 × 0.25 × √(30 ÷ 365) = **US$7.17**, or about 7.2%. The straddle costs 5.71, which is about 0.8 × 7.17. That 0.8 is no coincidence: for a normal distribution the average absolute move is √(2/π) ≈ 0.80 standard deviations, so an at-the-money straddle is priced close to the market's **expected absolute move** [1].

![The straddle price is the expected move](images/m01-expected-move.png "The break-evens (red) sit just inside the ±1 standard deviation band (teal). Under the model's own assumptions the stock finishes outside the break-evens a little under half the time.")

This gives you two quick tools you will use throughout Level 6:

- **Straddle break-even versus expected move.** If you believe XYZ will move more than about US$5.71 by expiry, the straddle is cheap relative to your view. If you think it will move less, it is expensive.
- **The straddle as a quote of IV.** Rearranging, IV ≈ straddle ÷ (0.8 × S × √T). A 5.71 straddle on a US$100 stock with 30 days left implies about 5.71 ÷ (0.8 × 100 × 0.287) ≈ 25%.

> **Try it.** Enter any price, IV and days to expiry in the [expected move calculator](../tools/expected-move-calculator.html) to see the 1 SD move, the straddle price and the break-evens side by side.

## What actually decides the result: realised versus implied

At expiry only the final price matters. But over the life of the trade, a straddle's value depends on how much the stock moves along the way and on changes in IV. The chart below asks a simple question: if XYZ delivers a given volatility over the 30 days, what is the straddle worth on average?

![Realised versus implied volatility](images/m01-realised-vs-implied.png "Below 25% realised volatility the straddle loses on average; above it, it gains. At 35% realised the model expected value is well above the 5.71 paid.")

The break-even sits at the 25% implied volatility you paid. This is the core of Level 6: **you are buying volatility at one price and hoping to receive more of it than you paid for**. Research on index options shows that, on average, implied volatility has been higher than subsequently realised volatility, a gap called the **volatility risk premium** [5]. That means buying straddles at random has historically been a losing habit; long volatility needs a reason to expect unusually large movement, or unusually cheap IV.

Signs that implied volatility may be cheap:

- **IV rank or percentile is low**: IV is in the bottom part of its range over the past year.
- **IV is below recent realised volatility** and you expect that realised level to persist.
- **A catalyst is not yet priced**: a product decision, regulatory ruling or macro release that the term structure does not show as a bump (Module 6 shows how to read event pricing).
- **The term structure is unusually flat or inverted the wrong way** for the risk you see (Module 4).

> **Warning.** Implied volatility usually rises before scheduled events and falls straight after them. Buying a straddle the day before earnings means paying for the event in full; you need the stock to move more than an already inflated expected move. Module 6 covers this "IV crush" in detail.

## Greeks: long gamma, long vega, short theta

Before expiry the profit line is a smooth curve. A long straddle starts with a delta near zero, because the call's positive delta roughly cancels the put's negative delta. From there:

- **Gamma is positive and largest at the strike.** As XYZ rises, delta turns positive; as it falls, delta turns negative. The position gets longer into rallies and shorter into declines, so gains accelerate.
- **Vega is positive.** A rise in IV lifts both options. For the XYZ straddle, a one-point rise in IV adds roughly US$23 per contract at entry.
- **Theta is negative.** Every day without movement costs money, and the cost accelerates as expiry approaches.

![Long straddle before expiry](images/m01-straddle-curves.png "Today (teal) the curve is above the expiry line because both options still hold time value. With 15 days left (violet) the curve has sagged towards the V: that sag is theta.")

This combination explains why long-volatility traders think in terms of **realised versus implied**: gamma earns money when the stock moves; theta charges rent for the option to earn it. If the stock moves enough, gamma wins. If it does not, theta wins.

## Managing a long-volatility trade

A professional long-volatility trade has an entry reason, a profit plan and a time limit [6]:

1. **Entry.** IV low relative to its history and to your realised-volatility forecast; ideally before any expected event is priced.
2. **Profit-taking.** Take profits on an IV spike or a large move: 25% to 50% of the debit is a common target. A long straddle that is profitable mid-life can give back gains quickly if the stock retraces.
3. **Time stop.** Most long-volatility traders exit with 10 to 14 days left, before theta accelerates, rather than hoping for a late move.
4. **Adjustments.** After a move, you can **gamma scalp**: trade the underlying to bring delta back to zero, locking in some of the move while keeping the long volatility. Level 10 covers gamma scalping in depth.

> **Australian note.** US options on stocks and ETFs stop trading at 4:00 pm ET on expiry day. In December the US is on standard time, so that is 5:00 am AWST the next morning (4:00 am AWST during US daylight time, from March to November). Plan exits during your evening session rather than setting an alarm for the close. Long options with nine months or less to run must be paid for in full in a US margin account [7].

## Summary

- Long volatility profits when the underlying moves more than option prices imply, or when implied volatility rises; it is a bet on realised versus implied volatility.
- The straddle buys the ATM call and put; the strangle buys OTM options for less cost but wider break-evens; guts buys ITM options and equals a strangle plus a box, with the same risk.
- An ATM straddle costs about 0.8 × the one-standard-deviation move, S × IV × √T, so its break-evens are the market's expected move.
- Long-volatility positions are long gamma and vega and short theta; buy them when IV is cheap and exit on a spike or with about two weeks left.
- The volatility risk premium means implied volatility has tended to exceed realised, so buying straddles without a reason has historically lost money.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Long straddle](card-long-straddle.html)
- [Strategy card: Long strangle](card-long-strangle.html)
- [Strategy card: Long guts](card-long-guts.html)
- [Expected move and IV crush calculator](../tools/expected-move-calculator.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
3. Options Industry Council, *Long Straddle*, <https://www.optionseducation.org/strategies/all-strategies/long-straddle> (accessed 17 December 2026).
4. Options Industry Council, *Long Strangle (Long Combination)*, <https://www.optionseducation.org/strategies/all-strategies/long-strangle-long-combination> (accessed 17 December 2026).
5. Peter Carr and Liuren Wu, The Review of Financial Studies 22(3), *Variance Risk Premiums (2009)*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
6. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
7. Cboe Global Markets, *Strategy-based Margin*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
