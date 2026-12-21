# Capstone Final Exam (40 Questions)

*Comprehensive exam spanning Levels 1-10 and the US Regulatory, Tax & Practical Module. Pass mark: 32/40 (80%).*

**1. [Level 1]** An OCC option symbol reads SPY 261218C00600000. What contract does this specify?
- A. SPY Dec 18, 2026 $600 Call (100 shares)
- B. SPY Dec 18, 2026 $60.00 Call (100 shares)
- C. SPY Dec 18, 2026 $600 Put (100 shares)
- D. SPX Dec 18, 2026 $600 Call (cash settled)

**2. [Level 1]** Who acts as the central counterparty guaranteeing performance on every US-listed equity and index option contract?
- A. The Options Clearing Corporation (OCC)
- B. Cboe Global Markets
- C. FINRA
- D. The listing exchange's designated market maker

**3. [Level 1]** A stock trades at $104. A $100 call trades at $6.40. What are its intrinsic value and extrinsic (time) value?
- A. Intrinsic $6.40, Extrinsic $0.00
- B. Intrinsic $4.00, Extrinsic $2.40
- C. Intrinsic $2.40, Extrinsic $4.00
- D. Intrinsic $0.00, Extrinsic $6.40

**4. [Level 1]** What is the key settlement difference between standard Cboe XSP index options and SPY ETF options?
- A. XSP is American-style and physically settled; SPY is European and cash settled
- B. Both are European-style and cash settled
- C. XSP is European-style and cash settled; SPY is American-style and physically settled in shares
- D. XSP has a $1,000 multiplier while SPY has a $100 multiplier

**5. [Level 2]** By put-call parity for European options on a non-dividend stock (C - P = S - K·e^{-rT}), if S = $100, K = $100, r = 4%, T = 1 year, and the call is $10.00, approximately what should the put cost?
- A. $10.00
- B. $8.00
- C. $13.92
- D. $6.08

**6. [Level 2]** A stock trades at $200 with 30-day implied volatility of 32%. Using the rule-of-thumb 1-standard-deviation expected move S × σ × sqrt(T), what is the approximate 30-calendar-day 1-SD move?
- A. ±$64.00
- B. ±$18.35
- C. ±$9.18
- D. ±$32.00

**7. [Level 2]** Why do equity index options (SPX/XSP) typically exhibit a steep downside volatility skew (OTM puts priced at higher IV than equidistant OTM calls)?
- A. Persistent institutional demand for crash protection plus negative spot-volatility correlation (leverage effect)
- B. Because Black-Scholes forbids calls from having high volatility
- C. Because index dividends only affect puts
- D. Because OCC margin rules require higher IV on puts

**8. [Level 2]** When does an American call option on a stock become a candidate for rational early exercise?
- A. Whenever it is deep in the money
- B. On any Friday before expiration
- C. Whenever implied volatility drops below 15%
- D. Only immediately before an ex-dividend date when the dividend exceeds the remaining time value (and corresponding put value)

**9. [Level 3]** A trader holds a long ATM option position with Gamma = +0.08 and Delta = +0.50 on 10 contracts (100 multiplier). If the underlying rallies by +$2.00 instantaneously, what is the approximate Delta + Gamma P&L?
- A. +$1,000
- B. +$1,160
- C. +$1,320
- D. +$840

**10. [Level 3]** Which option has the highest Gamma as expiration approaches (e.g., 2 DTE)?
- A. Deep ITM option (90-delta)
- B. LEAPS ATM option (365 DTE)
- C. Far OTM option (10-delta)
- D. At-the-money option (50-delta)

**11. [Level 3]** What does the second-order Greek Vanna measure?
- A. The sensitivity of Theta to interest rates
- B. The sensitivity of Delta to changes in implied volatility (and equivalently, Vega to spot price)
- C. The rate of change of Gamma with respect to spot price
- D. The decay of Vega as time passes

