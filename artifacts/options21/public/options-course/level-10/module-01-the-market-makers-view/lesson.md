# Module 1: The market maker's view

*Level 10: Professional volatility trading and market structure · Module 1 of 7 · US listed options · about 17 minutes*

Market makers earn a theoretical edge on each trade and then manage the inventory that edge leaves behind. Seeing the market through their eyes explains bid-ask spreads, skew and why dealer gamma matters.

**Learning objectives.** By the end of this module you will be able to:

- Define theoretical edge and explain how a market maker captures it
- Explain why inventory risk forces delta hedging
- Describe how market makers manage skew and adjust quotes to flow
- Explain why dealers can be short gamma near popular strikes

**Watch:** [Edge, inventory and the hedge (animated explainer, 60 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Why the professional's view matters

Every listed option trade you place has someone on the other side. Most of the time that someone is a **market maker**: a firm that has committed to the exchange to quote bids and offers continuously in a set of option classes. Cboe's rules require appointed market makers to keep quoting within defined widths and for a set share of the trading day [1]. Understanding how that firm thinks explains a great deal about option prices: why spreads widen, why skew exists, and why option sellers as a group have tended to be paid.

A market maker is not trying to predict direction. Its business has three parts:

1. **Quote around theoretical value.** It prices every series off a volatility surface, then shows a bid a little below and an offer a little above that value.
2. **Collect theoretical edge.** Each fill at the bid or offer locks in a small expected profit relative to its model, called **edge**.
3. **Manage the inventory.** Whatever it is filled on becomes a position with delta, gamma, vega and theta. Those risks have to be hedged, offset or priced away.

> **Key point.** A market maker's profit comes from edge times volume, less the cost of carrying inventory risk. Direction is a risk to manage, not a bet.

## Edge is small; inventory risk is large

Take one fill (illustrative, not market data): a customer sells **10 XYZ 100 calls** with XYZ at $100, 30 days to expiry, implied volatility 20%. The market maker buys them **$0.05 below Black-Scholes value**. Its theoretical edge is 0.05 × 100 shares × 10 contracts = **$50**.

Now ask what one day of price movement does to that $50. We simulated 20,000 one-day outcomes for XYZ at 20% volatility and revalued the position.

![Histogram comparing one-day P&L of the unhedged and delta-hedged call position](images/m01-hedged-vs-unhedged.png "Unhedged, the $50 of edge is swamped by a one-day standard deviation of about $539. Delta-hedged with shares, the spread of outcomes shrinks to about $55 and the average stays near the $50 edge.")

- **Unhedged**, the average one-day result was about $48, but the standard deviation was about **$539**. The edge is invisible inside the noise.
- **Delta-hedged** by selling shares against the calls, the average was about $50 and the standard deviation fell to about **$55**.

That is the market maker's whole method in one chart. Hedging does not create the profit; the edge does. Hedging removes enough of the directional noise that the edge can be collected reliably across thousands of trades [2] [3].

> **Worked example.** Delta of a 30-day at-the-money call at 20% volatility is about 0.53. Ten contracts carry 0.53 × 100 × 10 ≈ 530 deltas. The market maker sells about 530 XYZ shares. What remains is mostly gamma and vega risk, which it manages at the book level rather than trade by trade.

## What the remaining risks cost

After delta hedging, a market maker still carries:

- **Gamma.** Long options gain from movement; short options lose from it. A book that is net short gamma must buy after rallies and sell after falls to stay hedged, locking in small losses each time.
- **Vega.** A book that is net short options loses when implied volatility rises, often at exactly the moment markets fall.
- **Pin and jump risk.** Overnight gaps and expiry-day pinning cannot be hedged continuously.

Because these risks are real, a market maker who keeps getting filled on one side will **move its quotes**. If customers keep buying puts, the dealer becomes short puts, short gamma and short vega. It raises its implied volatility for those strikes to slow the buying and to be paid for the risk.

## Demand shapes the smile

Garleanu, Pedersen and Poteshman showed this formally. When market makers cannot hedge perfectly, end-user demand for an option raises its price in proportion to the unhedgeable risk it adds to dealer books. In index options, end users are net buyers, especially of out-of-the-money puts, and that demand helps explain both the expensiveness of index options and the steepness of the downside skew [4].

Bakshi and Kapadia found the same pattern from the other direction: delta-hedged long index option positions lose money on average, consistent with a **negative volatility risk premium** [5]. Module 4 measures that premium directly in Cboe data.

> **Australian note.** On the ASX, exchange-traded options are also quoted by market makers under ASX market-making arrangements, but liquidity in most single-stock options is far thinner than in US index options. Wider spreads mean the edge the market maker charges you is larger, so the cost of trading is a bigger share of any strategy's expected return.

## Who is short gamma?

The direction of dealer hedging depends on what customers have done.

![Dealer position gamma across underlying prices under two customer-flow scenarios](images/m01-dealer-gamma.png "If customers sold the options, dealers are long gamma and their hedging sells rallies and buys dips. If customers bought them, dealers are short gamma and hedge in the same direction as the move.")

- **Customers sold options (dealers long gamma).** Dealers' hedging sells into rises and buys into falls. That can **dampen** moves.
- **Customers bought options (dealers short gamma).** Dealers must buy as prices rise and sell as they fall. That can **amplify** moves.

This idea is the foundation of the gamma exposure analysis in Module 5. Treat it with care: we rarely know dealer positions directly; we infer them from assumptions about who traded.

> **Warning.** Retail commentary often states dealer positioning as fact. Public open interest does not show who is long and who is short. Any estimate depends on a model of customer behaviour.

## What this means for your own trading

- **You pay the edge.** Every time you cross the spread you give the market maker its expected profit. Limit orders near the mid and liquid series reduce that cost.
- **Skew is not a mistake.** Expensive downside puts reflect real demand and real dealer risk. Selling them can be rewarded on average, but you are taking the risk dealers are being paid to avoid.
- **Think in Greeks at portfolio level.** Professionals net their exposures across positions before hedging. Level 9's portfolio Greeks are the starting point.

> **Try it.** Pick a liquid SPX expiry and an illiquid single-stock series. Write down the bid, offer and mid for an at-the-money option on each. Express the half-spread as a percentage of the mid. That percentage is roughly the edge you hand over on every entry and exit.

## Summary

- Market makers quote around model value, collect small edge, and hedge the resulting inventory.
- In our example, $50 of edge sits inside a one-day unhedged standard deviation of about $539; delta hedging cuts that to about $55.
- Remaining gamma and vega risk is priced into quotes, so persistent customer demand moves implied volatility.
- Demand-based pricing helps explain expensive index puts and downside skew.
- Whether dealers dampen or amplify moves depends on whether they are long or short gamma, which is usually inferred, not observed.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Cboe Global Markets, *Regulatory Circular RG19-032: Market-Maker Appointments and Quoting Obligations*, <https://cdn.cboe.com/resources/regulation/circulars/regulatory/RG19-032.pdf> (accessed 17 December 2026).
2. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill, 2015)*, <https://www.mheducation.com/highered/product/option-volatility-pricing-advanced-trading-strategies-techniques-2nd-edition-natenberg/9780071818773.html> (accessed 17 December 2026).
3. Nassim Nicholas Taleb, *Dynamic Hedging: Managing Vanilla and Exotic Options (Wiley, 1997)*, <https://www.wiley.com/en-us/Dynamic+Hedging%3A+Managing+Vanilla+and+Exotic+Options-p-9780471152804> (accessed 17 December 2026).
4. Garleanu, Pedersen and Poteshman (Review of Financial Studies, 2009), *Demand-Based Option Pricing*, <https://doi.org/10.1093/rfs/hhp005> (accessed 17 December 2026).
5. Bakshi and Kapadia (Review of Financial Studies, 2003), *Delta-Hedged Gains and the Negative Market Volatility Risk Premium*, <https://doi.org/10.1093/rfs/hhg002> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
