# Module 6: Liquidity and execution

*Level 9: Trade management, margin and risk · Module 6 of 9 · US listed options · about 16 minutes*

How bid-ask spreads, open interest, NBBO routing and complex order books affect real-world returns — and how to work limit orders without giving away your edge.

**Learning objectives.** By the end of this module you will be able to:

- Measure the annualised dollar drag of bid-ask slippage across monthly and weekly strategies
- Distinguish open interest, daily volume and NBBO spread width when screening chains
- Use multi-leg complex limit orders to eliminate leg-in risk
- Apply a patient mid-price limit order routine and avoid market stops

**Watch:** [Liquidity and execution (animated explainer, 42 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Why execution is part of your edge

Academic studies and strategy back-tests almost always assume fills at the exact mid-price with zero commissions. Live trading is different. Every time you open, close or roll an option, you face two transaction costs:

1. **Explicit fees:** broker commissions, exchange fees and regulatory fees (often US$0.50–$1.00 per contract).
2. **Implicit slippage:** the cost of crossing part or all of the **bid-ask spread** between the National Best Bid and Offer (**NBBO**) across the 17+ US options exchanges [1].

On a thin chain, implicit slippage is routinely **5 to 20 times larger** than the brokerage commission.

## How slippage compounds with roll frequency

![Slippage compounds silently with roll frequency](images/m06-slippage.png "Annual round-trip slippage per single contract across spread widths for monthly (12x/yr) vs weekly (52x/yr) rolls.")

Assume you pay half the bid-ask spread on entry and half on exit (one full spread per round trip):
- On a **$0.02** SPY spread rolled monthly (12x/yr), annual slippage is only **US$24** per contract.
- On a **$0.25** single-stock spread rolled weekly (52x/yr), annual slippage reaches **US$1,300** per contract — easily consuming the entire expected return of a small credit spread!

> **Key point.** Before entering any trade, divide the bid-ask spread by the option's mid-price (or by the credit of a spread). If the bid-ask spread is more than 5%–10% of the credit you are trying to collect, pass on the trade or move to a more liquid underlying.

## Screening for liquidity: three metrics

![Practical options liquidity tiers](images/m06-liquidity-tiers.png "Screen underlyings and strikes into liquidity tiers before committing capital.")

1. **Bid-ask spread width (most important).** Look for $0.01–$0.05 on penny-increment ETFs (SPY, QQQ, IWM) and tight percentage spreads on SPX and major stocks.
2. **Daily volume.** Shows active market-maker competition *today*. High open interest with zero daily volume can still have stale, wide quotes.
3. **Open interest (OI).** Total open contracts at that strike and expiry. Prefer strikes with hundreds or thousands of contracts of OI, and stick to standard monthly expirations (third Friday) when trading less active stocks — weekly expirations concentrate liquidity only in the biggest names.

## Complex Order Books and atomic multi-leg orders

When trading a vertical spread, iron condor, collar or calendar roll, **never "leg in"** by buying one leg and waiting to sell the other (unless your plan explicitly calls for directional timing). If the underlying jumps while you hold only one leg, you take unhedged directional risk.

Instead, submit the entire spread as a single **net-price complex limit order**. US exchanges such as Cboe operate dedicated **Complex Order Books (COB)** and **Complex Order Auctions (COA)** where market makers compete to fill the entire package at a single net debit or credit, often inside the sum of the individual leg spreads [2].

## Working a limit order cleanly

![Working a limit order near the mid-price](images/m06-order-flow.png "A disciplined three-step routine for getting fair fills without chasing.")

1. **Start at the midpoint** (or slightly better than mid on wide spreads). Give market makers 30 to 60 seconds to respond.
2. **Walk the price in small increments** ($0.01 on penny names, $0.05 on SPX) if unfilled. Stop walking at your pre-planned worst acceptable price — if the market will not fill you there, cancel and wait.
3. **Avoid the first 10–15 minutes after the 9:30 am ET open.** Bid-ask spreads are widest right at the open while market makers calibrate opening stock prices and implied volatilities. Liquidity is usually cleanest between 9:45 am and 3:45 pm ET.
4. **Never use market orders or resting market stop orders on options.** A brief liquidity vacuum can fill a market stop $0.50–$2.00 away from fair value. Use underlying-price alerts or mid-price alerts, then exit with a **marketable limit order** (a limit order priced near the current bid/ask with a hard worst-price cap).

> **Australian note.** Because 9:45 am ET is 9:45 pm–10:45 pm AWST in Perth, Australian traders who place Good-Til-Cancelled (GTC) profit-taking limit orders (e.g., close a credit spread at 50% of initial credit) let the US complex order book fill their winners automatically overnight without staying awake.

## Worked example: why crossing the spread erodes a credit strategy

Consider an illustrative trader running a 10-contract monthly put credit spread on a Tier-2 stock where each spread has a **$0.15** bid-ask width (bid $1.35 / ask $1.50, mid $1.425).
- **Market-order trader:** Sells at the $1.35 bid and later buys back at the ask, paying $0.15 per spread round-trip. Across 10 contracts × 12 months, implicit slippage totals **US$1,800 per year** — before commissions.
- **Patient limit-order trader:** Starts complex limit orders at mid ($1.425) and concedes at most $0.02–$0.03 per spread ($0.05 round-trip). Annual slippage drops to **US$600**, saving **US$1,200 per year** with the exact same market view and risk.

## Liquidity dries up during market stress

Remember that liquidity is not constant. During sudden sell-offs (such as February 2018, March 2020 or August 2024), market makers widen quotes across every chain — even on Tier-1 ETFs — to protect themselves against rapid price gaps. Positions in Tier-3 single stocks can temporarily show $1.00–$3.00 bid-ask spreads right when you urgently want to exit. Sticking to Tier-1 and Tier-2 underlyings is therefore a risk-management decision as much as a cost-saving one.

## Summary

- Implicit bid-ask slippage is usually far larger than brokerage commissions and compounds rapidly on weekly rolls.
- Screen chains by bid-ask spread width first, supported by daily volume and open interest.
- Always submit multi-leg trades and rolls as atomic net-price complex limit orders.
- Start limit orders at the mid-price, avoid the noisy first 15 minutes of the session, and never use market orders or resting market stops on options.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. U.S. Securities and Exchange Commission, *Rule 611 of Regulation NMS and Options Order Protection (NBBO)*, <https://www.sec.gov/marketstructure> (accessed 18 December 2026).
2. Cboe Options Exchange, *Complex Order Book (COB) and Complex Order Auction (COA) Overview*, <https://www.cboe.com/us/options/trading/> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