**12. [Level 3]** In a standard daily Greek P&L attribution (dP ≈ Δ·dS + ½Γ·dS² + Θ·dt + ν·dσ + Residual), what primarily sits inside a large unexplained residual on a big crash day?
- A. Commission rounding only
- B. Exchange clearing fees
- C. Dividend reinvestment
- D. Higher-order and cross-Greek effects (Vanna, Volga/Vomma, Speed, Charm) plus discrete large-move Taylor remainder

**13. [Level 4]** In terms of expiry payoff shape and risk profile (ignoring interest and dividends), a covered call (long 100 shares + short 1 call) is synthetically equivalent to which position?
- A. Long put at the same strike
- B. Short cash-secured put at the same strike
- C. Long straddle
- D. Bull call spread

**14. [Level 4]** An investor holds 100 shares at $100, buys a 95 put for $2.10, and sells a 108 call for $2.10 (zero-cost collar). What is the maximum possible loss at expiration?
- A. $5.00 per share ($500)
- B. $2.10 per share
- C. $8.00 per share ($800)
- D. Unlimited

**15. [Level 4]** Why might an equity investor use a partial overwrite (e.g., writing calls on 50% of holdings at 30-delta) instead of a 100% ATM overwrite (like Cboe BXM)?
- A. To eliminate all downside risk
- B. Because Cboe prohibits 100% overwrites
- C. To leave half the portfolio uncapped in strong bull rallies while still harvesting call premium and reducing volatility
- D. To double margin requirements

**16. [Level 4]** What is a 'stock replacement' (90/10) strategy using LEAPS?
- A. Holding ~90% of capital in T-bills/cash and using ~10% to buy deep ITM (e.g., 80-delta) LEAPS calls to replicate equity delta with capped downside
- B. Selling 90% of shares and buying 10% OTM weekly calls
- C. Borrowing 90% on Reg T margin to buy stock
- D. Writing 90-delta puts against 10% cash

**17. [Level 5]** You sell a 690/680 XSP bull put credit spread for a net credit of $2.60 ($260). What is your maximum profit, maximum loss, and breakeven at expiry?
- A. Max profit $260, Max loss Unlimited, Breakeven 687.40
- B. Max profit $740, Max loss $260, Breakeven 682.60
- C. Max profit $260, Max loss $1,000, Breakeven 690.00
- D. Max profit $260, Max loss $740, Breakeven 687.40

**18. [Level 5]** Under Cboe / FINRA Rule 4210 standard margin, what is the initial margin requirement for a defined-risk credit vertical spread (e.g., 10-pt wide bull put spread sold for $2.60 credit)?
- A. 20% of the underlying index value
- B. 50% of the short strike
- C. Zero margin because it is hedged
- D. The maximum possible loss: spread width minus net credit received ($740)

**19. [Level 5]** How does steep downside put skew generally affect a bull put credit spread compared to an equidistant bear call credit spread?
- A. It makes bull put spreads pay less credit than bear call spreads
- B. It removes gamma risk from put spreads
- C. It increases the credit received on the short put relative to the further-OTM long put, often improving credit-to-width—though tail risk remains skewed downward
- D. It has zero effect because skew cancels out completely

**20. [Level 6]** What is the Variance Risk Premium (VRP) that short-volatility structures (iron condors, strangles, put-writes) seek to harvest?
- A. The dividend yield of the S&P 500
- B. The difference between T-bill and corporate bond yields
- C. The empirical tendency for implied volatility to trade above subsequent realised volatility most of the time, compensating sellers for crash/tail risk
- D. The bid-ask spread paid to market makers

**21. [Level 6]** A long ATM call calendar spread (short 15-DTE call, long 45-DTE call at the same strike) has which typical Greek profile at entry?
- A. Positive theta, positive vega, negative gamma
- B. Negative theta, negative vega
- C. Negative theta, positive gamma
- D. Zero vega and positive delta

**22. [Level 6]** Why is an Iron Condor defined-risk under Cboe margin rules, and how is its margin calculated?
- A. Margin equals the sum of both credit spread widths
- B. No margin is required
- C. Margin equals 15% of the underlying
- D. Margin equals the maximum loss of the wider side only (since the underlying cannot expire beyond both wings simultaneously), less total net credit received

