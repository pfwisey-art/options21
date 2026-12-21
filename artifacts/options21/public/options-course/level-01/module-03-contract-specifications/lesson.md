# Module 3: Contract specifications

*Level 1: Foundations · Module 3 of 11 · US listed options · about 19 minutes*

What one contract represents: underlying, multiplier, strikes, expiry cycles and times, American versus European exercise, physical versus cash settlement, and how to read an OCC option symbol.

**Learning objectives.** By the end of this module you will be able to:

- Identify the underlying, multiplier and notional value of a US option
- Describe US expiry cycles, including weekly and daily expirations
- Distinguish American and European exercise, and physical and cash settlement
- Decode and build 21-character OCC option symbols

**Watch:** [Decoding an OCC symbol (animated explainer, 69 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## Why the contract specification matters

Before trading any option, you must know exactly what one contract represents: what you could buy or sell, how much of it, at what price, until when, and how the contract is settled. These details are fixed by the listing exchange and OCC and are set out in each product's specification sheet [1][2]. Getting one wrong, such as confusing a cash-settled SPX option with a share-settled SPY option, can be expensive.

## The underlying

US-listed options are available on three main types of underlying:

- **Individual stocks** such as Apple (AAPL), Microsoft (MSFT) and Tesla (TSLA). Options exist on several thousand US-listed stocks and American depositary receipts.
- **Exchange-traded funds (ETFs)**, such as SPY (S&P 500), QQQ (Nasdaq-100), IWM (Russell 2000), GLD (gold) and TLT (long-term Treasuries). ETF options behave like stock options: they are American-style and physically settled in ETF units [3].
- **Indices**, such as the S&P 500 (SPX and the Mini-SPX, XSP), the Nasdaq-100 (NDX) and the Russell 2000 (RUT). You cannot own an index directly, so index options are **cash-settled** [2].

## Contract size and multiplier

A standard US equity or ETF option covers **100 shares** of the underlying, so the **multiplier is 100** [1]. Index options also use a multiplier of **US$100 per index point**. An SPX option quoted at 25.00 costs US$2,500; with the S&P 500 at 6,000, one SPX contract controls a notional value of 6,000 × US$100 = US$600,000. The Mini-SPX (XSP) is one-tenth the size of SPX (the index level divided by 10), also with a US$100 multiplier, so one XSP contract on the same index level has a notional value of about US$60,000 [4].

> **Key point.** Premium (dollars) = quoted price × multiplier × number of contracts. Notional exposure = underlying price × multiplier × number of contracts. Always check the multiplier: after some corporate actions it is no longer 100 (Module 10).

## Strike prices and how new strikes are listed

Exchanges list a range of strike prices around the current price of the underlying and add new strikes as the price moves, so there are always strikes near the money. The traditional intervals for equity options are **US$2.50** for strikes up to US$25, **US$5** above US$25 and **US$10** above US$200. In practice most actively traded stocks have much finer strikes through exchange programs such as the US$1 Strike Program and US$2.50 Program, and very liquid underlyings such as SPY and QQQ have US$1 strikes (and narrower near the money in some expiries) [5]. SPX has 5-point strikes near the money, with wider spacing further out. Your broker's option chain shows which strikes actually exist.

## Expiry cycles

US options now have a dense set of expiration dates:

- **Standard monthly options** expire on the **third Friday** of the month. Since February 2015 the official expiration date has been the Friday itself rather than the following Saturday [6].
- **Weekly options** ("Weeklys") expire on other Fridays and are listed for many stocks and ETFs.
- **Daily expirations.** SPX, XSP, SPY and QQQ have expirations every trading day, Monday to Friday, which is why "0DTE" (zero days to expiry) trading is possible every day [2]. Since January 2026, Nasdaq has also listed Monday and Wednesday expirations on a short list of qualifying stocks and ETFs (in the second quarter of 2026: AAPL, AMZN, AVGO, GOOGL, IBIT, META, MSFT, NVDA and TSLA) [7].
- **Quarterly and end-of-month options** on index and ETF products expire on the last trading day of the quarter or month.
- **LEAPS** (long-term equity anticipation securities) are options with expiries more than nine months and up to about three years away.

![A month of expirations](images/m03-expiry-calendar.png "January 2027 as an example: SPX and SPY have an expiration every trading day; the standard monthly expiry is the third Friday (15 January); weekly expiries fall on the other Fridays.")

### Expiry day and time

For standard stock and ETF options, trading in an expiring series **stops at 4:00 pm US Eastern Time** on expiration day. Options on certain broad-based ETFs continue trading until **4:15 pm ET** [8]. Holders who want to exercise or prevent automatic exercise must give instructions by **5:30 pm ET**, and brokers often set an earlier cut-off (Module 7) [9].

SPX is different. **Standard (third-Friday) SPX options are AM-settled**: trading stops at the close on the business day before (usually Thursday), and the settlement value is the Special Opening Quotation (SOQ), calculated from the opening prices of the S&P 500 stocks on Friday morning. **SPX Weeklys and dailies (trading symbol SPXW) are PM-settled** on the closing index value on expiration day [2][10].

> **Australian note.** US Eastern Time is 13 hours behind Perth (AWST) when the US is on standard time (early November to mid-March) and 12 hours behind during US daylight saving time. A 4:00 pm ET close is 5:00 am AWST the next morning in the northern winter and 4:00 am AWST in the northern summer; for Sydney and Melbourne add the eastern-state offset. Always check the current offset.

## Exercise style: American versus European

- **American-style** options can be exercised on any business day up to and including expiry. **All standard US stock and ETF options are American-style** [1].
- **European-style** options can be exercised only at expiry. **SPX, XSP, NDX and RUT options are European-style** [2][4][11].

European exercise removes the risk of early assignment for writers, which is one reason institutions favour index options for hedging and income strategies.

## Settlement: physical versus cash

**Physical delivery.** When a stock or ETF option is exercised, shares actually change hands. A call holder who exercises pays the strike price × 100 and receives 100 shares; the assigned writer delivers them. Since 28 May 2024, stock delivery from exercise and assignment settles on the **first business day after exercise (T+1)**, in line with the US stock market [12][13].

**Cash settlement.** When an index option is exercised, no shares change hands. The holder receives the difference between the settlement value and the strike price, multiplied by US$100, and the writer pays it. An SPX 6,000 call settled at 6,042.50 pays (6,042.50 − 6,000) × US$100 = **US$4,250**.

![Physical settlement versus cash settlement](images/m03-settlement.png "A SPY call exercise delivers 100 ETF units for the strike price. An SPX call exercise pays the in-the-money amount in cash.")

### Three ways to trade the S&P 500

| | **SPY** | **SPX** | **XSP** |
|---|---|---|---|
| Underlying | SPDR S&P 500 ETF Trust | S&P 500 index | S&P 500 index ÷ 10 |
| Size | 100 ETF units (about 1/10 of index level per unit) | US$100 × index | US$100 × (index ÷ 10) |
| Exercise style | American | European | European |
| Settlement | Physical (ETF units) | Cash | Cash |
| Expiries | Daily, weekly, monthly, quarterly | AM-settled monthly (SPX); PM-settled daily, weekly, month-end (SPXW) | PM-settled daily, weekly, month-end |
| Dividends | Affect early-exercise decisions | No early exercise | No early exercise |

Sources: Cboe S&P 500 options comparison [2], XSP fact sheet [4]. US tax treatment of these products differs; see the US regulatory, tax and practical module.

## Identifying a series: OCC option symbology

Every listed option series in the US is identified by an OCC symbol under the **Options Symbology Initiative (OSI)**, introduced in February 2010 [14]. The full OSI symbol has 21 characters:

1. **Root symbol** (up to 6 characters, padded with spaces), normally the stock or ETF ticker, such as AAPL or SPY. Some products have special roots, such as SPXW for PM-settled S&P 500 weeklies.
2. **Expiration date** in YYMMDD format.
3. **Option type**: C for call or P for put.
4. **Strike price** × 1,000, as eight digits (five for dollars, three for decimals).

![Anatomy of an OCC option symbol](images/m03-occ-symbol.png "AAPL  270115C00230000 decoded: Apple, expiring 15 January 2027, call, US$230 strike.")

So `AAPL  270115C00230000` is an Apple call with a strike of US$230.00 expiring on 15 January 2027, and `SPXW  261218P05800000` is a PM-settled S&P 500 put with a strike of 5,800 expiring on 18 December 2026. Broker platforms usually display a friendlier version, such as "AAPL Jan 15 '27 230 Call", but the OSI code is what appears on trade confirmations and data feeds. When a contract is adjusted for a corporate action, a numeral is added to the root (for example AAPL1) to show that its deliverable is non-standard (Module 10) [15].

> **Try it.** Open the OCC symbol decoder tool and decode `QQQ   270319P00500000`. Then build the symbol for a SPY 600 call expiring on 30 June 2027.

## Summary

- Standard US equity and ETF options cover 100 shares (multiplier 100); index options pay US$100 per index point.
- Monthly options expire on the third Friday; many products also have weekly and daily expirations.
- Stock and ETF options are American-style and physically settled (T+1). SPX, XSP, NDX and RUT options are European-style and cash-settled.
- Standard SPX options are AM-settled on the SOQ; SPXW options are PM-settled on the close.
- The 21-character OCC symbol encodes root, expiry (YYMMDD), call or put, and strike × 1,000.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [OCC option symbol decoder](../../tools/occ-symbol-decoder.html)

## Sources

1. The Options Clearing Corporation, *Equity Options product specifications*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications> (accessed 17 December 2026).
2. Cboe Global Markets, *SPX Index Options fact sheet (comparison of S&P 500 option products)*, <https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf> (accessed 17 December 2026).
3. The Options Clearing Corporation, *ETF Options*, <https://www.theocc.com/clearance-and-settlement/clearing/etf-options> (accessed 17 December 2026).
4. Cboe Global Markets, *XSP Index Options fact sheet*, <https://cdn.cboe.com/resources/xsp/XSP_Options_Fact_Sheet.pdf> (accessed 17 December 2026).
5. Cboe Global Markets, *Cboe Options Exchange rules on strike price intervals ($1 and $2.50 strike programs), via SEC rule filings*, <https://www.sec.gov/files/rules/sro/cboe/2021/34-93819-ex5.pdf> (accessed 17 December 2026).
6. US Securities and Exchange Commission, *Release 34-69767: OCC advance notice to change the expiration date for most option contracts to the third Friday*, <https://www.sec.gov/files/rules/sro/occ-an/2013/34-69767.pdf> (accessed 17 December 2026).
7. Nasdaq, *Nasdaq Lists New Options Expiries: What This Means and Why It Matters*, <https://www.nasdaq.com/newsroom/nasdaq-lists-new-options-expiries-what-means-and-why-it-matters> (accessed 17 December 2026).
8. Cboe Global Markets, *Hours and Holidays: US options*, <https://www.cboe.com/about/hours/us-options> (accessed 17 December 2026).
9. FINRA, *Information Notice, 3 February 2021: options expiration and exercise cut-off times*, <https://www.finra.org/rules-guidance/notices/information-notice-020321> (accessed 17 December 2026).
10. Cboe Global Markets, *S&P 500 Weeklys options specifications*, <https://www.cboe.com/tradable_products/sp_500/spx_weekly_options/specifications/> (accessed 17 December 2026).
11. Nasdaq, *Nasdaq-100 Index Options (NDX) fact sheet*, <https://www.nasdaq.com/NDX_NDXP_Factsheet> (accessed 17 December 2026).
12. The Options Clearing Corporation, *Information Memo #54618: Elimination of Late Exercise Process (T+1)*, <https://infomemo.theocc.com/infomemos?number=54618> (accessed 17 December 2026).
13. Options Industry Council, *The Impact of T+1 on Options*, <https://www.optionseducation.org/news/understanding-t-1-conversion> (accessed 17 December 2026).
14. The Options Clearing Corporation, *Information Memo #25222: Options Symbology Implementation Date February 12, 2010*, <https://infomemo.theocc.com/infomemos?number=25222> (accessed 17 December 2026).
15. The Options Clearing Corporation, *Information Memo #26853: Contract Adjustments and the Options Symbology Initiative*, <https://infomemo.theocc.com/infomemos?number=26853> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
