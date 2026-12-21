# Module 2: Debit versus credit verticals

*Level 5: Vertical and directional spreads · Module 2 of 8 · US listed options · about 20 minutes*

The four vertical spreads, why a debit spread and a credit spread on the same strikes are almost the same position, and how to choose between them.

**Learning objectives.** By the end of this module you will be able to:

- Construct the bull call, bear put, bull put and bear call spreads and state their maximum profit, loss and break-even
- Use put-call parity to show why a debit call spread and a credit put spread on the same strikes differ only by interest
- Explain a box spread and what it reveals about vertical pricing
- Choose between the debit and credit version of a view using assignment, dividend, margin and liquidity considerations

**Watch:** [Debit or credit: the same view twice (animated explainer, 65 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Four spreads, two views

There are exactly four vertical spreads. Each directional view can be built with calls or with puts, and one version is paid for (a **debit spread**) while the other pays you (a **credit spread**). The OIC lists all four as standard strategies [1][2][3][4].

| Spread | Construction | View | Net premium | Maximum loss | Maximum profit |
|---|---|---|---|---|---|
| Bull call | Buy lower call, sell higher call | Moderately bullish | Debit | Debit | Width − debit |
| Bear put | Buy higher put, sell lower put | Moderately bearish | Debit | Debit | Width − debit |
| Bull put | Sell higher put, buy lower put | Neutral to bullish | Credit | Width − credit | Credit |
| Bear call | Sell lower call, buy higher call | Neutral to bearish | Credit | Width − credit | Credit |

A simple rule identifies each one: in a **bull** spread you are long the lower strike, and in a **bear** spread you are long the higher strike, whichever option type you use.

![The four vertical spreads](images/m02-four-verticals.png "The four verticals on XYZ with strikes 100 and 110. The two bullish spreads (left) have almost identical shapes, and so do the two bearish spreads (right), even though one of each pair is a debit and the other a credit.")

## The worked example: strikes 100 and 110

Using the Level 5 teaching stock (XYZ at US$100, 45 days, 4% rate, skewed implied volatility; illustrative prices), the four options trade at: 100 call 3.74, 110 call 0.52, 100 put 3.25, 110 put 9.98.

| Spread | Trade | Net | Max profit | Max loss | Break-even |
|---|---|---|---|---|---|
| Bull call 100/110 | Buy 100C, sell 110C | Pay 3.22 | US$678 | US$322 | US$103.22 |
| Bull put 110/100 | Sell 110P, buy 100P | Receive 6.73 | US$673 | US$327 | US$103.27 |
| Bear put 110/100 | Buy 110P, sell 100P | Pay 6.73 | US$327 | US$673 | US$103.27 |
| Bear call 100/110 | Sell 100C, buy 110C | Receive 3.22 | US$322 | US$678 | US$103.22 |

The bull call spread and the bull put spread differ by **US$5** in maximum profit and loss and by **5 cents** in break-even. The bearish pair is the mirror image. That is not a coincidence.

## Why: put-call parity

**Put-call parity** (Level 2) says that for European options with the same strike and expiry, C − P = S − K·e^(−rT). Apply it at both strikes and subtract, and the stock price drops out:

(C₁₀₀ − C₁₁₀) + (P₁₁₀ − P₁₀₀) = (110 − 100) × e^(−rT)

In words: **the call spread debit plus the put spread credit equals the present value of the strike width.** Check it with our prices: 3.22 + 6.73 = **9.95**, and 10 × e^(−0.04 × 45/365) = **9.95**. Both spreads pay up to the same 10-point width at expiry; the only difference is that one collects money up front and the other pays it, so they differ by the interest on that money, about US$5 per contract over 45 days.

![Parity between debit and credit spreads](images/m02-parity.png "The bull call spread (gold) and the bull put spread (teal dashed) on the same strikes almost coincide. The small gap is interest on the 10-point width for 45 days.")

For American-style options on stocks and ETFs the relationship holds approximately rather than exactly, because early exercise and dividends add small differences. Index options such as SPX are European-style, so there parity is exact apart from the dividend yield.

> **Key point.** Same strikes, same expiry, same direction: a debit spread and a credit spread are close substitutes. Choose between them for practical reasons, not because one is "income" and the other "speculation".

## The box spread

Buy the bull call spread and the bear put spread on the same strikes. The bear put spread is the bull put spread reversed, so together the payoffs cancel except for one thing: the position pays exactly the width at expiry, whatever the stock does. This is a **long box**.

![Box spread](images/m02-box.png "Bull call 100/110 plus bear put 110/100 is a long box: it costs 3.22 + 6.73 = 9.95 and always pays 10.00 at expiry, a riskless US$5 profit that is simply interest.")

Because a box is riskless, its price is pinned to the present value of the width. That is why vertical spread prices across strikes stay consistent: if a call spread became too cheap relative to the matching put spread, a trader could buy the box below its present value and lock in more than the risk-free rate. The Cboe Margin Manual has its own entries for long and short box spreads, and allows margin of 50% of the exercise price differential on certain long boxes [5].

> **Warning.** Boxes on American-style stock options are not truly riskless: early assignment of a short leg can break the box apart and leave you with a stock position and financing you did not plan for. Boxes used as financing tools are normally done on European-style index options such as SPX.

## Choosing debit or credit in practice

If the two versions are nearly the same position, what decides? Four practical points.

**1. Where the short leg sits.** In the bull call 100/110 the short 110 call is out of the money; in the bull put 110/100 the short 110 put is **in the money** by US$10. An in-the-money short option has little time value, so it is more likely to be assigned early. The OIC explains that a put holder may exercise early when the interest earned from being short the stock exceeds the put's remaining extrinsic value [6]. Most traders therefore build a bullish spread with calls when the strikes are above the market and with puts when they are below, so that the short leg is out of the money either way.

**2. Dividends.** Early exercise of calls clusters just before ex-dividend dates. OIC notes that a deep in-the-money call is a candidate for early exercise when its extrinsic value is less than the coming dividend, and that assignment risk rises just before the ex-dividend date for short calls and just after it for short puts [6][7].

**3. Margin and cash.** A debit spread is paid in full and needs no further margin. A credit spread ties up the strike width, with the credit applied against it: the Cboe Margin Manual's maximum potential loss computation, plus the long leg paid in full [5]. For the bull put 110/100 that is US$1,000 + US$325 − US$998 = **US$327** of cash, exactly the maximum loss. The capital at risk is the same in both versions.

![Risk and reward of the four verticals](images/m02-risk-reward.png "Capital at risk (red) and maximum profit (green) for each vertical. Each debit spread and its matching credit spread differ by only US$5.")

**4. Liquidity.** Use the strikes and option type with the tighter bid-ask spreads and more open interest. Out-of-the-money options are usually more actively traded than deep in-the-money ones, which points the same way as the assignment argument.

> **Australian note.** An Australian holding a US credit spread overnight in Perth cannot react to an assignment until the US session reopens. OIC explains that exercise and assignment notices are processed after the close, and by the time you learn of an assignment the window to exercise your long option that session has usually closed [6]. Keeping the short leg out of the money, and closing threatened short legs before 4:00 pm ET (5:00 am AWST the next day while the US is on standard time), avoids most surprises.

## Reading a vertical's Greeks

Both bullish spreads have the same delta (about +40.5 shares), gamma and vega at entry, because each strike's call and put have the same gamma and vega. Their theta differs slightly (−2.38 against −2.49 dollars a day) because of the interest component. For any vertical:

- **Delta** has the sign of the view: positive for bull spreads, negative for bear spreads.
- **Vega and gamma** depend on where the market sits relative to the strikes. Near the long strike the spread is long gamma and vega; near the short strike it is short gamma and vega (Module 4 shows this in detail).
- **Theta** is roughly the opposite of gamma: a spread that is long gamma pays time decay; one that is short gamma collects it.

> **Try it.** In the Vertical spread analyser, price a bull call spread and the bull put spread on the same strikes. Add the debit of one to the credit of the other and compare with the discounted width.

## Summary

- There are four verticals: bull call and bear put (debits) and bull put and bear call (credits); in a bull spread you own the lower strike, in a bear spread the higher.
- By put-call parity, the call spread debit plus the put spread credit on the same strikes equals the present value of the width, so the two versions differ only by interest.
- A long box (bull call plus bear put on the same strikes) pays the width at expiry and is priced at its present value, which keeps vertical prices consistent.
- Choose debit or credit on practical grounds: keep the short leg out of the money, watch ex-dividend dates, compare margin and pick the more liquid strikes [6].
- For a credit spread, strategy-based margin is the width less the credit, the same capital at risk as the matching debit spread [5].

## Strategy cards in this module

Each strategy below has a full 10-point strategy card: outlook, construction and complex order, payoff with T+0 and mid-life curves, maximum profit and loss, Greeks, volatility and time, assignment risks, Reg T and portfolio margin, trade management, and a worked US example.

- [Bull call spread strategy card](card-bull-call-spread.html)
- [Bear put spread strategy card](card-bear-put-spread.html)
- [Bull put spread strategy card](card-bull-put-spread.html)
- [Bear call spread strategy card](card-bear-call-spread.html)

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html)
- [Vertical spread analyser](../tools/vertical-spread-analyser.html)

## Sources

1. Options Industry Council, *Bull Call Spread (Debit Call Spread)*, <https://www.optionseducation.org/strategies/all-strategies/bull-call-spread-debit-call-spread> (accessed 17 December 2026).
2. Options Industry Council, *Bear Put Spread*, <https://www.optionseducation.org/strategies/all-strategies/bear-put-spread> (accessed 17 December 2026).
3. Options Industry Council, *Bull Put Spread (Credit Put Spread)*, <https://www.optionseducation.org/strategies/all-strategies/bull-put-spread-credit-put-spread> (accessed 17 December 2026).
4. Options Industry Council, *Bear Call Spread (Credit Call Spread)*, <https://www.optionseducation.org/strategies/all-strategies/bear-call-spread-credit-call-spread> (accessed 17 December 2026).
5. Cboe Global Markets, *Margin Manual (strategy-based margin requirements, including spread maximum potential loss computation)*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
6. Options Industry Council, *September Office Hours FAQs: Volatility Crush, Assignment Risk and Vertical Spreads (October 2026)*, <https://www.optionseducation.org/news/september-office-hours-faqs-volatility-crush,-assignment-risk-and-vertical-spreads> (accessed 17 December 2026).
7. Options Industry Council, *Options Assignment (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
