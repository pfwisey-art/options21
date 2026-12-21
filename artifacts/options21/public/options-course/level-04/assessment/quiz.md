# Level 4 quiz

Thirty multiple-choice questions on Level 4. The [interactive version](quiz.html) marks each answer and explains it.

1. A long call's maximum loss is:
   - a) Unlimited
   - b) The strike price
   - c) The premium paid
   - d) The strike minus the premium

   **Answer:** c. The buyer can only lose what was paid for the option; the payoff floor at expiry is zero.

2. You buy a 100 call for 3.20. The break-even at expiry is:
   - a) 103.20
   - b) 100.00
   - c) 96.80
   - d) 106.40

   **Answer:** a. Call break-even = strike + premium = 100 + 3.20 = 103.20.

3. You buy a 50 put for 1.80. The maximum profit per contract is:
   - a) US$180
   - b) US$5,000
   - c) US$4,820
   - d) Unlimited

   **Answer:** c. The most a put can be worth is the strike (if the stock goes to zero): (50 − 1.80) × 100 = US$4,820.

4. Which has the largest potential loss?
   - a) Long put
   - b) Short uncovered call
   - c) Cash-secured put
   - d) Covered call

   **Answer:** b. A short uncovered call loses more the further the stock rises, with no upper limit.

5. Under Reg T, a short uncovered equity put with the stock at 100, strike 95 and premium 2.00 needs at least:
   - a) US$1,150
   - b) US$1,500
   - c) US$1,700
   - d) US$2,200

   **Answer:** c. Test A: 2 + 20% × 100 − 5 OTM = 17. Test B: 2 + 10% × 95 = 11.50. The greater, 17 × 100 = US$1,700 (Cboe Margin Manual).

6. For broad-based index options, the Reg T uncovered percentage is:
   - a) 10%
   - b) 25%
   - c) 20%
   - d) 15%

   **Answer:** d. Broad-based index options use 15% of the index value instead of 20%.

7. Portfolio margin for an individual stock stresses the position across:
   - a) ±15%
   - b) ±8%
   - c) ±10%
   - d) ±6%

   **Answer:** a. FINRA Rule 4210(g) uses ±15% for equities; high-cap broad-based indices use +6%/−8% and other broad-based indices ±10%.

8. A covered call on 100 shares at US$50.00 with the 52.5 call sold for 1.00 and 30 days to expiry has a static return of:
   - a) 1.0%
   - b) 7.0%
   - c) 5.0%
   - d) 2.0%

   **Answer:** d. Static return = premium ÷ share price = 1.00 ÷ 50 = 2.0%.

9. Same covered call: the if-called return is:
   - a) 2.0%
   - b) 5.0%
   - c) 24.3%
   - d) 7.0%

   **Answer:** d. If called: (premium + strike − price) ÷ price = (1 + 2.5) ÷ 50 = 7.0%.

10. Same covered call: the annualised static return (simple, 365/30) is about:
   - a) 24.3%
   - b) 12.2%
   - c) 36.5%
   - d) 85.2%

   **Answer:** a. 2.0% × 365/30 = 24.3%. Annualising does not mean you will earn it every month.

11. Early assignment of a short in-the-money call is most likely:
   - a) Right after the trade
   - b) Just before an ex-dividend date
   - c) When IV rises
   - d) On a Monday

   **Answer:** b. A call holder may exercise early to capture the dividend when the remaining time value is less than the dividend.

12. The Cboe BXM index tracks:
   - a) Buying puts on the S&P 500
   - b) A 95-110 collar
   - c) Writing one-month at-the-money S&P 500 calls against the index
   - d) Writing 30-delta calls

   **Answer:** c. BXM is the S&P 500 BuyWrite Index: hold the index and sell near-term at-the-money SPX calls.

13. Selling a cash-secured put on a stock at 40 with the 38 put at 0.90. The effective purchase price if assigned is:
   - a) 38.00
   - b) 37.10
   - c) 38.90
   - d) 40.00

   **Answer:** b. Strike − premium = 38 − 0.90 = 37.10.

14. In the wheel strategy, after a put is assigned you next:
   - a) Buy another put
   - b) Buy a protective call
   - c) Sell a covered call on the shares
   - d) Close the account

   **Answer:** c. The wheel alternates cash-secured puts and covered calls on the assigned shares.

15. The Cboe PUT index tracks:
   - a) Selling one-month at-the-money SPX puts collateralised by Treasury bills
   - b) Buying protective puts
   - c) Selling 5% out-of-the-money puts weekly
   - d) A put ratio spread

   **Answer:** a. PUT is the S&P 500 PutWrite Index: cash-secured at-the-money SPX puts, rolled monthly.

16. A protective put's maximum loss is:
   - a) Unlimited
   - b) Share price − strike + put premium
   - c) The put premium only
   - d) Zero

   **Answer:** b. You can lose the gap down to the strike plus the cost of the put.

17. A zero-cost collar is built by:
   - a) Buying a call and a put at the same strike
   - b) Buying a put and selling a call whose premium roughly equals it
   - c) Selling two calls
   - d) Buying a put spread

   **Answer:** b. The call sold pays for the put bought; the price is a cap on the upside.

