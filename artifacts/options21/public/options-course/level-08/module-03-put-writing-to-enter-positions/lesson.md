# Module 3: Put writing to enter positions

*Level 8: Options in investment portfolios · Module 3 of 11 · US listed options · about 18 minutes*

Using cash-secured puts as limit orders that pay, why a put-write and a buy-write are close to the same position, and what Cboe's PUT index shows about systematic put selling.

**Learning objectives.** By the end of this module you will be able to:

- Use a cash-secured put to target an entry price and calculate the effective purchase price
- Explain put-write versus buy-write equivalence with put-call parity
- Compare the Cboe PUT and BXM benchmarks
- Identify when put writing is unsuitable for an investor

**Watch:** [Paid to wait (animated explainer, 71 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## A limit order that pays

An investor who wants to buy a share at a lower price usually places a **limit order** and waits. A **cash-secured put** does the same job with one difference: the investor is paid to wait. They sell a put at the price they would be happy to pay, and set aside enough cash to buy the shares if assigned [1][2].

> **Worked example.** Microsoft (MSFT) trades at US$480 (illustrative, not market data). An investor would buy 100 shares at US$460. They sell one 45-day MSFT 460 put. With implied volatility of 24%, a 3.9% interest rate and a 0.7% dividend yield, Black-Scholes values the put at **7.19**, or **US$719** per contract, with a delta of about −0.28. They hold US$46,000 in cash (or Treasury bills) to cover assignment.
>
> - **MSFT above US$460 at expiry:** the put expires worthless. The investor keeps US$719, a 1.56% return on the US$46,000 set aside over 45 days, and owns no shares.
> - **MSFT below US$460 at expiry:** the investor is assigned and buys 100 shares at US$460. Their effective cost is 460 − 7.19 = **US$452.81** a share, 5.7% below the price when they started.

![A cash-secured put as a limit order](images/m03-csp-flow.png "The two outcomes of a cash-secured put. Either the premium is kept and no shares are bought, or the shares are bought at the strike less the premium.")

Compared with a limit order at US$460, the put has two advantages and one cost. If MSFT never falls to US$460, the limit order earns nothing while the put writer keeps US$719. If MSFT falls well below US$460, both investors end up owning shares bought at US$460, but the put writer's cost is lower by the premium. The cost appears when MSFT dips below US$460 and rebounds *before* expiry: the limit order fills at US$460 and captures the rebound, while the put writer, unless assigned early, ends with no shares and only the premium.

> **Key point.** A cash-secured put only makes sense on shares you want to own at the strike. If you would not buy MSFT at US$460 after a bad earnings report, do not sell the 460 put.

## Put-write and buy-write: two routes to one shape

A covered call (long shares, short call) and a cash-secured put (cash plus a short put) at the same strike and expiry have almost the same payoff. This follows from **put-call parity**: for European options, call − put = share price × e^(−qT) − strike × e^(−rT), where q is the dividend yield and r the interest rate.

> **Worked example.** SPY at US$680, 30 days, implied volatility 15%, r 3.9%, dividend yield 1.1% (illustrative). The 680 call is worth 12.44 and the 680 put 10.88. A buy-write (100 SPY + short 680 call) and a put-write (short 680 put with US$68,000 in Treasury bills) both make their maximum near US$1,244 above 680 and lose about US$100 for every dollar SPY falls below 680. The gap between the two lines is a constant 1.56 a share (US$156): roughly 30 days' interest on US$68,000 less the dividends that the share holder receives.

![Buy-write and put-write equivalence](images/m03-equivalence.png "Expiry profit and loss of a SPY buy-write and a cash-secured SPY put-write at the same 680 strike. The lines are almost identical; the small gap is interest on cash less dividends.")

In practice, the two routes differ in ways that matter to a portfolio:

| | Buy-write | Put-write |
|---|---|---|
| Starting position | Owns the shares | Owns cash or T-bills |
| Dividends | Received | Not received (interest instead) |
| Early assignment risk | Calls before ex-dividend dates | Deep in-the-money puts |
| Typical use | Overwriting existing holdings | Entering new positions; earning the volatility premium on cash |
| Transaction cost | Shares plus option | Option only |

## The PUT benchmark

Cboe's **PUT index** sells a one-month at-the-money SPX put each month and holds the full exercise value in one-month Treasury bills, so the position is fully cash-secured [3]. Cboe also publishes a weekly version, WPUT. A Wilshire study for Cboe covering June 1986 to December 2018 found PUT had annualised volatility of 9.9% against 14.9% for the S&P 500, with a Sharpe ratio 46% higher [4].

![PUT versus BXM since 2007](images/m03-put-vs-bxm.png "Growth of US$100 from January 2007 to November 2026 (log scale). PUT grew to US$380 and BXM to US$299, against US$744 for the S&P 500 Total Return Index.")

Our own calculation from Cboe data, from January 2007 to November 2026 (PUT's published daily history is complete from 2007), shows US$100 in PUT growing to about US$380, compared with US$299 for BXM and US$744 for the S&P 500 Total Return Index [5][6]. Over 2008 to 2026, PUT's annualised volatility was 10.9% against 15.6% for the index, and its maximum month-end drawdown was 30.5% against 41.8%. PUT beat BXM partly because at-the-money puts carry a higher implied volatility than at-the-money calls (the volatility skew), so the put seller collects more premium.

## Cash-secured versus margined put writing

A **cash-secured** put holds the full strike value in cash. A put written in a margin account needs much less: under Cboe and FINRA rules the minimum for an uncovered equity put is the premium plus 20% of the share price less any out-of-the-money amount, with a floor of the premium plus 10% of the strike [7][8]. For the MSFT 460 put, that is 719 + (0.20 × 48,000 − 2,000) = US$8,319, against US$46,000 cash-secured.

The position is the same; the leverage is not. If the investor uses the freed-up cash to write five puts instead of one, a 20% fall in MSFT turns into roughly five times the loss. Level 9 covers margin in detail. For a portfolio entry program, size the puts as if they were cash-secured, whatever the account allows.

> **Warning.** Selling puts is not "free money". The premium is compensation for buying shares in a falling market. In October 2008 the PUT index fell 17.7% in one month in our data, slightly more than the S&P 500 Total Return Index's 16.8% fall. Put writing reduces volatility on average; it does not remove crash risk.

## When put writing is unsuitable

- When the investor would not want the shares at the strike after bad news.
- When the cash is needed for something else within the option's life.
- When the account is too small to hold the full strike value, so puts can only be written on margin.
- Over earnings dates on single stocks, unless the investor accepts the gap risk.

> **Australian note.** An Australian investor selling puts on US shares receives premium in US dollars and, if assigned, pays US dollars for the shares. Keep the cash securing the put in US dollars to avoid being forced to convert at a poor exchange rate on assignment.

## Summary

- A cash-secured put is a limit order that pays: keep the premium, or buy at the strike less the premium.
- Put-call parity makes a put-write and a buy-write at the same strike almost the same position; the gap is interest less dividends.
- Cboe's PUT index beat BXM from 2007 to 2026 with lower volatility, but trailed the S&P 500 in a strong bull market.
- Size put programs as if cash-secured; margin changes the leverage, not the risk of each put.
- Sell puts only on shares you want to own at the strike.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Cboe benchmark overlay explorer](../tools/overlay-backtester.html)

## Sources

1. Options Industry Council, *Cash-Secured Put strategy*, <https://www.optionseducation.org/strategies/all-strategies/cash-secured-put> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
3. Cboe Global Indices, *Cboe PutWrite Indices methodology (PUT, WPUT)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_PutWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
4. Wilshire Analytics for Cboe, *Performance Analysis of Options-Based Benchmark Indexes, June 1986 to December 2018*, <https://cdn.cboe.com/resources/spx/wilshire-options-based-benchmark-indexes-2019.pdf> (accessed 17 December 2026).
5. Cboe Global Indices, *Daily index history files (BXM, BXMD, BXY, PUT, CMBO, PPUT, CLL, VXTH, BFLY, RXM, VIX), data to 16 December 2026*, <https://www.cboe.com/us/indices/dashboard/bxm/> (accessed 17 December 2026).
6. S&P Dow Jones Indices via Yahoo Finance, *S&P 500 Total Return Index (^SP500TR) daily closes*, <https://finance.yahoo.com/quote/%5ESP500TR/history/> (accessed 17 December 2026).
7. Cboe Global Markets, *Strategy-based Margin (Cboe Rule 10.3 summary)*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
8. FINRA, *Rule 4210. Margin Requirements*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
