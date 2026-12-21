# Module 2: Short volatility and the volatility risk premium

*Level 6: Volatility and time strategies · Module 2 of 8 · US listed options · about 18 minutes*

Selling movement: how the short straddle and short strangle harvest the volatility risk premium, why their risk is a fat left tail, and why defined-risk wings matter.

**Learning objectives.** By the end of this module you will be able to:

- Explain the volatility risk premium and the evidence for it
- Calculate the credit, break-evens and risk of a short straddle and short strangle
- Describe the tail risk of uncovered short volatility and how a gap can exceed many months of premium
- Compare Reg T, portfolio margin and defined-risk alternatives for short-volatility positions

**Watch:** [Selling movement: premium and the tail (animated explainer, 76 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Selling movement

A **short-volatility** position sells options and profits if the underlying moves less than the options implied, or if implied volatility falls. It is the other side of Module 1's trade: the straddle seller collects what the straddle buyer pays [1].

> **Key point.** Short volatility earns small, frequent profits and suffers occasional large losses. Its long-run result depends almost entirely on how you handle the large losses.

## The volatility risk premium

Why would anyone sell options if the price is fair? Because, on average, it has not been exactly fair. Studying S&P 500 index options and individual stocks, Carr and Wu found that the variance implied by option prices has on average exceeded the variance subsequently realised, so that sellers of variance earned a positive premium for bearing the risk of volatility rising [2]. This **volatility risk premium (VRP)** is compensation for insurance: investors pay up for puts that protect them in crashes, and option sellers are paid to carry that crash risk [3].

![The volatility risk premium](images/m02-vrp.png "Schematic only: most months implied volatility (gold) is above what follows (teal), but in a shock realised volatility jumps far above implied and the seller gives back many months of premium at once.")

Three cautions keep the VRP in perspective:

1. It is an **average**. In any given month realised volatility can exceed implied, sometimes by a wide margin.
2. It is earned **in exchange for crash exposure**. The months when it fails are exactly the months when everything else in a portfolio is falling too.
3. Cboe publishes benchmark indices for option-selling strategies, such as the PUT index (cash-secured S&P 500 put writing) and BXM (covered calls), so you can study how systematic selling behaved through past crises before committing capital [4].

## The short straddle

Sell the at-the-money call and put. Using Module 1's XYZ example (US$100, 30 days, IV 25%, rate 4%):

| | Short straddle | Short strangle |
|---|---|---|
| Legs | Sell 100 call (3.02) + sell 100 put (2.69) | Sell 95 put (0.90) + sell 105 call (1.17) |
| Credit | 5.71 (US$571) | 2.07 (US$207) |
| Maximum profit | US$571, only at exactly 100 | US$207 anywhere from 95 to 105 |
| Break-evens | 94.29 and 105.71 | 92.93 and 107.07 |
| Maximum loss | Unlimited above; US$9,429 if XYZ went to zero | Unlimited above; US$9,293 if XYZ went to zero |

![Short straddle and short strangle](images/m02-short-pair.png "The straddle has a tall, narrow profit peak; the strangle a lower, wider plateau. Both have open-ended losses on the upside and large losses on the downside.")

The OIC notes that the short straddle's maximum profit is the premium received and is reached only if the stock finishes exactly at the strike, while losses are unlimited on the upside [5]. In practice nobody expects to capture the full premium. Short-straddle traders aim to collect a share of it as theta accrues: for the XYZ straddle, time decay is worth roughly US$9.50 per day at entry, accelerating towards expiry.

## The short strangle

Sell an out-of-the-money put and call. The strangle trades a smaller credit for a wider profit zone and lower gamma near the money, which is why it is the most common premium-selling structure among retail traders [6]. Many traders sell strikes near the 15 to 20 delta, roughly outside the one-standard-deviation expected move, with 30 to 45 days to expiry.

> **Worked example.** Sell the XYZ 95/105 strangle for 2.07. At expiry XYZ is at 103: both options expire worthless and you keep **US$207**. At 110: the 105 call is worth 5.00, so the loss is (5.00 − 2.07) × 100 = **US$293**. At 80 after a profit warning: the 95 put is worth 15.00, a loss of **US$1,293**, more than six months of US$207 credits.

## Tail risk: the real cost of short volatility

The chart below shows the short strangle's result across moves of different sizes. Inside the strikes you win a modest, fixed amount; outside, the loss grows by US$100 per contract for every dollar of movement.

![Many small wins, a few large losses](images/m02-tail.png "The asymmetry of short volatility: the best outcome is +US$207, while a 20% gap costs US$1,293.")

This shape has three practical consequences:

- **Gaps beat stops.** A stop-loss order cannot protect you from an overnight gap after an earnings release, a takeover or a market shock. The stock opens at the new price.
- **Losses cluster.** Volatility shocks hit most stocks and indices at once, so a diversified book of short strangles is less diversified than it looks.
- **Margin expands when you can least afford it.** As the underlying moves against you and IV rises, your margin requirement rises at the same time as your losses.

> **Warning.** The OCC's disclosure document warns that the writer of an uncovered call faces unlimited risk and that the writer of an uncovered put can lose substantially more than the premium received [7]. Brokers typically allow uncovered writing only at their highest options approval level.

## Why defined-risk wings matter

Buying further out-of-the-money options against a short straddle or strangle caps the loss. A short straddle plus a long put below and a long call above becomes an **iron butterfly**; a short strangle with wings becomes an **iron condor**, both covered in Module 3.

![Adding wings](images/m02-wings.png "Buying the 90 put and 110 call reduces the credit, but the worst case is now fixed at the wing width less the credit, whatever happens overnight.")

Wings have a cost: a smaller credit and therefore a lower return when you are right. In exchange you get:

- **A known worst case.** You can size the position on a fixed maximum loss.
- **Much lower margin.** Under Reg T, a defined-risk structure requires the maximum potential loss rather than the 20%-of-underlying uncovered formula [8].
- **Survivability.** No single gap can do more damage than you planned for.

## Margin: Reg T versus portfolio margin

Under the Cboe strategy-based rules, an uncovered equity or ETF option requires 100% of the premium plus 20% of the underlying value, less any out-of-the-money amount, with a minimum of the premium plus 10% of the underlying (calls) or 10% of the strike (puts). For a broad-based index option the 20% becomes 15%. A short straddle or strangle requires the greater of the two sides plus the premium of the other side [9].

**Portfolio margin**, available to qualifying accounts, instead revalues the whole account across a range of price moves set by FINRA Rule 4210(g): +6%/−8% for high-capitalisation broad-based index products and ±15% for individual stocks [10]. The strategy cards show the difference: a short SPY straddle that needs roughly US$14,500 under Reg T may need nearer US$2,300 under portfolio margin. Portfolio margin does not change the risk, only the capital the broker demands, which makes over-sizing easier.

> **Australian note.** Uncovered US options usually require a US margin account at the broker's top approval level. Since 4 June 2026, FINRA's intraday margin standard has replaced the old pattern day trader rule, so brokers now check margin intraday rather than counting day trades [11]. Check how your broker applies it before trading short volatility around US market hours, which fall overnight in Perth.

## Summary

- Short volatility sells options to collect the volatility risk premium: implied volatility has, on average, exceeded subsequently realised volatility.
- The short straddle collects the most premium but wins only near the strike; the short strangle collects less over a wider range.
- The risk is a fat tail: gaps and volatility shocks produce losses many times the typical credit, and they arrive together across positions.
- Long wings convert straddles and strangles into iron butterflies and condors with a fixed worst case and much lower Reg T margin.
- Portfolio margin reduces the capital required for short volatility, not the risk; size every position for the worst day.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Short straddle](card-short-straddle.html)
- [Strategy card: Short strangle](card-short-strangle.html)
- [Volatility strategy P&L simulator](../tools/volatility-strategy-simulator.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Peter Carr and Liuren Wu, The Review of Financial Studies 22(3), *Variance Risk Premiums (2009)*, <https://doi.org/10.1093/rfs/hhn038> (accessed 17 December 2026).
3. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
4. Cboe Global Markets, *Cboe Strategy Benchmark Indices*, <https://www.cboe.com/us/indices/benchmark_indices/> (accessed 17 December 2026).
5. Options Industry Council, *Short Straddle*, <https://www.optionseducation.org/strategies/all-strategies/short-straddle> (accessed 17 December 2026).
6. Options Industry Council, *Short Strangle*, <https://www.optionseducation.org/strategies/all-strategies/short-strangle> (accessed 17 December 2026).
7. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
8. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
9. Cboe Global Markets, *Strategy-based Margin*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
10. FINRA, *Rule 4210. Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
11. FINRA, *Understanding the New Intraday Margin Requirements*, <https://www.finra.org/investors/insights/intraday-margin-requirements> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
