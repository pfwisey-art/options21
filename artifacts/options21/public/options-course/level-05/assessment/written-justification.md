# Level 5 assessment: written justification

## Task

Using your three spreads from the spread-design exercise, write **500 to 800 words** justifying the structure you would choose for the SPY target of US$620 in 45 days. Your justification must:

1. State your market view: direction, target, time frame and volatility view (implied versus historical).
2. Describe each candidate's construction, net debit or credit, maximum profit, maximum loss and break-even(s).
3. Compare probability of profit and expected value under market-implied pricing and under the historical volatility assumption, with and without your directional view.
4. Explain why the chosen structure fits the view better than the other two, including margin, assignment and gap risks.
5. Set out an entry, profit-taking, stop and adjustment plan.

Write as general education, not personal advice.

## Model answer

**View.** SPY is at US$600 and my analysis points to US$620 within 45 days, with support near US$590. At-the-money implied volatility is 18%, while realised volatility has been about 15%, so options look somewhat expensive if realised volatility stays near its recent level. My view is therefore moderately bullish, with a target, and mildly bearish on volatility.

**Candidates.** The bull call spread 600/620 costs 9.29 (US$929). Its maximum profit is US$1,071 at or above 620, its maximum loss is the US$929 debit, and it breaks even at 609.29. The bull put spread 590/570 collects 4.81 (US$481). Its maximum profit is US$481 anywhere above 590, its maximum loss is US$1,519 below 570, and it breaks even at 585.19. The broken-wing butterfly 600/615/640 costs 0.54 (US$54). It makes up to US$1,446 at 615, loses at most US$54 below 600 and US$1,054 at or above 640, and breaks even at 600.54 and 629.46.

**Probability and expected value.** Under market-implied pricing, all three have an expected value near zero, as fairly priced options should. The market-implied probability of profit is about 47% for the call spread, 72% for the put spread and 32% for the butterfly. Under the historical volatility of 15% with no directional drift, the call spread's expected value is about -US$120, the put spread's about -US$3 and the butterfly's about +US$41. Adding a bullish drift of 20% a year changes the picture: the call spread rises to about +US$172, the put spread to about +US$195, and the butterfly falls to about -US$46, because a move beyond 629 takes SPY past its upper break-even.

**Choice.** I would choose the **bull call spread 600/620**, provided I genuinely hold the directional view. It is the structure that pays most if the target is reached exactly: US$1,071 at 620, compared with US$481 for the put spread and US$946 for the butterfly. Its expected value is strongly positive under the drift forecast, and its maximum loss is limited to the debit, which is smaller than the put spread's maximum loss. Its weakness is that it needs SPY to rise: if SPY is unchanged at 600 it loses the full US$929, whereas the put spread would still keep its credit. If I were less confident about direction and more confident that volatility is overpriced, the bull put spread would be the better fit, since it profits even if SPY goes nowhere. I would not choose the butterfly here, because its profit depends on SPY finishing close to 615, and my target is 620 with a chance of overshooting.

**Risks.** The short 620 call is American-style, so it could be assigned early, most likely just before an ex-dividend date if it is in the money and its time value is below the dividend. If that happens I would be short 100 SPY but still hold the 600 call, so the loss stays defined, but I would need to manage the shares. At expiry, if SPY is close to 620 I face pin risk, so I would close before the expiry close. A gap down through 600 would lose most of the debit. The Reg T requirement is the debit, US$929, which is also the maximum loss.

**Plan.** Enter as one complex order with a net debit limit near 9.29. Take profits if the spread reaches about 60% to 75% of its maximum value (roughly US$640 to US$800 profit), rather than waiting for the last dollar, which arrives slowly. Exit if SPY closes below the 590 support, since that invalidates the bullish view, or if the spread loses about half its value. If SPY reaches 620 early, consider rolling up and out to a higher spread if the view remains bullish. Review the position weekly and record the outcome against this plan.

This is a worked example for education, not a recommendation.

## Rubric (20 marks)

| Criterion | Excellent (4) | Satisfactory (2-3) | Needs work (0-1) |
|---|---|---|---|
| Market view | Direction, target, time frame and IV versus historical volatility stated clearly | View stated but missing one element | No clear view |
| Structure description | All three candidates with correct legs, net, max profit/loss and break-evens | Mostly correct, minor errors | Legs or figures wrong |
| Probability and expected value | Correct comparison under market and historical assumptions, with and without drift, and correct interpretation | Comparison present but interpretation weak | Missing or incorrect |
| Justification of choice | Choice clearly matched to the view, with trade-offs against the other two and risks (margin, assignment, gaps) | Choice stated with some reasoning | Choice unjustified |
| Trade plan | Entry, profit-taking, stop and adjustment rules, consistent with the structure | Plan present but incomplete | No plan |

Pass mark: 14/20. Arithmetic should match the worked solution within rounding.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
