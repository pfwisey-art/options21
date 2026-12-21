# Module 5: Reading an option chain

*Level 1: Foundations · Module 5 of 11 · US listed options · about 16 minutes*

Every column of a US option chain explained, the bid-ask spread as a real trading cost, the mid-price, and the difference between theoretical value and market price.

**Learning objectives.** By the end of this module you will be able to:

- Explain bid, ask, last, volume, open interest, IV and Greeks columns
- Calculate the dollar and percentage cost of the bid-ask spread
- Use the mid-price and limit orders sensibly
- Distinguish a model's theoretical value from the market price

**Watch:** [Reading the chain (animated explainer, 59 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## What an option chain is

An **option chain** (or option matrix) is the table your broker or data provider uses to show every listed series for one underlying and one expiry. Calls are usually on the left, puts on the right, and strikes run down the middle. Learning to read it quickly is the practical skill that unlocks everything else in this course.

![Anatomy of an option chain](images/m05-chain-anatomy.png "An illustrative SPY option chain (prices computed with Black-Scholes for teaching; not live market data). Calls are on the left, puts on the right, strikes in the centre. In-the-money options are shaded.")

## The columns

| Column | What it means | Why it matters |
|---|---|---|
| **Strike** | The exercise price of the series | Sets moneyness |
| **Bid** | The highest price someone is currently willing to pay | The price you can **sell** at immediately |
| **Ask** (offer) | The lowest price someone is currently willing to sell at | The price you can **buy** at immediately |
| **Last** | Price of the most recent trade | May be hours old in an illiquid series; do not rely on it |
| **Change** | Last price versus the previous close | |
| **Volume** | Contracts traded today | Activity today |
| **Open interest (OI)** | Contracts open at the end of the previous day | Depth of interest; see Module 2 |
| **Implied volatility (IV)** | The volatility that, plugged into a pricing model, gives the option's market price | The market's expected movement, in annualised % terms (Level 2) |
| **Delta** | How much the option price changes for a US$1 move in the underlying; roughly the probability of finishing in the money | The most-used Greek (Level 3) |
| **Gamma, theta, vega** | Rate of change of delta; time decay per day; sensitivity to a 1-point change in IV | Level 3 |

Most platforms let you choose which columns to show, how many strikes to display, and whether to show calls and puts side by side or stacked. The quoted prices are per share: multiply by 100 for the contract value.

US option quotes come from all the US options exchanges and are consolidated by the **Options Price Reporting Authority (OPRA)**, so the bid and ask you see is normally the **national best bid and offer (NBBO)** across all venues [1].

## The bid-ask spread is a cost

You buy at the ask and sell at the bid. The difference, the **bid-ask spread**, is paid to the liquidity providers (usually market makers) who quote both sides. It is a real trading cost, as real as commission.

> **Worked example.** A SPY call is quoted 4.10 bid, 4.20 ask. If you buy one contract at the ask and immediately sell it at the bid, you lose 0.10 × 100 = **US$10** even though nothing in the market changed. On a US$420 position that is 2.4% gone on the round trip. A thinly traded stock option quoted 1.60 bid, 2.00 ask would cost US$40 on a US$200 position, or 20%.

Options have much wider percentage spreads than the underlying shares, especially in low-priced, far-out-of-the-money or illiquid series. Spreads are constrained by minimum price increments: in the **Penny Interval Program**, options trade in **1-cent** increments below US$3.00 and **5-cent** increments at US$3.00 and above; other classes trade in 5-cent increments below US$3.00 and 10-cent increments above [2].

![The cost of crossing the spread](images/m05-spread-cost.png "Round-trip cost of buying at the ask and selling at the bid, as a percentage of the mid-price, for different quotes. Tight, liquid quotes cost a fraction of wide ones.")

## Mid-price and how to use it

The **mid-price** (or mark) is halfway between the bid and the ask: (4.10 + 4.20) ÷ 2 = 4.15. It is a fair estimate of value and is what most platforms use to value your positions. You can try to trade at or near the mid by placing a **limit order** there rather than paying the ask; in liquid series it is often filled, especially if you are patient. Module 8 covers order types.

## Theoretical value versus market price

A pricing model such as Black-Scholes produces a **theoretical value** from the stock price, strike, time, interest rate, dividends and a volatility input. The **market price** is whatever buyers and sellers agree on. When the chain shows implied volatility, it is working backwards: it asks what volatility would make the model price equal the market price.

So if a platform shows a "theo" value different from the market mid, it is usually because the platform's volatility assumption differs from the market's. It does not by itself mean the option is cheap or expensive. Judging that requires comparing implied volatility with your own view of future volatility, which is Level 2 and Level 6 material.

## A checklist for reading a chain

1. **Confirm the underlying, expiry and settlement type.** Is it SPX (cash, European) or SPY (shares, American)? Is it a PM-settled SPXW or an AM-settled SPX?
2. **Find the at-the-money strike.** It is the one nearest the current underlying price; implied volatility and extrinsic value are typically centred there.
3. **Check liquidity:** volume, open interest and the width of the bid-ask spread. Prefer series with tight spreads and solid open interest.
4. **Read the price per share and convert to dollars per contract.**
5. **Note implied volatility and delta** to gauge what the market is pricing.

![Volume and open interest by strike](images/m05-volume-oi.png "An illustrative distribution of open interest and volume by strike: liquidity clusters near the money and at round-number strikes.")

> **Try it.** Open the option chain explorer tool. Set the underlying to US$600 and implied volatility to 18%. Find the at-the-money strike, then compare the bid-ask spread in dollars and in percentage terms for a call 5% out of the money and a call 5% in the money.

## Summary

- An option chain lists every strike for one expiry: calls on one side, puts on the other.
- Buy at the ask, sell at the bid. The spread is a cost; the mid-price is a fair estimate of value.
- Last price can be stale. Volume shows today's activity; open interest shows depth.
- Implied volatility is the volatility implied by the market price; a model's theoretical value is only as good as its inputs.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Option chain explorer](../../tools/option-chain-explorer.html)

## Sources

1. Options Price Reporting Authority, *OPRA FAQs*, <https://www.opraplan.com/faqs> (accessed 17 December 2026).
2. Cboe Global Markets, *Penny Interval Program, effective 1 July 2020*, <https://cdn.cboe.com/resources/product_update/2020/Penny-Interval-Program-.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
