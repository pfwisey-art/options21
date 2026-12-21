# Module 6: Expiry payoffs and P&L diagrams

*Level 1: Foundations · Module 6 of 11 · US listed options · about 18 minutes*

The four basic positions, long and short calls and puts, with payoff versus profit, break-evens, maximum profit and loss, and how to draw the diagrams by hand and in a spreadsheet.

**Learning objectives.** By the end of this module you will be able to:

- Distinguish payoff from profit
- Draw the long call, long put, short call and short put diagrams
- Calculate break-even, maximum profit and maximum loss
- Build a payoff table in a spreadsheet

**Watch:** [Building the four payoffs (animated explainer, 67 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Why payoff diagrams matter

A **payoff diagram** shows what a position is worth, or how much it makes or loses, at expiry across a range of underlying prices. It is the single most useful picture in options trading: once you can draw the four basic diagrams in this module, every strategy in later levels is just a combination of them.

The OIC teaches every strategy from these same building blocks [1]. Two terms are often confused:

- **Payoff** (gross payoff) is what the option is worth at expiry, ignoring what you paid: max(S − K, 0) for a call, max(K − S, 0) for a put, times the multiplier.
- **Profit** (P&L) is payoff minus the premium paid, or premium received minus the payoff owed for a writer.

![Payoff versus profit](images/m06-payoff-vs-profit.png "For a long 100 call bought for US$3.20, the payoff line (grey) starts at zero; the profit line (gold) is the same shape shifted down by the US$320 premium.")

In this course the diagrams show **profit and loss at expiry** in dollars per contract, ignoring commissions and fees unless stated.

## The four basic positions

All four examples use the same hypothetical stock, XYZ, trading at **US$100**. The 100-strike call costs **US$3.20** and the 100-strike put costs **US$2.80** (per share), so one contract of each costs US$320 and US$280.

![The four basic payoffs](images/m06-four-payoffs.png "Long call, long put, short call and short put at expiry, each on one contract with a 100 strike.")

### 1. Long call (bullish)

Buy one XYZ 100 call for US$3.20 (US$320).

- **Profit at expiry** = [max(S − 100, 0) − 3.20] × 100
- **Break-even** = strike + premium = 100 + 3.20 = **US$103.20**
- **Maximum loss** = premium paid = **US$320**, if XYZ is at or below US$100 at expiry
- **Maximum profit** = **unlimited** (in theory; the stock price has no upper limit)

At US$110 at expiry the call is worth US$10 (US$1,000), for a profit of US$680. At US$95 it expires worthless and the loss is the full US$320.

![Long call profit and loss](images/m06-long-call.png "Long 100 call bought for US$3.20, with the profit curve today (T+0) and with 22 days left, from Black-Scholes with 45 days to expiry at entry, 21.4% implied volatility and a 3.25% interest rate (the inputs that make the 100 call worth 3.20 and the 100 put 2.80).")

### 2. Long put (bearish)

Buy one XYZ 100 put for US$2.80 (US$280).

- **Profit at expiry** = [max(100 − S, 0) − 2.80] × 100
- **Break-even** = strike − premium = 100 − 2.80 = **US$97.20**
- **Maximum loss** = premium paid = **US$280**, if XYZ is at or above US$100 at expiry
- **Maximum profit** = (strike − premium) × 100 = **US$9,720**, if XYZ falls to zero

![Long put profit and loss](images/m06-long-put.png "Long 100 put bought for US$2.80. The most it can make is if the stock falls to zero.")

### 3. Short call (bearish or neutral)

Write (sell to open) one XYZ 100 call for US$3.20, receiving US$320.

- **Profit at expiry** = [3.20 − max(S − 100, 0)] × 100
- **Break-even** = **US$103.20**
- **Maximum profit** = premium received = **US$320**, if XYZ is at or below US$100
- **Maximum loss** = **unlimited** for an uncovered (naked) call

OCC's *Characteristics and Risks of Standardized Options* warns that the potential loss for an uncovered call writer is unlimited [2]. A writer who owns 100 XYZ shares is **covered**: if assigned, they deliver shares they already own. That is the covered call, taught in Level 4. An uncovered call writer must buy shares at the market price to deliver, and there is no limit to how high that price can go.

![Short call profit and loss](images/m06-short-call.png "Short (written) 100 call for US$3.20. The profit is capped at the premium; the loss is open-ended.")

### 4. Short put (bullish or neutral)

Write one XYZ 100 put for US$2.80, receiving US$280.

- **Profit at expiry** = [2.80 − max(100 − S, 0)] × 100
- **Break-even** = **US$97.20**
- **Maximum profit** = premium received = **US$280**, if XYZ is at or above US$100
- **Maximum loss** = (strike − premium) × 100 = **US$9,720**, if XYZ falls to zero

A put writer with enough cash set aside to buy the shares if assigned is running a **cash-secured put** (Level 4). The risk is the same as owning the stock from US$97.20, but the upside is capped at the premium.

![Short put profit and loss](images/m06-short-put.png "Short (written) 100 put for US$2.80. The writer effectively agrees to buy the stock at US$100, less the premium received.")

## Summary table

| Position | Outlook | Break-even | Max profit | Max loss |
|---|---|---|---|---|
| Long call | Bullish | K + premium | Unlimited | Premium paid |
| Long put | Bearish | K − premium | (K − premium) × 100 | Premium paid |
| Short call | Neutral to bearish | K + premium | Premium received | Unlimited (uncovered) |
| Short put | Neutral to bullish | K − premium | Premium received | (K − premium) × 100 |

> **Key point.** Long and short positions in the same option are exact mirror images. Before costs, the market is zero-sum: every dollar a holder gains at expiry, a writer loses.

## Before expiry: the curved lines

The straight "hockey stick" lines show values **at expiry** only. Before expiry the option still has extrinsic value, so its P&L follows a smooth curve that sits above the expiry line for a long option (and below it for a short option). As time passes the curve sags towards the expiry line, which is time decay in pictures. The long call chart above shows the T+0 (today) and mid-life curves calculated with the Black-Scholes model. Level 3 explains how the Greeks describe that curve.

## Drawing diagrams by hand

1. Draw axes: underlying price at expiry along the bottom, profit and loss up the side, with a zero line.
2. Mark the strike.
3. On the "worthless" side of the strike (below it for a call, above it for a put), draw a flat line at −premium for a long position or +premium for a short position.
4. On the other side, draw a line sloping at 45 degrees (US$100 of P&L per US$1 move for one contract) away from the strike: upwards for long calls, downwards for short calls, and so on.
5. Mark the break-even where the line crosses zero, and label maximum profit and loss.

## Drawing diagrams in a spreadsheet

Set up a column of underlying prices (for example 70 to 130 in steps of 1) in column A. For a long 100 call bought at 3.20, enter in B2:

```
=(MAX(A2-100,0)-3.20)*100
```

For a long put use `=(MAX(100-A2,0)-2.80)*100`; for the short positions multiply by −1. Fill down and insert a line chart. To combine positions, add the columns together. That is exactly how multi-leg strategies are built in later levels, and it is how the payoff builder tool on this site works.

> **Try it.** Use the payoff builder tool to reproduce all four diagrams above, then check the break-evens it calculates against the formulas.

## Summary

- Payoff is the value at expiry; profit is payoff minus premium paid (or premium received minus payoff owed).
- Long call: break-even K + premium, loss limited to premium, unlimited upside. Long put: break-even K − premium, loss limited to premium.
- Short call: profit limited to premium, unlimited risk if uncovered. Short put: profit limited to premium, risk down to zero.
- Before expiry, P&L follows a curve above (long) or below (short) the expiry line.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Payoff diagram builder](../../tools/payoff-builder.html)

## Sources

1. Options Industry Council, *What is an Option?*, <https://www.optionseducation.org/optionsoverview/what-is-an-option> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
