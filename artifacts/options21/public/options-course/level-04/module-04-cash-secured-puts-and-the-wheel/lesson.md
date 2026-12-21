# Module 4: Cash-secured puts and the wheel

*Level 4: Single-leg and stock-plus-option strategies · Module 4 of 7 · US listed options · about 20 minutes*

Selling puts to buy stock below the market, the wheel cycle of puts, assignment and covered calls, and the hidden risks of the wheel in a falling market.

**Learning objectives.** By the end of this module you will be able to:

- Explain how a cash-secured put works and calculate its effective purchase price
- Compare a cash-secured put with buying shares or placing a limit order
- Run the wheel cycle of puts, assignment and covered calls
- Identify the hidden risks of the wheel in a falling market

**Watch:** [Cash-secured puts and the wheel (animated explainer, 69 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## How a cash-secured put works

A **cash-secured put** is a short put backed by enough cash to buy the shares if you are assigned. The OIC describes it as primarily a stock-acquisition strategy for a price-sensitive investor: unlike a naked put writer whose only goal is premium, the cash-secured writer actually wants to own the stock at the right price [1].

The writer has two outcomes at expiry:

- **The stock is above the strike.** The put expires worthless and you keep the premium.
- **The stock is below the strike.** You are assigned and buy 100 shares at the strike. Your **effective purchase price** is the strike less the premium received [2].

In a cash account, exchange rules require you to deposit cash equal to the full exercise price before selling the put, which is why there is never a margin call [3].

## A worked example

XYZ trades at US$100. You would be happy to own it at US$95. Sell one 30-day XYZ 95 put for 0.90 (US$90), and set aside the remaining US$9,410 (US$9,500 less the premium). IV is 25%; prices are Black-Scholes values, not market data.

![Cash-secured put payoff](images/m04-csp-payoff.png "Short 95 put with cash set aside. Above US$95 you keep the premium; below it the position loses as shares would, from an effective price of 94.10.")

- **If XYZ stays above US$95:** you keep 0.90 per share, a 0.96% return on the cash at risk for the month (about 12% a year if repeated, which is not a forecast).
- **If XYZ falls to US$90:** you buy 100 shares at US$95. Your effective cost is 94.10, about 5.9% below the price when you started, but the shares are already showing a paper loss.
- **Break-even:** 94.10. **Maximum loss:** 94.10 × 100 if XYZ goes to zero, the same risk as owning the shares from that price.

> **Key point.** A cash-secured put and a covered call at the same strike have almost the same payoff. Both are long stock exposure with the upside sold. That equivalence comes from put-call parity, covered in Module 6.

## Cash-secured put versus buying now or a limit order

![Three ways to buy XYZ](images/m04-csp-vs-stock.png "Buying shares now (dashed) gains on a rally and loses on a fall. A limit order at US$95 (dotted) only fills if the price gets there. The cash-secured put (gold) earns the premium either way, but misses any rally above US$95 plus the premium.")

Compared with buying now, the put gives a lower entry and some income, but it misses rallies. Compared with a resting limit order at US$95, the put pays you 0.90 for waiting; the cost is that you are committed to buying even if the stock collapses straight through 95 to 70, whereas a limit order could be cancelled.

Cboe's **PUT** index tracks a strategy that sells at-the-money S&P 500 puts each month, fully collateralised by Treasury bills: a cash-secured put programme on the index [4]. It is the benchmark to compare against.

## The wheel

The **wheel** chains cash-secured puts and covered calls into a cycle:

![The wheel cycle](images/m04-wheel-cycle.png "Sell puts until assigned, then sell covered calls on the shares until they are called away, then return to selling puts.")

1. Sell a cash-secured put. If it expires worthless, sell another.
2. When assigned, you own 100 shares.
3. Sell covered calls, usually at or above your cost. If they expire worthless, sell another.
4. When the shares are called away, you are back in cash. Return to step 1.

Its appeal is that every month collects a premium, so it feels like steady income. Its risks are less obvious.

## The hidden risks in a falling market

Here is the wheel on a hypothetical XYZ that falls from US$100 to US$77 over five months and then partly recovers to US$83. Puts are sold 5% out of the money; once assigned, calls are sold at the cost basis or 5% out of the money, whichever is higher. Premiums are Black-Scholes values at IV 30%.

| Month | Trade | Premium | XYZ at expiry | Result |
|---|---|---|---|---|
| 1 | Sell 95 put | 1.33 | US$98 | expired |
| 2 | Sell 93 put | 1.28 | US$90 | assigned at 93 |
| 3 | Sell 94 call | 1.64 | US$84 | expired |
| 4 | Sell 93 call | 0.48 | US$80 | expired |
| 5 | Sell 93 call | 0.13 | US$77 | expired |
| 6 | Sell 93 call | 0.04 | US$79 | expired |
| 7 | Sell 93 call | 0.09 | US$83 | expired |

![The wheel in a falling market](images/m04-wheel-falling.png "Cumulative P&L of the wheel (gold) against buying and holding 100 shares (grey). The wheel collected US$499 in premium but still finished at -US$501 against -US$1,700 for buy and hold.")

Three lessons:

- **The shares carry the risk.** After assignment you own a falling stock. The premium, US$499 in total here, cushions but does not prevent a large loss: the wheel's worst point was -US$1,114 against -US$2,300 for buy and hold.
- **Calls at your cost basis pay little.** Once the stock is well below your cost, a call at that strike is far out of the money and earns only cents. Selling calls below cost raises income but risks locking in the loss if the stock rebounds.
- **The upside is capped on the way back.** If the stock recovers sharply, the shares are called away at the strike and you miss the rebound.

> **Warning.** Selling puts during a strong downtrend because the premiums look rich is catching a falling knife with a cushion. High premium means the market expects large moves. Size each put as if you were buying the shares outright, and only on companies you would hold through a bear market.

## Practical points

- **Collateral earns interest.** Cash backing the put is usually held in a US-dollar money market or sweep account at your broker, so the full return is premium plus interest. Check your broker's terms.
- **Early assignment** on a put becomes likely when it is deep in the money with little time value left [2]. You simply buy the shares earlier than expected.
- **Rolling.** If the stock falls but you would rather not own it yet, you can buy back the put and sell a lower, later put for a net credit. Do this only if the new strike is a price you would still pay.

> **Australian note.** Your collateral sits in US dollars, so its value in Australian dollars moves with AUD/USD. If you plan to own the shares long term, that currency exposure is part of the decision. Tax treatment of premiums and assigned shares is general information only; seek advice from a registered tax agent.

> **Try it.** The [covered call and cash-secured put calculator](../tools/income-calculator.html) works out the premium yield, effective purchase price and break-even for any put. The [cash-secured put strategy card](card-cash-secured-put.html) applies the full card to a KO put.

## Summary

- A cash-secured put is a short put backed by the full purchase price in cash, so there is no margin call [3].
- If assigned, the effective price is the strike less the premium [2].
- It is a limit order that pays you to wait, but it commits you to buying even after a collapse.
- The wheel collects premium every cycle but carries the full downside of the shares.
- Only sell puts on stocks you want to own, sized as if buying them; Cboe's PUT index is the benchmark [4].

## Resources

- [Strategy card: Short put / cash-secured put](card-cash-secured-put.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Covered call and cash-secured put calculator](../tools/income-calculator.html)
- [Reg T margin calculator](../tools/margin-calculator.html)

## Sources

1. Options Industry Council, *Cash-Secured Put*, <https://www.optionseducation.org/strategies/all-strategies/cash-secured-put> (accessed 17 December 2026).
2. Options Industry Council, *Exercising Options (early exercise and assignment)*, <https://www.optionseducation.org/optionsoverview/exercising-options> (accessed 17 December 2026).
3. Cboe Global Markets, *Strategy-based Margin: margin requirements for certain options positions (Cboe Rule 10.3)*, <https://www.cboe.com/us/options/strategy_based_margin> (accessed 17 December 2026).
4. Cboe Global Indices, *Cboe S&P 500 PutWrite Index (PUT) methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/PUT_Methodology.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
