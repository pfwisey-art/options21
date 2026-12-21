# Module 6: Synthetics and stock replacement

*Level 4: Single-leg and stock-plus-option strategies · Module 6 of 7 · US listed options · about 32 minutes*

Put-call parity in practice, synthetic long and short stock, deep in-the-money calls versus shares, LEAPS, and the US substitutes for the ASX LEPO.

**Learning objectives.** By the end of this module you will be able to:

- State put-call parity and build synthetic long and short stock
- Compare deep in-the-money calls with buying shares, including capital, decay and dividends
- Explain LEAPS and their margin treatment
- Describe the US alternatives to the ASX LEPO

**Watch:** [Rebuilding shares with options (animated explainer, 73 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## Put-call parity in practice

**Put-call parity** links the prices of a call and a put with the same strike and expiry. For a non-dividend-paying stock and European-style options:

**Call − Put = Stock − Strike × e^(−rT)**

In words: a long call plus a short put at the same strike behaves like owning the shares and borrowing the present value of the strike [1]. Level 2 derives the relationship; this module puts it to work. US equity options are American style, so parity holds as a narrow band rather than an exact equality, and dividends shift it (the call is cheaper and the put dearer by roughly the present value of dividends before expiry).

> **Worked example.** XYZ at US$100, 60 days, IV 25%, rate 4%. The 100 call is 4.36 and the 100 put is 3.71. The difference, 0.65, matches the interest on US$100 for 60 days, 0.66 (to rounding). Prices are Black-Scholes values, illustrative and not market data.

## Synthetic long and short stock

**Synthetic long stock** = buy a call and sell a put at the same strike and expiry [2]. **Synthetic short stock** = sell a call and buy a put [3].

![Synthetic long versus shares](images/m06-parity.png "At expiry, the synthetic long (gold) lies on top of the share position (thick grey), shifted only by the net debit of 0.65.")

How the synthetic differs from the shares:

| | 100 shares | Synthetic long (100 call − 100 put) |
|---|---|---|
| Cash outlay | US$10,000 (or US$5,000 on 50% Reg T margin) | Net debit 0.65 plus margin on the short put |
| Dividends | Received | Not received (priced into the options) |
| Voting rights | Yes | No |
| Expiry | None | Must be rolled or converted to shares |
| Early assignment | Not applicable | Short put can be assigned if deep in the money |

Synthetic short stock lets a trader take a short position without borrowing shares. When a stock is **hard to borrow**, the cost of borrowing shows up in option prices: puts trade above parity and calls below, so the synthetic short is no cheaper than the real one. Persistent deviations from parity are a clue to borrowing pressure. Combining a synthetic with the opposite share position creates **conversions** and **reversals**, the arbitrage structures covered in Level 7.

## Stock replacement with deep in-the-money calls

A **deep in-the-money call** has a delta close to 1, so it moves almost like the shares, while costing only a fraction of their price. **Stock replacement** means holding such a call instead of the shares.

> **Worked example.** Rather than buying 100 XYZ for US$10,000, buy one 180-day 85 call for 17.90 (US$1,790). Its delta is 0.87. Of the 17.90, 15.00 is intrinsic value and only 2.90 is time value. If XYZ rises to US$110 within a month, the call gains about US$876 against US$1,000 for the shares. If XYZ collapses, the most you can lose is US$1,790.

![Stock replacement call](images/m06-replacement.png "Long 85 call bought for 17.90. Above the strike it tracks the shares closely; below it the loss stops at the premium. The T+0 curve is close to a straight line because the delta is high.")

![Capital for 100 shares of exposure](images/m06-capital.png "Capital needed for roughly 100 shares of exposure to XYZ: buying the shares, buying on 50% margin, a 180-day deep in-the-money call, and a 25-month LEAPS call paid in full or on 75% margin.")

### Is the time value worth paying?

The 2.90 of time value is the true cost of the replacement. It buys two things: interest on the cash you did not spend, and protection below the strike. Here the cash saved, US$8,210, earns about 1.60 per share in 180 days at 4%. The rest is the value of the downside protection, which equals the 180-day 85 put (1.24). Parity again: time value in the call ≈ interest on the strike + the put at the same strike.

So a stock replacement call is economically **shares plus a protective put, financed by borrowing**. It is sensible when you want that protection, or when you want to free capital and will genuinely hold the saved cash rather than spend it on more risk.

> **Warning.** Option holders do not receive dividends. On a stock yielding 3%, a year of stock replacement forgoes that income, and the call is priced lower to reflect it. Also note that leverage cuts both ways: if you use the freed capital to buy more calls, you have increased your risk, not replaced the shares.

## LEAPS

**LEAPS** (Long-Term Equity AnticiPation Securities) are long-dated options. OCC describes them as American-style options on stocks and ETFs that have more than 12 months to expiry when listed, otherwise identical to standard options, expiring in January [4]. Cboe lists equity LEAPS up to 39 months ahead [5]. Exercise settles T+1, like other equity options [4].

Long-dated deep in-the-money calls decay slowly. A 25-month XYZ 70 call costs 37.18, with delta 0.92: 30.00 intrinsic and 7.18 time value, about 3.4% of the share price per year.

![Daily time decay](images/m06-decay.png "Daily time decay of one contract with XYZ unchanged at US$100. The deep in-the-money 70 call decays slowly throughout; the at-the-money call decays fastest in its final months.")

**Margin.** Listed options with more than 9 months to expiry can be bought on margin: the initial and maintenance requirement is 75% of their cost or market value. Once 9 months remain the option has no loan value and must be fully paid [6]. For the 70 LEAPS above, 75% is US$2,788.

Practical rules: roll a LEAPS position forward roughly a year before expiry to keep decay low, and expect wider bid-ask spreads than in near-term options, so work orders near the mid-price.

## The ASX LEPO and its US alternatives

On the ASX, a **low exercise price option** (LEPO) is a European-style call with a strike near zero, giving leveraged share exposure on margin. There is no listed equivalent in the US standard equity options market. The closest alternatives are:

- **Deep in-the-money LEAPS**, with strikes well below the share price, as above.
- **FLEX options**, customised exchange-listed options where the strike can be any price in one-cent increments, expiry any business day up to 15 years, and exercise American or European [7]. A very low-strike European FLEX call behaves much like a LEPO. FLEX options are mainly institutional; check whether your broker offers access.
- **Synthetic long stock** (call minus put at the same strike), which, like the LEPO, carries full downside risk and needs margin.

> **Australian note.** Unlike an ASX LEPO, a deep in-the-money US call has a maximum loss equal to the premium, so it cannot generate a margin call once paid for. Long-dated US options are priced in US dollars, so AUD/USD moves affect their value in Australian dollars.

The strategy cards cover a [synthetic long on MSFT](card-synthetic-long.html), a [synthetic short on NVDA](card-synthetic-short.html), an [AAPL stock replacement call](card-stock-replacement.html) and a [deep in-the-money SPY LEAPS call](card-leaps-call.html).

## Summary

- Call − put = stock − present value of the strike: a long call plus a short put is synthetic long stock [1].
- Synthetics carry share-like risk but no dividends; deviations from parity can signal borrowing pressure [3].
- A deep in-the-money call replaces shares with less capital; its time value pays for interest and downside protection.
- LEAPS run up to about 39 months, expire in January, and can be bought on 75% margin while more than 9 months remain [5][6].
- The US has no listed LEPO; deep in-the-money LEAPS and FLEX options are the closest alternatives [7].

## Resources

- [Strategy card: Synthetic long stock](card-synthetic-long.html)
- [Strategy card: Synthetic short stock](card-synthetic-short.html)
- [Strategy card: Stock replacement (deep in-the-money call)](card-stock-replacement.html)
- [Strategy card: Deep in-the-money LEAPS call (US substitute for the ASX LEPO)](card-leaps-call.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Payoff diagram builder](../../tools/payoff-builder.html)
- [Option chain explorer](../../tools/option-chain-explorer.html)

## Sources

1. Options Industry Council, *Put/Call Parity*, <https://www.optionseducation.org/advancedconcepts/put-call-parity> (accessed 17 December 2026).
2. Options Industry Council, *Synthetic Long Stock*, <https://www.optionseducation.org/strategies/all-strategies/synthetic-long-stock> (accessed 17 December 2026).
3. Options Industry Council, *Synthetic Short Stock*, <https://www.optionseducation.org/strategies/all-strategies/synthetic-short-stock> (accessed 17 December 2026).
4. The Options Clearing Corporation, *Long Term Equity Anticipation Securities (LEAPS)*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-and-etf-leaps> (accessed 17 December 2026).
5. Cboe Global Markets, *Equity LEAPS Options product specifications*, <https://www.cboe.com/tradable_products/equity_indices/leaps_options/specifications> (accessed 17 December 2026).
6. Cboe Global Markets, *Strategy-based Margin: margin requirements for certain options positions (Cboe Rule 10.3)*, <https://www.cboe.com/us/options/strategy_based_margin> (accessed 17 December 2026).
7. Cboe Global Markets, *Equity FLEX Options product specifications*, <https://www.cboe.com/tradable_products/equity_indices/flex_options/specifications> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