**23. [Level 6]** What happens to a long straddle held through a scheduled earnings announcement if the stock moves LESS than the implied move?
- A. It loses sharply from 'IV crush' (vega collapse) even if the stock moves modestly in one direction
- B. It profits from IV expansion
- C. Its theta turns positive
- D. It automatically converts into a butterfly

**24. [Level 7]** A trader buys a 100-point European SPX/XSP box spread (long 650C/short 750C + long 750P/short 650P) expiring in 90 days. What risk-free economic exposure does this create?
- A. A leveraged directional bet on the S&P 500
- B. A pure volatility bet
- C. A synthetic zero-coupon loan (lending cash at the implied box financing rate, settling for $10,000 at expiry)
- D. A dividend arbitrage play

**25. [Level 7]** Why can a short 1×2 Put Ratio Spread (long 1 higher-strike put, short 2 lower-strike puts) be dangerous in a crash?
- A. It has capped profit on the upside
- B. The extra uncovered short put creates unlimited-to-zero downside exposure and large negative vega if the market gaps through the short strike
- C. It cannot be closed before expiry
- D. It always loses money if spot falls 2%

**26. [Level 7]** How do VIX futures and VIX options settle at expiration?
- A. To the closing price of the VIX Index on Friday afternoon
- B. To the 30-day realised volatility of SPY
- C. By physical delivery of VIX ETF shares
- D. To the VIX Special Opening Quotation (SOQ, ticker VRO) calculated from opening SPX option prices on Wednesday morning

**27. [Level 7]** What is a key risk when hedging a concentrated single-stock or sector portfolio using broad SPX/XSP index puts?
- A. Early assignment on XSP puts
- B. Cash settlement delays
- C. Basis and correlation risk: your individual stocks can fall while the broad S&P 500 stays flat or rallies
- D. Section 1256 disallowance

**28. [Level 8]** An Australian investor holds a US$1,000,000 US equity portfolio with Beta = 1.00 when SPX = 6,974.08 (XSP = 697.41). Approximately how many XSP contracts provide a 50% notional call overwrite?
- A. 1 contract
- B. 7 contracts
- C. 14 contracts
- D. 50 contracts

**29. [Level 8]** Which Cboe benchmark index tracks holding the S&P 500 (reinvesting dividends), buying quarterly 5%-OTM SPX puts, and selling monthly 10%-OTM SPX calls?
- A. Cboe BXM
- B. Cboe CLL (95-110 Collar Index)
- C. Cboe PPUT
- D. Cboe BXMD

**30. [Level 8]** When comparing a backtest built on the plain SPX price index against Cboe strategy benchmark indices (BXM, BXMD, PPUT, CLL), what critical disclosure must be made?
- A. Cboe indices exclude option premiums
- B. SPX includes 5% annual T-bill interest
- C. SPX is a price-only index excluding equity dividends, whereas Cboe strategy indices are total-return indices that reinvest dividends—so they are not like-for-like without noting dividends
- D. Cboe indices are calculated in AUD

**31. [Level 8]** In the Capstone 10-year backtest (Dec 2016 – Dec 2026), AUD/USD fell from 0.7311 to 0.6528. How did unhedged USD exposure affect an Australian investor's AUD returns?
- A. It reduced AUD CAGR by 1.22% p.a.
- B. It had zero effect on AUD returns
- C. It added +1.22% p.a. to AUD CAGR and acted as a natural shock absorber during risk-off US equity selloffs when the AUD tended to weaken
- D. It doubled US withholding tax

**32. [Level 9]** Effective 4 June 2026 (FINRA Regulatory Notice 26-10), what replaced the legacy Pattern Day Trader (PDT) rule and its $25,000 minimum equity threshold?
- A. FINRA's new Intraday Margin standards under Rule 4210(d)(2), which remove the PDT trade-count designation and $25,000 floor while enforcing intraday maintenance margin (with a $2,000 margin minimum)
- B. A $50,000 minimum equity rule
- C. A ban on 0DTE options for retail traders
- D. Portfolio margin for all accounts regardless of size