18. The Cboe CLL index models a collar with:
   - a) 95% puts (quarterly) and 110% calls (monthly)
   - b) 5% OTM puts and 5% OTM calls
   - c) At-the-money puts and calls
   - d) LEAPS puts

   **Answer:** a. CLL buys 95%-of-index quarterly puts and sells 110% monthly calls.

19. Put-call parity for European options says C − P equals:
   - a) S − K
   - b) S − PV(K)
   - c) K − S
   - d) PV(S) − K

   **Answer:** b. C − P = S − K·e^(−rT) (ignoring dividends). This is why call + short put = synthetic stock.

20. A synthetic long stock is:
   - a) Long call + long put
   - b) Long call + short put, same strike and expiry
   - c) Short call + long put
   - d) Long stock + short call

   **Answer:** b. Long call plus short put has delta about +1 and an almost linear payoff like shares.

21. A stock replacement call is typically chosen with a delta of about:
   - a) 0.80 to 0.90
   - b) 0.50
   - c) 0.20
   - d) 1.50

   **Answer:** a. A deep in-the-money call with delta around 0.8–0.9 behaves much like the shares for a fraction of the capital.

22. Equity LEAPS can be listed with up to:
   - a) 9 months
   - b) 12 months
   - c) 39 months
   - d) 15 years

   **Answer:** c. Cboe lists equity LEAPS up to 39 months out, with January expiries. FLEX options can go up to 15 years.

23. When you buy an option with more than nine months to expiry, Reg T may let you borrow:
   - a) 0%
   - b) 50% of the cost
   - c) 25% of the cost
   - d) 75% of the cost

   **Answer:** c. Long options over nine months are 75% marginable: you pay 75% and may borrow 25%.

24. A stock repair on shares bought at 50, now 40, typically uses:
   - a) Buy 1 40 call, sell 2 45 calls
   - b) Buy 2 40 puts
   - c) Sell 1 40 put
   - d) Buy 1 50 call

   **Answer:** a. The 1×2 call ratio at the current price and halfway back costs little and doubles the recovery rate up to 45.

25. The main cost of a stock repair is:
   - a) A large premium
   - b) Margin interest
   - c) Unlimited risk
   - d) Giving up gains above the upper strike

   **Answer:** d. Above the upper strike the gains are capped; the structure costs little or nothing in premium.

26. A covered strangle's downside risk below the put strike is:
   - a) About twice that of owning 100 shares
   - b) The same as owning 100 shares
   - c) Zero
   - d) Capped at the premium

   **Answer:** a. Below the put strike the assigned put adds a second 100 shares of exposure.

27. Which position is short volatility (negative vega)?
   - a) Long call
   - b) Protective put
   - c) Long put
   - d) Covered call

   **Answer:** d. Selling the call makes a covered call short vega: it benefits if implied volatility falls.

28. US equity options normally stop trading at:
   - a) 9:30 am ET
   - b) 4:00 pm AWST
   - c) Midnight ET
   - d) 4:00 pm ET, which is 5:00 am AWST the next day under US standard time

   **Answer:** d. The regular session ends at 4:00 pm ET; Perth is 13 hours ahead of EST, so that is 5:00 am AWST the next morning (4:00 am when US daylight time applies).

29. A short option that expires US$0.01 in the money is:
   - a) Always worthless
   - b) Subject to automatic exercise by OCC unless the holder instructs otherwise
   - c) Cancelled
   - d) Settled in cash

   **Answer:** b. OCC's exercise-by-exception procedure automatically exercises equity options US$0.01 or more in the money, so the writer will usually be assigned.

30. The best reason to replace an uncovered call with a call spread is:
   - a) Higher premium
   - b) It needs no approval
   - c) It removes assignment risk
   - d) It caps the maximum loss

   **Answer:** d. Buying a higher call defines the risk at the strike difference less the net credit.

## Sources

1. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
2. FINRA, *Rule 4210. Margin Requirements (including paragraph (g), portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
3. Cboe Global Indices, *Cboe BuyWrite Indices methodology (BXM, BXY, BXMD)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_BuyWrite_Indices_Methodology.pdf> (accessed 17 December 2026).
4. Cboe Global Indices, *Cboe S&P 500 PutWrite Index (PUT) methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/PUT_Methodology.pdf> (accessed 17 December 2026).
5. Cboe, *CBOE S&P 500 95-110 Collar Index (CLL) description*, <https://cdn.cboe.com/resources/indices/documents/newcollardescriptionoct1909.pdf> (accessed 17 December 2026).
6. Cboe Global Markets, *Equity LEAPS Options product specifications*, <https://www.cboe.com/tradable_products/equity_indices/leaps_options/specifications> (accessed 17 December 2026).
7. Options Industry Council, *Stock Repair (Covered Ratio Spread)*, <https://www.optionseducation.org/strategies/all-strategies/stock-repair> (accessed 17 December 2026).
8. Options Industry Council, *Covered Strangle (Covered Combination)*, <https://www.optionseducation.org/strategies/all-strategies/covered-strangle-covered-combination> (accessed 17 December 2026).
9. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
10. Options Industry Council, *Put/Call Parity*, <https://www.optionseducation.org/advancedconcepts/put-call-parity> (accessed 17 December 2026).

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
