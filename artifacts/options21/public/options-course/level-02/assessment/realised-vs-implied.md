# Level 2 assessment: realised versus implied volatility study

Choose five liquid US stocks or ETFs (the model answer uses SPY, AAPL, MSFT, NVDA and AMZN). For each:

1. Download about a year of daily closing prices and compute 21-day, 63-day and 252-day close-to-close realised volatility (annualise with √252). The [implied volatility and expected move calculator](../tools/iv-expected-move.html) does the 21-day calculation from pasted prices.
2. Record the 30-day at-the-money implied volatility from your broker's option chain on the same day (for SPY you may use the VIX as a proxy for S&P 500 30-day implied volatility).
3. Compute implied minus realised for each, and the one-standard-deviation 30-day expected move implied by the IV.
4. In 400 to 600 words, explain what the gaps tell you, with reference to the volatility risk premium, the volatility cone and any events (earnings, macro data) inside the next 30 days.

## Model answer (data to 16 December 2026)

![Realised volatility of five stocks](images/rv-five-stocks.png "Trailing 21-day realised volatility for SPY, AAPL, MSFT, NVDA and AMZN through 2026 (historical data).")

| Ticker | Close 16 Dec 2026 | 21-day | 63-day | 252-day | 21-day percentile since 2016 | Largest daily move in window |
|---|---|---|---|---|---|---|
| SPY | US$696.15 | 27.2% | 21.0% | 15.5% | 93 | 4.6% |
| AAPL | US$326.57 | 19.8% | 21.4% | 25.3% | 32 | 3.1% |
| MSFT | US$422.29 | 32.8% | 31.4% | 34.5% | 80 | 4.1% |
| NVDA | US$123.28 | 123.8% | 78.5% | 51.8% | 99 | 27.4% |
| AMZN | US$250.29 | 37.2% | 35.0% | 34.3% | 74 | 4.2% |

**SPY versus the VIX.** SPY's 21-day realised volatility of 27.2% is above the VIX close of 23.77, so implied minus realised is about -3.4 points. That negative gap is unusual: from 2016 to 2026 the VIX was below the following month's realised volatility on only about 17% of days (Module 10). It reflects the late-November sell-off, when the VIX reached 35.89 on 20 November. Options were cheaper than recent movement, which happens when the market expects calm to return.

**NVDA.** The 123.8% 21-day figure was checked against an independent price source (Yahoo Finance closes match the Alpaca series to within dividend adjustments). It is real but driven by a few extreme days: a 27.4% one-day move inside the window (NVDA closed at 125.53 on 20 November 2026 and 165.05 on 23 November). Two returns of that size dominate a 21-day standard deviation; the 63-day figure (78.5%) and the 252-day figure (51.8%) give a more representative picture. **Lesson:** short windows are very sensitive to single jumps; always compare several windows and check the largest move before trusting a number.

**AAPL, MSFT and AMZN.** These sit between SPY and NVDA. A student should compare each with its own 30-day IV: when IV is several points above 63-day realised and no earnings fall inside 30 days, option sellers are being paid the usual risk premium; when an earnings date falls inside the window, the IV includes the expected earnings move and is not comparable with realised volatility without removing it (Module 9).

**What a strong answer includes:** correct annualisation; at least two look-back windows; a percentile or cone comparison; explicit recognition that implied volatility is risk-neutral and includes a premium; awareness of event risk; and a clear statement that the analysis is general and not a recommendation.

## Rubric

| Criterion | Excellent (5) | Adequate (3) | Weak (0-1) |
|---|---|---|---|
| Data and calculations | Three windows, correct √252 annualisation, IV recorded on the same day | One window or minor errors | Wrong annualisation or missing data |
| Implied versus realised | Gap and expected move for all five | Partial | Missing |
| Interpretation | Links to the volatility risk premium, cone and events | Generic | Absent or incorrect |
| Data quality checks | Identifies outliers or jumps and tests their effect | Mentions them | None |
| Communication | Clear, 400 to 600 words, tables labelled | Readable | Unclear |

Pass: 15 of 25.
