# Module 3: Put-call parity and synthetics

*Level 2: Pricing and volatility · Module 3 of 11 · US listed options · about 17 minutes*

The equation that ties calls, puts and the stock together, the six synthetic positions it creates, and conversions, reversals and box spreads as parity at work.

**Learning objectives.** By the end of this module you will be able to:

- State put-call parity for European options and the inequality for American options
- Build any of call, put or stock synthetically from the other two
- Calculate the implied financing rate of a conversion or reversal
- Price a box spread as a zero-coupon loan and explain its risks

**Watch:** [Parity: call minus put equals stock (animated explainer, 62 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## One equation links calls, puts and the stock

**Put-call parity** is the most useful relationship in options. For European options on a non-dividend stock, with the same strike K and expiry T [1][2]:

**C − P = S − K·e^(−rT)**

In words: a long call plus a short put at the same strike behaves exactly like owning the stock with a loan of the strike's present value. At expiry, if the stock is above K, the call is worth S − K and the put is worthless; if it is below K, the call is worthless and the short put costs you K − S. Either way the pair is worth **S − K**, exactly like stock bought at K.

> **Worked example.** Our reference XYZ options (S = 100, K = 100, 60 days, 4% rate) are worth 4.36 for the call and 3.71 for the put. C − P = 0.65. The right-hand side is 100 − 100 × e^(−0.04 × 60/365) = 0.66. The one-cent gap is rounding; at full precision the two sides are equal, as they must be under Black-Scholes.

With dividends, subtract their present value from the stock: **C − P = S − PV(dividends) − K·e^(−rT)**. A hard-to-borrow stock behaves the same way, with borrow cost playing the role of the dividend, which is why its puts look rich relative to calls [2].

![Synthetic long stock](images/m03-synthetic-stock.png "At expiry, a long XYZ 100 call plus a short 100 put (net cost 0.65) has the same straight-line P&L as 100 shares bought at 100.65. The small offset is the interest earned on not paying for the shares today.")

## The American version is an inequality

Early exercise breaks exact parity for American options. For a non-dividend stock the bounds become [2]:

**S − K ≤ C − P ≤ S − K·e^(−rT)**

For SPY or AAPL options the gap between the bounds is usually small for short-dated contracts, so traders still use parity as a check. For European index options such as SPX, parity holds as an equality (adjusted for the index dividends), which is why SPX prices are used to infer the market's forward price, as you will see in the VIX calculation in Module 11 [3].

## Synthetics: building any position from the other two

Rearranging the parity equation gives six **synthetic** positions. Each synthetic has the same expiry P&L as the real thing, apart from the interest and dividend terms:

| Position | Synthetic equivalent |
|---|---|
| Long stock | Long call + short put (same strike) |
| Short stock | Short call + long put |
| Long call | Long stock + long put (a protective put) |
| Short call | Short stock + short put |
| Long put | Short stock + long call |
| Short put | Long stock + short call (a covered call) |

The last row explains a famous fact: a **covered call** and a **short put** at the same strike have the same risk profile. Level 4 builds on this directly. Synthetics also let you get the same exposure when one leg is illiquid, or when the synthetic is cheaper after commissions, margin and the bid-ask spread.

## Conversions and reversals: parity in action

A **conversion** is long stock, long put, short call (all at the same strike and expiry). It is the real stock against a synthetic short, so its value at expiry is exactly K whatever happens. A **reversal** (or reverse conversion) is the opposite: short stock, short put, long call. Market makers use them to lock in small, nearly riskless spreads and to lay off risk [4].

The test of whether a conversion is worth doing is its **implied financing rate**.

> **Worked example (illustrative quotes).** XYZ is quoted 99.98 / 100.02. The 60-day 100 call is 4.30 / 4.40 and the 100 put is 3.60 / 3.70. A conversion buys the stock at 100.02, buys the put at 3.70 and sells the call at 4.30: net cost **US$99.42** per share. At expiry it is worth exactly US$100.00. The gain of 0.58 over 60 days is an annualised rate of ln(100 / 99.42) ÷ (60/365) = **3.54%**. If you can borrow at 4%, the conversion loses money after financing, so there is no arbitrage. That is what you will usually find: prices sit inside the bid-ask band that parity allows.

![Conversion P&L at expiry](images/m03-conversion.png "The three legs of a conversion (long stock, long put, short call) combine into a flat line: the position is worth the 100 strike at every share price, so its return is a financing rate, not a bet on direction.")

Hidden risks remain even in a "riskless" conversion: early assignment of the short call before a dividend, **pin risk** if the stock closes right at the strike and you are not sure whether you will be assigned, and changes in borrow cost on the short-stock side of a reversal.

## Box spreads: lending and borrowing with options

A **box spread** combines a conversion at one strike with a reversal at another, so the stock legs cancel. A long box is a bull call spread plus a bear put spread at the same two strikes (long K1 call, short K2 call, long K2 put, short K1 put). At expiry it is always worth K2 − K1. Its price today is therefore the present value of that amount, and the box is in effect a zero-coupon loan.

> **Worked example.** With SPX near 6,960, a 6,900/7,000 box expiring in 90 days pays 100 index points at expiry, or US$10,000 with the US$100 multiplier. Discounting at a 4.39% rate gives a fair price of about **98.92 points (US$9,892)** [5]. Buying the box lends US$9,892 for 90 days; selling it borrows. SPX options are European and cash-settled, which removes the early-assignment risk that makes boxes on American-style stock options dangerous [6].

![Box spread payoff](images/m03-box.png "The four legs of an SPX 6,900/7,000 box. The individual payoffs (thin lines) cancel into a flat payoff of 100 points (US$10,000) at every index level.")

> **Warning.** Boxes on American-style stock or ETF options can be assigned early, turning a "riskless" loan into an unexpected stock position. Retail traders have suffered large losses this way. Use European-style index options if you use boxes at all.

> **Try it.** In the pricer, enter the reference option and open the parity check. Change the dividend yield and watch the call minus put shift by the present value of the dividends.

## Summary

- Put-call parity: C − P = S − K·e^(−rT) for European options on a non-dividend stock; subtract the present value of dividends when they exist.
- For American options parity becomes an inequality, S − K ≤ C − P ≤ S − K·e^(−rT), but it remains a powerful check.
- Any of call, put or stock can be built synthetically from the other two; a covered call equals a short put at the same strike.
- Conversions, reversals and boxes lock in a financing rate; compare their implied rate with your own borrowing or lending rate.
- Use European-style index options for boxes to avoid early-assignment risk.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-Scholes and binomial pricer (put-call parity check)](../tools/bs-binomial-pricer.html)

## Sources

1. Hans R. Stoll, *The Relationship Between Put and Call Option Prices, Journal of Finance 24(5), 1969*, <https://doi.org/10.1111/j.1540-6261.1969.tb00395.x> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe Volatility Index (VIX) Mathematics Methodology*, <https://cdn.cboe.com/resources/vix/VIX_Methodology.pdf> (accessed 17 December 2026).
4. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://search.worldcat.org/title/Option-volatility-and-pricing-:-advanced-trading-strategies-and-techniques/oclc/884631034> (accessed 17 December 2026).
5. US Department of the Treasury, *Daily Treasury Bill Rates (2026)*, <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_bill_rates&field_tdr_date_value=2026> (accessed 17 December 2026).
6. Cboe Global Markets, *SPX Index Options fact sheet*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
