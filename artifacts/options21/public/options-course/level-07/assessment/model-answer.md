# Level 7 assessment: model answer (applied analysis)

All figures below are computed in code using Black-Scholes (r = 4%, European exercise, no dividends) so every step can be reproduced.

## Part 1: SPX box spread implied financing rate

**Setup.** SPX 5800/6200 European long box spread (buy 5800c, sell 6200c, buy 6200p, sell 5800p), 180 days to expiry, traded at a net debit of **391.28 points** (US$39,128 per contract).

- **Fixed expiry payout:** (6,200 − 5,800) × $100 = **US$40,000** at any SPX settlement level.
- **Dollar interest earned:** $40,000 − $39,128 = **US$872**.
- **Effective annualised rate:** (400 / 391.28)^(365 / 180) − 1 = **4.57% p.a.**
- **Continuous annualised rate:** ln(400 / 391.28) ÷ (180 / 365) = **4.47% p.a.**
- **Benchmark comparison:** Against a hypothetical 4.25% 6-month US Treasury yield, the box implies a spread of roughly **+33 bps** before commissions, consistent with NY Fed and van Binsbergen et al. (2022) findings that OCC-cleared SPX boxes price slightly above Treasuries.
- **Why not American stock options?** On an American-style single stock, a deep-in-the-money short leg can be assigned early (for instance before an ex-dividend date or on high rates), leaving you exposed to unhedged stock movement overnight. European cash-settled SPX options eliminate early assignment completely.

## Part 2: Skew trade stressed under a 10-point steepening

**Setup.** SPY at $600, 30 days to expiry. Bullish risk reversal:
- Sell 1 SPY 560 put (IV 24%): model premium **3.01**
- Buy 1 SPY 630 call (IV 14%): model premium **1.58**
- Net entry credit: **1.43** (US$143). Downside skew (put IV − call IV) = **10 vol points**.

**Stress test (immediate shock, T = 30 days):**
1. **Spot −5% alone (SPY drops to $570, IV unchanged at 24%/14%):**
   - P&L = **-$878**
2. **Spot −5% AND +10-point downside skew steepening (560 put IV jumps 24% → 34%, 630 call IV stays 14%):**
   - Combined P&L = **-$1,502**
   - **Extra loss purely from the 10-point skew shock:** **-$624**

**Role of vanna.** Vanna (∂Delta/∂IV = ∂Vega/∂Spot) drives the compounding damage. As SPY falls from 600 toward the 560 short put, the short put moves closer to at-the-money, causing the position's **short vega to grow** right as downside implied volatility surges by 10 points. Simultaneously, the jump in put IV increases the put's delta, pushing the trader longer delta into a falling market.

## Part 3: VIX ETP contango decay and February 2018

**Mechanism.** Suppose front-month VIX futures (M1) trade at **16.0** and second-month futures (M2) trade at **17.3** — a monthly contango spread of (17.3 − 16.0) / 16.0 = **8.13%**. A constant-maturity 30-day long VIX ETP (such as VXX) sells M1 and buys M2 every trading day (~1/21 of the portfolio per day) to maintain a 30-day target maturity.

- **Compounding drag:** Even if spot VIX and the entire futures curve sit completely unchanged for 12 months (252 trading days), rolling up an 8.13% monthly contango slope plus a 0.89% annual expense ratio shrinks a **$10,000** investment to approximately **$3,731** (a **-62.7%** loss).
- **February 2018 lessons:** Inverse VIX ETPs try to harvest that roll yield in reverse, but carry catastrophic spike risk. On 5 February 2018, the S&P 500 fell 4.1% and VIX jumped **+115.6%** in one session. Forced end-of-day rebalancing by inverse ETPs drove VIX futures sharply higher after the close, knocking XIV and SVXY down ~80% after hours. Credit Suisse triggered XIV's acceleration clause (indicative value ≤20%; terminated 21 Feb 2018), and ProShares cut SVXY's leverage from −1× to −0.5× after 27 Feb 2018 with **no OCC adjustment** to existing options (OCC Info Memo #42683).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
