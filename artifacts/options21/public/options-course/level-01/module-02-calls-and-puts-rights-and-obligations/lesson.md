# Module 2: Calls and puts: rights and obligations

*Level 1: Foundations · Module 2 of 11 · US listed options · about 18 minutes*

The two types of option, who holds the rights and who carries the obligations, why writers are paid a premium, and how opening and closing trades drive open interest.

**Learning objectives.** By the end of this module you will be able to:

- Define call and put options
- Distinguish holder (buyer) rights from writer (seller) obligations
- Calculate premium in dollars using the multiplier
- Classify orders as opening or closing and predict the effect on open interest

**Watch:** [Buyer and writer (animated explainer, 77 seconds, MP4)](media/m02-animation.mp4) · [narration script](narration.md)

## Two types of option

Every option is either a **call** or a **put**.

- A **call option** gives its buyer the **right, but not the obligation, to buy** the underlying at a fixed price, the **strike price** (also called the exercise price), on or before the expiration date.
- A **put option** gives its buyer the **right, but not the obligation, to sell** the underlying at the strike price on or before the expiration date [1][2].

The buyer of an option is also called the **holder**, or "long". In Australia the buyer is traditionally called the *taker*; US markets say *buyer* or *holder*, and this course uses the US terms. The seller of an option is called the **writer**, or "short".

## Rights versus obligations

The holder has rights; the writer has obligations. That asymmetry is the most important idea in this module.

![Rights and obligations matrix](images/m02-rights-obligations.png "Who has the right, who has the obligation, and what each side hopes for, for calls and puts.")

| Position | You pay or receive premium? | Your right or obligation | You want the underlying to... |
|---|---|---|---|
| **Long call** (buy a call) | Pay | Right to **buy** 100 shares at the strike | Rise above the strike plus premium |
| **Short call** (write a call) | Receive | Obligation to **sell** 100 shares at the strike if assigned | Stay at or below the strike |
| **Long put** (buy a put) | Pay | Right to **sell** 100 shares at the strike | Fall below the strike minus premium |
| **Short put** (write a put) | Receive | Obligation to **buy** 100 shares at the strike if assigned | Stay at or above the strike |

The holder decides whether to **exercise** (use the right). The writer has no say: if a holder exercises, OCC **assigns** the obligation to a writer, who must then deliver (for a call) or take delivery of (for a put) the shares at the strike price. Module 7 explains how that assignment is allocated.

> **Example.** Suppose XYZ shares trade at US$98. You buy one XYZ 100-strike call expiring in two months for a premium of US$3.20. Because each standard US equity option covers 100 shares, you pay US$3.20 × 100 = **US$320** (plus commission). You now have the right to buy 100 XYZ shares at US$100 at any time up to expiry. The writer who sold you that call received US$320 and must sell you 100 shares at US$100 if you exercise, even if XYZ is trading at US$130.

## Premium: who pays, who receives, and why

The **premium** is the price of the option. The buyer pays it to the writer at the start of the trade (US options settle the next business day), and the writer keeps it whatever happens next.

Why would anyone take on an obligation that might cost them far more than the premium? Because the premium is compensation for risk. The writer of the XYZ call above gives up any gain above US$100 and accepts the risk of having to supply shares worth much more; in return they are paid US$320 up front. If XYZ finishes below US$100 at expiry, the call expires worthless and the writer keeps the full US$320. Like an insurer, the writer is betting that over many contracts the premiums collected will exceed the payouts.

Option premiums are quoted **per share**, so always multiply by the contract's multiplier (normally 100) to find the dollar amount. A quote of 3.20 means US$320 per contract; a quote of 0.05 means US$5.

![Premium and obligation flow between buyer, writer and OCC](images/m02-premium-flow.png "The buyer pays premium; the writer receives it and takes on the obligation. OCC stands between them once the trade clears.")

## Opening and closing transactions

Every options order is either **opening** or **closing**, and your broker's ticket will ask which:

| Order | What it does |
|---|---|
| **Buy to open** | Creates or adds to a long position (you become a holder) |
| **Sell to open** | Creates or adds to a short position (you become a writer) |
| **Sell to close** | Sells options you already hold, reducing a long position |
| **Buy to close** | Buys back options you previously wrote, cancelling the obligation |

Most listed options are never exercised. Holders usually take profits or cut losses by selling to close, and writers buy to close. OCC nets the positions so that once you have bought back a call you previously wrote, you no longer have any obligation, even though the person who bought your original call still holds theirs. Their contract is now matched against some other writer's position at OCC.

> **Key point.** The opening or closing label tells the market whether a trade creates a new contract, transfers an existing one or removes one. That is what drives open interest.

## Open interest explained

**Open interest** is the total number of option contracts in a particular series that are open (not yet closed out, exercised or expired) at the end of a trading day. It is published by OCC and the exchanges each morning, based on the previous day's activity.

Open interest is different from **volume**, which counts every contract traded during the day. A contract traded back and forth ten times adds ten to volume but may not change open interest at all. What changes open interest is the combination of opening and closing on each side of a trade:

| Buyer is... | Seller is... | Effect on open interest |
|---|---|---|
| Opening (buy to open) | Opening (sell to open) | **Rises** by the number of contracts: new contracts created |
| Opening (buy to open) | Closing (sell to close) | **Unchanged**: an existing long position moves to a new holder |
| Closing (buy to close) | Opening (sell to open) | **Unchanged**: an existing short obligation moves to a new writer |
| Closing (buy to close) | Closing (sell to close) | **Falls**: contracts cancelled |

![How open interest changes through a sequence of trades](images/m02-open-interest.png "Five days of trading in one option series: volume counts every contract traded, while open interest rises only when both sides open and falls when both sides close.")

> **Worked example.** Day 1: Ann buys to open 10 contracts from Ben, who sells to open. Volume 10, open interest 10. Day 2: Cara buys to open 5 from Dan, who sells to open. Volume 5, open interest 15. Day 3: Ann sells to close 4 to Eve, who buys to open. Volume 4, open interest still 15 (a long position changed hands). Day 4: Ben buys to close 6 from Ann, who sells to close her last 6. Volume 6, open interest 9. Day 5: no trades. Volume 0, open interest 9.

Traders watch open interest as a measure of **liquidity** and interest in a strike. High open interest usually goes with tighter bid-ask spreads and makes it easier to close a position. It does not tell you whether the open positions are bullish or bearish, because every long contract has a matching short.

## Summary

- A call is the right to buy; a put is the right to sell, at the strike price, until expiry.
- The holder (buyer) pays premium and has rights; the writer (seller) receives premium and has obligations if assigned.
- Premium is quoted per share; multiply by 100 for a standard US equity or ETF option.
- Orders are buy or sell, to open or to close. Open interest rises only when both sides open and falls only when both sides close.

> **Try it.** Using the payoff builder tool, add a long call and then a short call at the same strike and premium. Notice that the two payoff lines are mirror images: every dollar the holder makes, the writer loses, and vice versa (before costs).

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m02-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Payoff diagram builder](../../tools/payoff-builder.html)

## Sources

1. Options Industry Council, *What is an Option?*, <https://www.optionseducation.org/optionsoverview/what-is-an-option> (accessed 17 December 2026).
2. US Securities and Exchange Commission (Investor.gov), *An Introduction to Options: Investor Bulletin*, <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-63> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
