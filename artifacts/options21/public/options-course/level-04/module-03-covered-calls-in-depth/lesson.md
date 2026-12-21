# Module 3: Covered calls in depth

*Level 4: Single-leg and stock-plus-option strategies · Module 3 of 7 · US listed options · about 20 minutes*

Choosing the strike by delta (at the money, 2% out of the money, 30-delta), choosing the tenor, rolling up and out, and managing assignment and dividend risk.

**Learning objectives.** By the end of this module you will be able to:

- Choose a covered call strike by moneyness or delta and explain the trade-off
- Compare weekly, monthly and quarterly tenors
- Roll a covered call up and out and calculate the result
- Identify when early assignment ahead of a dividend is likely

**Watch:** [Running a covered call (animated explainer, 71 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## What a covered call is

A **covered call** combines 100 shares with one short call on the same stock. You collect the premium immediately and, in exchange, agree to sell the shares at the strike if the call is exercised. When the shares and the call are bought and sold together it is a **buy-write**; when you sell calls against shares you already own it is an **overwrite** [1].

The position keeps almost all of the downside of owning the shares, cushioned by the premium, and gives up the upside above the strike. That is why the OIC describes the outlook as neutral to mildly bullish [1]. Because the shares cover the obligation, the short call needs no extra margin; only the shares are margined [2].

Throughout this module, XYZ is at US$100, IV is 25% and calls have 30 days to expiry unless stated. Prices are Black-Scholes values, illustrative and not market data.

## Choosing the strike by moneyness or delta

Cboe publishes benchmark indices for three common strike rules on the S&P 500: the **BXM** sells an at-the-money call each month, the **BXY** sells a call 2% out of the money, and the **BXMD** sells the call with a delta closest to 0.30 [3]. Here are the same rules applied to XYZ:

| Strike rule | Strike | Premium | Delta | Max profit at expiry | Break-even | Premium as % of stock |
|---|---|---|---|---|---|---|
| At the money (BXM style) | 100 | 3.02 (US$302) | 0.53 | US$302 | 96.98 | 3.0% |
| 2% out of the money (BXY style) | 102 | 2.13 (US$213) | 0.42 | US$413 | 97.87 | 2.1% |
| 30-delta (BXMD style) | 104 | 1.44 (US$144) | 0.32 | US$544 | 98.56 | 1.4% |

![Covered call strikes compared](images/m03-strike-by-delta.png "Covered calls with three strike rules against simply holding the shares (dashed). The at-the-money version earns the most premium but has no upside; the 104 strike (30-delta) keeps the most upside.")

- **At the money (100 call, 3.02)**: the most income and the biggest cushion, but no upside at all. Assignment is roughly a coin toss.
- **2% out of the money (102 call, 2.13)**: a compromise, keeping the first 2% of any rally.
- **30-delta (104 call, 1.44)**: less income, but the shares can rise to US$104 before being capped, and the chance of assignment is lower.

Research on the BXM is the starting point for judging covered calls. Whaley's study of the index found returns comparable to the S&P 500 with markedly lower volatility over his sample period [4]. Israelov and Nielsen decompose a covered call into three exposures, long the stock, short volatility and a dynamic equity-timing component, and argue that the timing component adds risk without reward, so investors should understand what they are being paid for [5].

> **Key point.** A covered call is not a free income stream. You are selling the stock's best months. In strong bull markets covered calls lag the shares; in flat or mildly falling markets they lead.

## Choosing the tenor

Time value decays fastest close to expiry, so short-dated calls earn more premium per day.

| Tenor | ATM premium | Per contract | Per day | Sold 12 months in a row (approx.) |
|---|---|---|---|---|
| Weekly (7 days) | 1.42 | US$142 | US$20.29 | US$7,404 |
| Monthly (30 days) | 3.02 | US$302 | US$10.07 | US$3,674 |
| Quarterly (91 days) | 5.46 | US$546 | US$6.00 | US$2,190 |

![Premium per day by tenor](images/m03-tenor.png "Weekly at-the-money calls earn the most per day, but require 52 decisions a year, more commissions and spreads, and leave less room to react when the stock gaps.")

The annualised figures are not achievable returns: they assume the stock finishes exactly at the strike every time. In practice weekly writers are frequently assigned or forced to roll after rallies. Monthly calls are a common default; quarterly calls suit investors who want to check the position rarely.

## Rolling up and out

Suppose you bought XYZ at US$100 and sold the 103 call for 1.76. With 10 days left, XYZ has rallied to US$108. The call is now worth 5.37 and the position is capped at US$476.

To **roll up and out**, buy back the 103 call at 5.37 and sell a 45-day 110 call at 3.12, a net debit of 2.25 per share. The new cap is 110, so the maximum profit at the new expiry becomes **US$951** (shares from 100 to 110, plus both premiums, less the buy-back).

![Rolling up and out](images/m03-roll-up-out.png "Total P&L since entry before the roll (red, capped at 103) and after rolling to the 110 call (green). Rolling raises the cap in exchange for a later expiry and, here, a net cash flow of -US$225.")

Rolling is a new trade decision, not a rescue. Ask whether you would write the new call if you were starting today. If the answer is no, let the shares be called away and take the capped profit. Rolling down (to a lower strike after a fall) collects more premium but risks locking in a loss if the stock rebounds above the new strike.

## Assignment and dividend risk

A covered call writer can be assigned at any time, because US equity options are American style. In practice, early exercise of calls is rare except just before an **ex-dividend date**. The OIC notes that call owners may exercise early to receive a dividend and that writers should expect early assignment when a call is well in the money with a sizeable dividend approaching [6].

The test traders use: if the time value remaining in an in-the-money call is less than the dividend, the holder gains by exercising the day before the ex-date.

> **Worked example.** XYZ is at US$108 and pays a US$0.80 dividend tomorrow. Your 100 call has three days left and is worth 8.03, which is US$8.00 of intrinsic value plus only 0.03 of time value. The holder gains by exercising tonight to collect the dividend, so expect your shares to be called away and the dividend to go to the call holder.

![Dividend and early assignment](images/m03-dividend-risk.png "Time value left in calls on XYZ at US$108 with three days to expiry, against a US$0.80 dividend. Deep in-the-money strikes (red zone) have less time value than the dividend, so early exercise is likely.")

If you want to keep the shares, buy back or roll the call before the ex-dividend date. If you are happy to sell, early assignment simply ends the trade a few days early, at the maximum profit.

> **Australian note.** For an Australian investor holding US shares through a US broker, premium is received in US dollars and assignment is a disposal of the shares, which can be a capital gains tax event. The tax treatment of option premiums depends on your circumstances; this is general information only, so speak with a registered tax agent. The US regulatory, tax and practical module covers the general points, including W-8BEN.

## Placing the order

On US exchanges a buy-write can be entered as a single **stock-option order**, which executes the share purchase and the call sale together at a net price on the complex order book [7]. Entering both legs at once avoids **legging risk**, where the stock moves between your two orders. On an existing holding, an overwrite is a simple sell-to-open call order.

> **Try it.** The [covered call and cash-secured put calculator](../tools/income-calculator.html) shows the premium yield, annualised return if unchanged, return if assigned and break-even for any stock price, strike and premium. The [covered call strategy card](card-covered-call.html) works through a SPY buy-write.

## Summary

- A covered call keeps the shares' downside, cushioned by the premium, and caps the upside at the strike [1].
- Strike rules mirror Cboe's BXM (at the money), BXY (2% out of the money) and BXMD (30-delta) benchmarks [3].
- Short tenors earn more per day but need more trades and leave less room to react.
- Roll up and out only if you would write the new call from scratch.
- Expect early assignment when an in-the-money call's time value is below an upcoming dividend [6].

## Resources

- [Strategy card: Covered call (buy-write or overwrite)](card-covered-call.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Covered call and cash-secured put calculator](../tools/income-calculator.html)
- [Payoff diagram builder](../../tools/payoff-builder.html)

## Sources

1. Options Industry Council, *Covered Call (Buy/Write)*, <https://www.optionseducation.org/strategies/all-strategies/covered-call-buy-write> (accessed 17 December 2026).
2. Cboe Global Markets, *Strategy-based Margin: margin requirements for certain options positions (Cboe Rule 10.3)*, <https://www.cboe.com/us/options/strategy_based_margin> (accessed 17 December 2026).
3. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXY, BXMD)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
4. Robert E. Whaley, Journal of Derivatives 10(2), *Return and Risk of CBOE Buy Write Monthly Index (2002)*, <https://doi.org/10.3905/jod.2002.319194> (accessed 17 December 2026).
5. Roni Israelov and Lars N. Nielsen, Financial Analysts Journal 71(6), *Covered Calls Uncovered (2015)*, <https://doi.org/10.2469/faj.v71.n6.1> (accessed 17 December 2026).
6. Options Industry Council, *Exercising Options (early exercise and assignment)*, <https://www.optionseducation.org/optionsoverview/exercising-options> (accessed 17 December 2026).
7. Cboe Global Markets, *Cboe Titanium US Options Complex Book Process: order book matching*, <https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-titanium-u.s.-options-complex-book-process/order-book-matching> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
