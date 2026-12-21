# Module 8: Options-based funds and ETFs

*Level 8: Options in investment portfolios · Module 8 of 11 · US listed options · about 17 minutes*

How covered call ETFs and buffer (defined-outcome) ETFs are built from listed options, what they cap, what they protect, and the fees and timing issues they embed.

**Learning objectives.** By the end of this module you will be able to:

- Explain how a covered call ETF generates its distributions and what it gives up
- Construct a buffer ETF's outcome from FLEX puts and calls
- Identify the effect of buying a defined-outcome fund mid-period
- Compare a fund with running the same overlay directly

**Watch:** [Options inside a fund (animated explainer, 64 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## Options strategies in a fund wrapper

Two families of exchange-traded funds package the overlays from earlier modules for investors who do not want to run them directly:

- **Covered call (buy-write) funds** hold an index or its stocks and sell calls, paying out much of the premium as distributions.
- **Buffer, or defined-outcome, funds** hold an exposure to an index ETF plus a package of options that absorbs a set amount of loss (the buffer) and limits gains (the cap) over a fixed **outcome period**, typically a quarter or a year.

Both are built from exchange-listed options. Understanding the options inside them is the best way to judge whether the fund suits a portfolio and whether its fee is worth paying.

## Covered call funds

A typical index covered call fund follows a published buy-write index. For example, the Global X Nasdaq 100 Covered Call ETF (QYLD) tracks the Cboe Nasdaq-100 BuyWrite V2 Index (BXNT), which holds the Nasdaq-100 and sells a one-month at-the-money Nasdaq-100 call each month; the expiring call is closed at a volume-weighted price the day before expiry and a new one written [1]. Other funds write out-of-the-money calls, write on only part of the portfolio, or write on individual stocks.

The distribution yield of such funds is often high, because a one-month at-the-money index call can be worth 1% to 2% of the index. But **a distribution is not a return**. The premium is paid for selling the upside. Cboe's BXM, the S&P 500 equivalent, shows the pattern in calendar years:

![Covered call strategy calendar-year returns](images/m08-calendar-years.png "Calendar-year total returns of BXM and the S&P 500 Total Return Index, 2009 to 2025. In strong years the buy-write lagged by 10 to 20 percentage points; in 2018 and 2022 it lost less, or about the same.")

| Year | S&P 500 TR | BXM | Difference |
|---|---|---|---|
| 2013 | +32.4% | +13.3% | −19.1 |
| 2019 | +31.5% | +15.7% | −15.8 |
| 2020 | +18.4% | −2.8% | −21.2 |
| 2022 | −18.1% | −11.4% | +6.7 |
| 2024 | +25.0% | +20.1% | −4.9 |

*Calculated by Options21 from year-end values of Cboe and S&P Dow Jones Indices data [2][3]. Hypothetical index results before fund fees and costs.*

2020 shows **path dependency** at its sharpest: the market fell steeply in March, the buy-write kept most of that fall, and then capped the recovery month after month, finishing the year negative while the index rose 18.4%.

> **Key point.** When a covered call fund pays a 10% distribution in a year its index rises 25%, the investor has not earned 10% on top of the market. They have exchanged most of the market's gain for that cash flow, and part of the distribution may be a return of their own capital.

## Buffer (defined-outcome) funds

Innovator listed the first buffer ETFs on Cboe in August 2018, and the category has grown to cover many reference assets, buffer levels and outcome periods [4]. The funds are built mostly from **FLEX options**, exchange-listed options with customised strikes and expiry dates, all expiring at the end of the outcome period [5]. The SEC has published an investor bulletin explaining how they work and their risks [6].

A typical one-year 10% buffer fund on SPY holds:

1. **The reference exposure**: SPY itself, or a deep in-the-money FLEX call on SPY that behaves like it.
2. **A put spread**: buy an at-the-money put and sell a put 10% lower. This absorbs SPY's first 10% fall.
3. **A short out-of-the-money call** whose premium pays for the put spread. Its strike is the cap.

![Inside a buffer ETF](images/m08-inside-buffer.png "A buffer fund's outcome comes from three option positions that expire together at the end of the outcome period.")

> **Worked example.** SPY at 680 (illustrative). One-year options priced with Black-Scholes at r 3.9% and a 1.1% dividend yield, with a volatility skew (17% at the money, higher for lower strikes, lower for higher strikes):
>
> - Buy the 680 put at 36.25 and sell the 612 put at 19.96: the 10% buffer costs **16.29**.
> - Sell a call to pay for it. The call strike that brings in 16.29 is **761.64**, a cap of **+12.0%**.
>
> Over the year, before fees: if SPY's price rises 25%, the fund returns 12.0%. If it falls 8%, the fund returns 0%. If it falls 30%, the fund returns −20%.

![How a buffer ETF's outcome is built](images/m08-buffer.png "Fund return against SPY's price return over a one-year outcome period, before fees. Green: losses absorbed by the buffer. Red: gains given up above the cap.")

## What the headline does not show

- **Buying mid-period.** The buffer and cap apply from the start of the outcome period. An investor who buys after SPY has risen 8% pays for the gain already made and has only about 4% left to the cap, while their buffer now starts about 8% lower. Issuers publish the remaining buffer and cap each day; check them before buying.
- **Dividends.** Many funds define the outcome on the reference ETF's price return. The dividends that SPY pays (about 1% a year at the assumed yield) are, in effect, spent on the options. Check the prospectus.
- **Fees.** The fund's expense ratio is deducted every year, whether the buffer is used or not. It lowers both the cap and the buffer in practice.
- **Not a guarantee.** Below the buffer, losses continue one-for-one. A 10% buffer does nothing for the 11th and later per cent of a crash.

> **Warning.** Read the fund's prospectus and current outcome-period values before investing. The examples here are illustrative constructions, not the terms of any actual fund.

## Fund or do-it-yourself

| | Fund | Running the overlay directly |
|---|---|---|
| Effort and skill | Low | High: strikes, rolls, margin, assignment |
| Cost | Expense ratio every year | Commissions and bid-ask spreads |
| Flexibility | Fixed rules | Can adapt strikes, coverage and timing |
| Account approval | Ordinary share trading | Options approval level |
| Tax events | Inside the fund; distributions | Each option trade and assignment |

> **Australian note.** US-domiciled ETFs held by Australian residents through a US broker can have different tax consequences from Australian-domiciled funds, including US withholding on distributions (Module 10). Some Australian-listed ETFs offer covered call strategies on US indices. Compare the product disclosure statement or prospectus, the fee and the tax treatment, and seek advice where needed.

## Summary

- Covered call funds sell index calls and distribute the premium; the distribution is paid for with upside, as BXM's calendar-year record shows.
- Buffer funds combine a reference exposure, a put spread (the buffer) and a short call (the cap), mostly with FLEX options.
- A 10% buffer on SPY with a one-year horizon might carry a cap near 12% at the illustrative prices used here.
- Buying mid-period, dividends and fees all change the outcome from the headline.
- Compare the fund's fee and rigidity with running the overlay yourself.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Global X ETFs, *Nasdaq 100 Covered Call ETF (QYLD) index methodology summary (Cboe Nasdaq-100 BuyWrite V2, BXNT)*, <https://assets.globalxetfs.com/funds/documents/qyld/Index-Methodology-Summary.pdf> (accessed 17 December 2026).
2. Cboe Global Indices, *Daily index history files (BXM, BXMD, BXY, PUT, CMBO, PPUT, CLL, VXTH, BFLY, RXM, VIX), data to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/bxm/> (accessed 17 December 2026).
3. S&P Dow Jones Indices via Yahoo Finance, *S&P 500 Total Return Index (^SP500TR) daily closes*, <https://finance.yahoo.com/quote/%5ESP500TR/history/> (accessed 17 December 2026).
4. Innovator Capital Management (GlobeNewswire via Nasdaq), *Innovator Celebrates Three Years Leading the Defined Outcome ETF Revolution (23 August 2021)*, <https://www.nasdaq.com/press-release/innovator-celebrates-three-years-leading-the-defined-outcome-etf-revolutiontm-2021-08> (accessed 17 December 2026).
5. Cboe Global Markets, *FLEX Options*, <https://www.cboe.com/tradable-products/equity-indices/flex-options/specifications> (accessed 17 December 2026).
6. US Securities and Exchange Commission (Investor.gov), *Investor Bulletin: Buffer ETFs and other defined-outcome funds*, (Investor.gov page no longer available online) (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