**33. [Level 9]** Under Cboe Rule 10.3 / Margin Manual, what is the standard Reg T initial margin formula for an uncovered (naked) short broad-based index option (SPX/XSP)?
- A. 100% of premium + 20% of underlying - OTM amount (min 10%)
- B. 100% of premium + 15% of underlying - OTM amount (minimum: premium + 10% of underlying for calls or 10% of strike for puts)
- C. Flat $500 per contract
- D. 50% of the strike price

**34. [Level 9]** Why does a professional trading plan cap peak margin utilisation (e.g., <=50% of account equity) well below the broker's 100% liquidation threshold?
- A. Because brokers pay higher interest on unused margin
- B. To survive sudden volatility spikes and intraday margin expansion without forced liquidation at the worst possible prices
- C. Because OCC rejects orders above 50% margin
- D. To avoid paying commissions

**35. [Level 10]** According to the gamma scalping P&L identity (P&L ≈ ½·Γ·S²·(σ²_realised − σ²_implied)·Δt), when does a delta-hedged long gamma position make money?
- A. Whenever the stock rallies
- B. Whenever implied volatility falls
- C. Whenever subsequent realised variance exceeds the implied variance paid for the option (net of hedging transaction costs)
- D. Only when the stock stays pinned at the strike

**36. [Level 10]** How does net dealer gamma exposure (GEX) tend to influence intraday index price action?
- A. Market makers never delta hedge
- B. When dealers are long gamma, volatility doubles
- C. Dealer gamma only affects bond markets
- D. When dealers are long gamma, their delta hedging buys dips and sells rallies (dampening volatility); when short gamma, they sell dips and buy rallies (amplifying moves)

**37. [Level 10]** What are the two fundamental static no-arbitrage conditions that a fitted SVI volatility surface must pass?
- A. Positive delta and positive theta
- B. Sharpe > 1.0 and zero slippage
- C. Put-call parity and VIX < 20
- D. No butterfly arbitrage (non-negative risk-neutral implied density g(k) >= 0) and no calendar arbitrage (total implied variance non-decreasing with maturity)

**38. [US Reg & Tax]** Under US Internal Revenue Code Section 1256, how are gains and losses on broad-based index options (such as SPX and XSP) treated for US taxpayers?
- A. Marked to market at year-end with a blended 60% long-term / 40% short-term capital gains split regardless of holding period (subject to taxpayer criteria)
- B. 100% short-term capital gains regardless of holding period
- C. Exempt from all US tax reporting
- D. Taxed identically to single-stock equity options

**39. [US Reg & Tax]** For an Australian tax resident holding US equities via a US broker with a valid Form W-8BEN on file, what is the standard US dividend withholding tax rate under the US–Australia tax treaty?
- A. 15% (general portfolio dividend rate; creditable via ATO Foreign Income Tax Offset rules where eligible)
- B. 30%
- C. 0%
- D. 45%

**40. [US Reg & Tax]** Under ASIC / AFSL 247412 standards for Australian financial markets educators, what must accompany every published options lesson, worked example, or strategy tool?
- A. A guaranteed backtested return figure
- B. Personalised tax advice for each reader
- C. A clear general-information / general-advice-only disclaimer noting that personal circumstances have not been considered, plus a risk warning referencing the OCC Characteristics and Risks of Standardized Options
- D. A live brokerage order button

## Answer Key & Explanations

