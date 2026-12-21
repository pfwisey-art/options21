# Module 6: Exposure management and rebalancing

*Level 8: Options in investment portfolios · Module 6 of 11 · US listed options · about 17 minutes*

Changing a portfolio's equity exposure temporarily with synthetics and index options instead of selling shares, and using calls and puts as paid resting orders to exit and enter at target prices.

**Learning objectives.** By the end of this module you will be able to:

- Build a synthetic short or long to change exposure temporarily
- Choose between SPY and SPX or XSP options for exposure changes
- Use covered calls to exit and cash-secured puts to enter at target prices
- Plan the unwind of a temporary exposure change

**Watch:** [Turning exposure up and down (animated explainer, 71 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Changing exposure without selling

Portfolios need to change their market exposure for reasons that have nothing to do with the merits of the holdings: an approaching event, cash needed in two months, a rebalancing date, or a manager who has become nervous but does not want to sell long-held shares and realise a capital gain. Selling and later buying back costs commissions, bid-ask spreads and possibly tax. Options can change exposure faster, more cheaply and reversibly.

The tool is the **synthetic position**. By put-call parity, a long call and a short put at the same strike and expiry behave like long stock; a short call and a long put behave like short stock [1][2]. A **synthetic short** added to a share holding cancels part of its exposure.

## A synthetic short on SPY

> **Worked example.** An investor holds 2,000 SPY shares at US$680 (US$1.36 million, illustrative, not market data) and wants half the market exposure for the next 60 days. Instead of selling 1,000 shares, they:
>
> - **sell ten 60-day SPY 680 calls** at 18.03 (receiving US$18,030), and
> - **buy ten 60-day SPY 680 puts** at 14.92 (paying US$14,920),
>
> a net credit of 3.11 a share, or **US$3,110** (Black-Scholes at IV 15%, r 3.9%, dividend yield 1.1%). The positive net credit reflects interest less dividends over 60 days, the same carry an investor would earn by selling the shares and holding cash. Whatever SPY does, the 1,000 "hedged" shares plus the synthetic short are worth 680 × 1,000 plus the credit at expiry. The profit-and-loss slope of the whole holding halves.

![Halving exposure without selling](images/m06-synthetic.png "2,000 SPY shares alone, and with a synthetic short (short call, long put at 680) on 1,000 shares. The combined line rises and falls at half the rate of the unhedged holding.")

To unwind, buy back the calls and sell the puts before expiry, or let them expire: at expiry, either the puts are exercised (shares delivered at 680) or the calls are assigned (shares called away at 680). If the intention is to keep the shares, close the options before expiry.

> **Warning.** The short SPY calls are American-style. If they are deep in the money before an ex-dividend date, they may be assigned early and the shares called away. Watch the calendar or use European-style index options.

## SPY or SPX and XSP

| | SPY options | SPX / XSP options |
|---|---|---|
| Match to an SPY holding | Exact | Close; size SPX at US$100 x index, XSP at US$100 x index/10 |
| Match to a stock portfolio | Beta-weighted | Beta-weighted |
| Exercise style | American (early assignment possible) | European (no early assignment) [3] |
| Settlement | Delivery of SPY shares | Cash [4] |
| Margin on the short call | Covered if SPY is held | Treated as uncovered under strategy-based margin [5] |

For a diversified share portfolio, size an index synthetic on the beta-weighted value, exactly as in Module 4. A US$1,000,000 portfolio with beta 1.15 cut by half needs a synthetic short on US$575,000 of exposure: 575,000 ÷ 69,741 = 8.2, so 8 XSP contracts at the index level of 6,974.08.

## Adding exposure: synthetic longs and calls

The reverse also works. An investor expecting US$500,000 from a property settlement in six weeks, who wants market exposure now, can buy calls (limited risk) or a synthetic long (buy call, sell put, close to share-like exposure). The rule from Module 5 applies with extra force: the cash to pay for the exposure must be certain to arrive, or the position is leverage.

## Calls and puts as paid resting orders

Options can also implement a rebalancing plan at chosen prices.

- **Selling calls to exit at a target price.** An investor who would sell a holding at a target writes calls at that strike. If the price reaches it, the shares are sold at the strike plus the premium; if not, the premium is kept.
- **Selling puts to enter at a target price.** As in Module 3, an investor who would buy at a lower price writes cash-secured puts at that strike.

> **Worked example.** An investor owns 500 NVDA shares at US$180 (illustrative) and would trim the holding at US$200. They sell five 30-day NVDA 200 calls at **2.51** (US$1,255) when implied volatility is 42%; each call has a delta of about 0.21. If NVDA closes above 200 at expiry, the shares are called away at an effective price of **US$202.51**. If not, they keep US$1,255 and can write again. The cost: if NVDA jumps to US$240 on news, they still sell at 202.51.

![Selling calls to exit at a target price](images/m06-exit-call.png "500 NVDA shares with five 200 calls written against them. Above the target price the shares are sold at 202.51; below it, the premium cushions any fall slightly.")

Combining the two builds a rules-based rebalancing program: calls written on overweight holdings at their trim prices, puts written on underweight holdings at their add prices, all secured by shares and cash already in the portfolio.

![Ways to change equity exposure](images/m06-methods.png "Each method changes exposure with a different precision, cost and time horizon.")

## Writing the unwind into the plan

A temporary change that is never unwound becomes a permanent change nobody decided on. Each exposure change in the overlay policy needs:

1. **The reason** and the **end date** or event that ends it.
2. **The size**, in beta-weighted dollars and as a percentage of the portfolio.
3. **The instrument** and strike rule (at the money for synthetics).
4. **The unwind method**: close before expiry, or allow delivery.
5. **The margin** it uses and where the cash comes from if the market moves against the short leg.

> **Australian note.** One reason Australian investors use synthetics instead of selling is to avoid crystallising a capital gain. Australian tax law has specific rules for options and for arrangements that substantially reduce the risk of an asset held, and the treatment of each option leg can differ from the shares. Get advice from a registered tax agent before using options to defer a sale.

## Summary

- A synthetic short (short call, long put) cuts exposure without selling shares; a synthetic long adds it.
- SPY options match an SPY holding exactly; SPX and XSP are European and cash-settled and are sized by beta.
- Calls written at a target sale price and puts at a target buy price act as paid resting orders.
- American-style short calls can be assigned early, especially before ex-dividend dates.
- Every temporary change needs a reason, a size, an end date and a written unwind plan.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. Lawrence G. McMillan, *Options as a Strategic Investment, 5th edition (Prentice Hall Press, 2012)*, <https://www.optionstrategist.com/products/options-as-a-strategic-investment> (accessed 17 December 2026).
3. Cboe Global Markets, *SPX Index Options fact sheet (comparison of S&P 500 option products)*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).
4. Cboe Global Markets, *XSP Index Options fact sheet*, <https://cdn.cboe.com/resources/xsp/XSP_Options_Fact_Sheet.pdf> (accessed 17 December 2026).
5. Cboe Global Markets, *Strategy-based Margin (Cboe Rule 10.3 summary)*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
