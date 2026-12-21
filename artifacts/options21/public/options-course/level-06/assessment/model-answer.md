# Level 6 assessment: model answer (paper-trade assignment)

This model answer uses hypothetical figures so that every number can be reproduced. All values are computed with Black-Scholes (r = 4%, European exercise, no dividends) by the course's assessment script.

## Trade 1: long straddle through earnings (XYZ)

**Rationale.** XYZ reports after the US close on a Wednesday (about 5:00 am AWST Thursday in December). The 7-day expiry trades at 60% IV against about 35% for expiries without the event, so the market prices an event-day move of about 7%. XYZ's last eight reactions averaged 9%, so the straddle looks cheap relative to history, even though IV rank is high.

**Plan.** Buy 1 XYZ 100 call and 1 XYZ 100 put, 7 days to expiry, at a combined model value of **$663** (debit). Maximum loss is the debit; the exit is the morning after the report regardless of the result.

**Result and attribution.** The stock opens at 106 (+6%) and IV collapses to 32%. The straddle is worth $635.

| Effect | Calculation | P&L |
|---|---|---|
| Price | Revalue at S = 106, 7 days, IV 60% | +$185 |
| Time | Then move to 6 days | −$39 |
| Implied volatility | Then drop IV to 32% | −$173 |
| **Total** | Exit value − entry value | **−$27** |

**Review.** The 6% move was slightly *smaller* than the roughly 7% priced in. The price effect was large and positive, but the IV crush and a day of decay more than wiped it out, leaving a small loss. The lesson: a long straddle into earnings needs the move to beat the *priced* move, not just to be large. A calendar (selling the event expiry) would have profited from the crush instead.

## Trade 2: SPY iron condor (short volatility, defined risk)

**Rationale.** SPY at 600 with 30-day IV 16% and IV rank 70, after a sell-off; term structure normal; neutral view. The matrix points to an iron condor.

**Plan.** Buy 555 put, sell 565 put, sell 635 call, buy 645 call, 30 days. Model credit **$149**. Reg T requirement = the 10-point width × 100 = $1,000 less the credit applied. Maximum loss = $1,000 − $851. Exit at a 21-day time stop, or earlier if SPY trades through either short strike.

**Result and attribution.** After 21 days SPY is 612 and IV is 13%; the condor is closed with 9 days left (model value $18, a buy-back cost).

| Effect | Calculation | P&L |
|---|---|---|
| Price | Revalue at S = 612, 30 days, IV 16% | −$53 |
| Time | Then move to 9 days | +$160 |
| Implied volatility | Then drop IV to 13% | +$25 |
| **Total** | Entry credit − exit cost | **+$131** |

**Review.** Time decay did most of the work and falling IV helped. The rally toward the short call cost money; had SPY kept rising through 620, the plan would have been to close or roll the call side. A full answer would also note the order of revaluation changes the split slightly, which is normal.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