1. **A** (*Level 1*) — OCC symbology uses YYMMDD (261218 = 18 Dec 2026), C/P for call/put, and an 8-digit strike in thousandths of a dollar (00600000 = $600.00). Standard equity/ETF options cover 100 shares.
2. **A** (*Level 1*) — The OCC is the central clearinghouse for all US-listed securities options, standing between buyers and sellers to eliminate bilateral counterparty credit risk.
3. **B** (*Level 1*) — Call intrinsic value = max(0, S - K) = max(0, 104 - 100) = $4.00. Extrinsic value = Option Price - Intrinsic = $6.40 - $4.00 = $2.40.
4. **C** (*Level 1*) — XSP (Mini-SPX) options are European-style (no early assignment) and cash settled on a $100 multiplier; SPY ETF options are American-style and physically settled into 100 SPY shares.
5. **D** (*Level 2*) — K·e^{-rT} = 100 × e^{-0.04} ≈ $96.08. Therefore P = C - S + K·e^{-rT} = 10.00 - 100 + 96.08 = $6.08. Higher interest rates raise calls relative to puts.
6. **B** (*Level 2*) — S × σ × sqrt(30/365) = 200 × 0.32 × sqrt(0.08219) = 64 × 0.2867 ≈ ±$18.35.
7. **A** (*Level 2*) — Downside skew reflects structural hedging demand for OTM index puts and the empirical fact that volatility spikes when equities fall (negative spot-vol correlation and jump risk).
8. **D** (*Level 2*) — Without dividends, an American call is worth more alive than exercised early. Early exercise can only be optimal just before an ex-dividend date if the dividend exceeds the call's remaining extrinsic value (strictly, when D > K(1 - e^{-rT}) + P).
9. **B** (*Level 3*) — Delta P&L = 10 × 100 × 0.50 × 2 = +$1,000. Gamma P&L = 0.5 × 10 × 100 × 0.08 × 2² = 0.5 × 80 × 4 = +$160. Total ≈ +$1,160.
10. **D** (*Level 3*) — ATM gamma explodes toward infinity as time to expiration approaches zero, creating severe pin risk for short-dated short-option positions.
11. **B** (*Level 3*) — Vanna = ∂Delta/∂σ = ∂Vega/∂S. It explains why an OTM option's delta shifts when implied volatility surges or collapses.
12. **D** (*Level 3*) — First- and second-order Taylor approximations leave out cross-derivatives (especially Vanna when spot plunges and IV spikes simultaneously) and third-order terms.
13. **B** (*Level 4*) — By put-call parity, Long Stock - Call = Short Put + PV(K). Both have capped upside above the strike and full downside exposure below the strike minus the premium collected.
14. **A** (*Level 4*) — Net option cost is $0. Below $95, the long 95 put caps the share loss at $100 - $95 = $5.00 per share ($500). Upside is capped at $108 (+$800).
15. **C** (*Level 4*) — A 100% ATM buy-write caps all upside every month and suffers whipsaw after sharp selloffs; a partial OTM overwrite retains upside participation while collecting income.
16. **A** (*Level 4*) — Deep ITM LEAPS calls deliver high delta per dollar of capital while placing the bulk of capital in T-bills, capping absolute dollar loss to the call premium paid (at the cost of losing dividends and paying extrinsic/financing cost).
17. **D** (*Level 5*) — Width = 10 pts ($1,000). Max profit = credit ($260). Max loss = width - credit = $1,000 - $260 = $740. Breakeven = short put strike - credit = 690 - 2.60 = 687.40.
18. **D** (*Level 5*) — Defined-risk credit spreads require margin equal to the maximum loss (difference between strikes × multiplier, less net credit received).
19. **C** (*Level 5*) — Higher IV on OTM puts raises put prices across the downside; however, because the further-OTM long put has an even higher IV on a steep smile, skew actually *reduces* the net credit of a narrow vertical slightly relative to flat vol while still leaving OTM put spreads richer than equidistant OTM call spreads.
20. **C** (*Level 6*) — Implied volatility embeds an insurance premium above average subsequent realised volatility; short-vol strategies collect this premium in normal regimes but face sharp left-tail losses during volatility shocks.
21. **A** (*Level 6*) — The front-month short call decays faster (net positive theta) and has higher gamma (net negative gamma), while the back-month long call has greater vega (net positive vega).
22. **D** (*Level 6*) — Because spot can breach only the put spread OR the call spread at expiration—not both—OCC/Cboe margin equals the greater spread width minus total credit received.
23. **A** (*Level 6*) — Event implied volatility collapses immediately once uncertainty resolves, causing large vega losses unless the realised price jump exceeds the straddle's breakeven cost.
24. **C** (*Level 7*) — A European cash-settled box spread has a fixed expiry payoff equal to the strike width ($100 × 100 = $10,000), regardless of where the index finishes. Buying it below $10,000 lends money at the implied interest rate.
25. **B** (*Level 7*) — Between the two strikes a 1×2 put ratio spread profits, but below the lower strike the unhedged second short put produces accelerating negative delta, negative gamma, and negative vega.
26. **D** (*Level 7*) — Cboe VIX futures and options are European cash-settled to the Wednesday morning Special Opening Quotation (SOQ), which can differ noticeably from Tuesday's close or intraday VIX.
27. **C** (*Level 7*) — Index puts hedge systematic market beta, not idiosyncratic company or sector risk; if your holdings underperform SPX, the index put may fail to offset portfolio losses.
28. **B** (*Level 8*) — 1 XSP contract notional = 697.41 × $100 = $69,741. Full 100% coverage = $1,000,000 / $69,741 ≈ 14.34 (14 contracts). A 50% partial overwrite = 7 contracts (~48.8% coverage).
29. **B** (*Level 8*) — Cboe CLL tracks the S&P 500 95-110 Collar: long S&P 500 (total return), long 3-month 5%-OTM puts on the March quarterly cycle, and short monthly 10%-OTM calls.
30. **C** (*Level 8*) — S&P 500 dividends (~1.2%–1.8% p.a.) are reinvested in Cboe BXM/BXMD/PUT/PPUT/CLL but excluded from the plain SPX price index; honest reporting must flag this explicitly.
31. **C** (*Level 8*) — When AUD weakens against USD, each USD of US equity/option value converts into more AUD, boosting AUD CAGR and typically cushioning global risk-off drawdowns.
32. **A** (*Level 9*) — FINRA Regulatory Notice 26-10 replaced day-trading margin rules and the $25k PDT rule with intraday margin standards effective 4 June 2026 (broker phase-in through 20 Oct 2027).
33. **B** (*Level 9*) — Broad-based index options use the 15% / 10% uncovered formula (lower than the 20% / 10% formula used for single-stock and narrow-based index options).
34. **B** (*Level 9*) — During crash events (like VIX jumping to 35.89), option premiums and margin requirements expand sharply at the exact moment account equity dips; a 50% buffer prevents margin calls and forced liquidation.
35. **C** (*Level 10*) — Delta hedging neutralises first-order direction, isolating the spread between realised variance (earned via re-hedging convexity) and implied variance (paid via theta decay).
36. **D** (*Level 10*) — Long-gamma dealers hedge counter-trend (stabilising); short-gamma dealers must hedge pro-cyclically (selling into drops and buying into rallies), which can accelerate intraday swings.
37. **D** (*Level 10*) — A valid volatility surface must produce non-negative butterfly/density prices across strikes and non-decreasing total variance across expirations.
38. **A** (*US Reg & Tax*) — Section 1256 contracts (including broad-based nonequity index options like SPX/XSP) receive year-end mark-to-market and 60/40 long-term/short-term treatment for US taxpayers. (Australian tax residents are taxed under ATO rules, not US 60/40, and must seek qualified tax advice.)
39. **A** (*US Reg & Tax*) — Without W-8BEN, US dividend withholding is 30%; with a valid W-8BEN claiming the US–Australia treaty, portfolio dividend withholding is reduced to 15%. Nonresident alien US capital gains are generally not subject to US tax unless effectively connected or 183-day presence applies.
40. **C** (*US Reg & Tax*) — AFSL general-advice educators must clearly disclose general-information-only framing, avoid personal advice or performance promises, and highlight options risks and the OCC ODD.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
