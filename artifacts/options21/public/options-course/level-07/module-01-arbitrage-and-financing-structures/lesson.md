# Module 1: Arbitrage and financing structures

*Level 7: Advanced and specialist structures · Module 1 of 10 · US listed options · about 17 minutes*

Put-call parity binds every option chain to the risk-free rate and dividends. Conversions, reversals, box spreads and jelly rolls isolate financing and carry, and show why retail traders rarely capture pure arbitrage.

**Learning objectives.** By the end of this module you will be able to:

- Construct conversions, reversals, box spreads and jelly rolls from put-call parity
- Calculate the implied borrowing or lending rate of an SPX European box spread
- Explain why American-style stock boxes carry early-assignment risk while European SPX boxes do not
- Identify dividend early-exercise thresholds and explain why parity limits retail arbitrage

**Watch:** [Parity, boxes and synthetic financing (animated explainer, 75 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Put-call parity: the spine of the options market

Every option chain is bound together by **put-call parity** [1]. For European-style options with no dividends, a call and a put at the same strike K and expiry T satisfy:

C − P = S − K · e^(−rT)

Rearranging shows that **long call + short put** has the exact expiry payoff of **long stock**, financed at the risk-free rate r. That combination is called a **synthetic long stock**. Its mirror image — **short call + long put** — is a **synthetic short stock**.

If market prices ever drifted far from parity, market makers could buy the cheap side, sell the rich side, and lock in a risk-free profit. Because automated desks police parity continuously, pure arbitrage profits vanish in milliseconds. Studying these structures still pays off: they explain how interest rates, dividends and stock-borrow fees enter every option price you trade [2].

## Conversions and reversals

A **conversion** pairs real long stock with synthetic short stock at the same strike and expiry:

- Buy 100 shares of XYZ at $100
- Buy 1 XYZ 90-day 100 put
- Sell 1 XYZ 90-day 100 call

A **reversal** is the exact opposite: short 100 shares, buy the call, sell the put.

![Conversions and reversals](images/m01-parity.png "In both a conversion and a reversal, the stock and synthetic stock cancel out across every expiry price, leaving a flat financing return.")

Why do reversals sometimes look "too good to be true" on retail screens? In a hard-to-borrow stock, short sellers must pay a high borrow fee (sometimes 20% to 100% annualised). Market makers price that borrow cost straight into the puts, making puts appear wildly expensive relative to calls. A retail trader who thinks they have spotted a free reversal arbitrage is usually looking at a stock-borrow fee they cannot avoid.

## Box spreads as synthetic borrowing and lending

Combine a **bull call spread** and a **bear put spread** at the same two strikes K1 < K2 and the same expiry, and every directional move cancels out:

- Buy K1 call, sell K2 call (bull call spread)
- Buy K2 put, sell K1 put (bear put spread)

At expiry, the combined payout is **always** K2 − K1, whether the index finishes below K1, between the strikes, or above K2 [3].

![SPX box spread: fixed payout, implied interest rate](images/m01-box.png "A 180-day SPX 5800/6200 long box pays 400 points ($40,000) at expiry regardless of where SPX settles. The discount today implies an annualised interest rate.")

Because the future payout is fixed and centrally cleared by OCC, a **long box** is synthetic lending (like buying a Treasury bill) and a **short box** is synthetic borrowing [4] [5]. Research by the New York Fed and van Binsbergen, Diamond and Grotteria (2022) shows that SPX box-spread rates track risk-free rates closely, typically sitting a small spread above Treasury yields.

> **Worked example.** On SPX at 6,000 (180 days, 4.5% rate), a 5800/6200 long box costs about **391.28 points** (US$39,128) and pays **400.00 points** (US$40,000) at expiry. The implied annualised yield is (400 / 391.28)^(365/180) − 1 ≈ 4.58% before commissions.

> **Warning.** Never trade a box spread on American-style single-stock or ETF options. If one of your short legs is assigned early, the hedge breaks overnight and you can suffer losses far larger than the box width — a mistake that has wiped out retail accounts. Institutional box financing uses **European-style, cash-settled SPX options** [3] [6].

Under Cboe's margin rules, a long European index box may receive up to 50% loan value of the strike width in a margin account, and limited-risk European index boxes are even eligible in cash accounts when all legs expire together [6].

> **Try it.** Open the [box spread implied rate calculator](../tools/box-spread-rate-calculator.html) to compute the annualised borrowing or lending rate from any SPX box price and compare it with a Treasury benchmark.

## Jelly rolls

A **jelly roll** pairs a short synthetic stock in a near expiry with a long synthetic stock in a later expiry at the same strike:

- Front month: sell call, buy put
- Back month: buy call, sell put

It is a time spread of two synthetics. Its price reflects the **interest rate** and **expected dividends** between the two expiries, with almost no directional or volatility exposure. Desks use jelly rolls to roll synthetic stock positions forward or to trade changes in dividend expectations [1].

## Dividend arbitrage and early-exercise capture

For an American-style call on a dividend-paying stock, it can be rational to exercise the call on the day **before** the ex-dividend date to capture the dividend. Put-call parity tells you exactly when:

**Exercise early if: Dividend > Corresponding put value + Interest on strike to expiry**

When you exercise early, you receive the dividend, pay the strike early (forgoing interest), and give up the embedded put protection of the call. Deep in-the-money calls have tiny put values, so they are prime targets for early exercise right before an ex-dividend date.

![When is an American call exercised early for a dividend?](images/m01-div-arb.png "Once the stock is far enough above the strike that the corresponding put plus interest drops below the upcoming dividend, rational holders exercise early.")

If you are **short** an in-the-money call the afternoon before an ex-dividend date, expect assignment. If you are **long** an in-the-money call and fail to exercise when the threshold is crossed, you hand the dividend to the call writer.

## Why retail rarely captures pure arbitrage

Three barriers separate retail traders from pure parity arbitrage:

1. **Speed and fees.** Exchange-floor and electronic market makers pay fractions of a cent per contract and pay no retail commissions.
2. **Financing and borrow.** Institutional desks borrow cash near SOFR and locate hard-to-borrow stock directly; retail margin rates and borrow fees erase small parity edges.
3. **Capital efficiency.** Portfolio margin (FINRA Rule 4210(g)) and cross-margining let desks hold huge low-risk arbitrage books on thin capital [7].

Even so, parity is one of the most practical tools a retail trader owns: it lets you spot dividend assignment risk early, avoid illiquid option traps, and use European SPX boxes if you ever need transparent, exchange-cleared financing.

> **Australian note.** Australian investors trading US options through a US-access broker should check how their broker margins short SPX boxes and how synthetic borrowing or lending is treated under Australian tax law — general information only; seek qualified tax advice.

## Summary

- Put-call parity links calls, puts, stock, interest rates and dividends.
- Conversions and reversals combine stock and synthetic stock to isolate carry; hard-to-borrow fees explain most apparent reversal "arbitrages".
- European SPX box spreads deliver a fixed cash payout at expiry and imply a transparent interest rate; never run boxes on American-style options.
- Jelly rolls trade interest and dividend carry between two expiries.
- Exercise an American call before an ex-dividend date when the dividend exceeds the matching put value plus interest on the strike.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Conversion](card-conversion.html)
- [Strategy card: Reversal](card-reversal.html)
- [Strategy card: Long box spread (SPX)](card-long-box-spread.html)
- [Strategy card: Jelly roll](card-jelly-roll.html)
- [Box spread implied rate calculator](../tools/box-spread-rate-calculator.html)

## Sources

1. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
2. Lawrence G. McMillan (Prentice Hall Press), *Options as a Strategic Investment, 5th edition*, <https://www.penguinrandomhouse.com/books/310812/options-as-a-strategic-investment-by-lawrence-g-mcmillan/> (accessed 17 December 2026).
3. Options Industry Council, *Box Spreads: Borrowing and Lending with Listed Options (2025)*, <https://www.optionseducation.org/getcontentasset/1dcd759e-d52b-4323-8095-c3a343cab824/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/box-spreads-paper_2025.pdf> (accessed 17 December 2026).
4. Federal Reserve Bank of New York, Liberty Street Economics, *Options for Calculating Risk-Free Rates (October 2023)*, <https://libertystreeteconomics.newyorkfed.org/2023/10/options-for-calculating-risk-free-rates/> (accessed 17 December 2026).
5. van Binsbergen, J., Diamond, W. and Grotteria, M., *Risk-free interest rates, Journal of Financial Economics 143(1), 2022*, <https://doi.org/10.1016/j.jfineco.2021.06.012> (accessed 17 December 2026).
6. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
7. FINRA, *Rule 4210. Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
