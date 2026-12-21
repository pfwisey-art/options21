# Module 3: Strike and width selection

*Level 5: Vertical and directional spreads · Module 3 of 8 · US listed options · about 18 minutes*

How to choose strikes and width: the trade-off between probability of profit and reward-to-risk, why market-priced spreads have an expected value near zero, and how your own volatility forecast changes the answer.

**Learning objectives.** By the end of this module you will be able to:

- Calculate reward-to-risk and break-even for a range of strike choices
- Estimate probability of profit from option prices and explain why it falls as reward-to-risk rises
- Compute the expected value of a spread under market-implied and historical volatility assumptions
- Choose a spread width to match a price target and risk budget

**Watch:** [Probability, payoff and expected value (animated explainer, 72 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## The strike decision

Once you know your direction, the strikes decide everything else: the cost, the break-even, the maximum profit and the probability of making money. The OIC puts the trade-off simply: a deeper in-the-money call spread costs more but is more likely to finish with both legs in the money, while a further out-of-the-money spread costs less and offers a larger potential return relative to its cost but is less likely to pay; neither is inherently better [1]. This module puts numbers on that trade-off.

## Five bull call spreads, one view

All spreads below are 10 points wide on the Level 5 teaching stock (XYZ at US$100, 45 days, 25% at-the-money IV with skew; illustrative prices). The probability of profit is the **market-implied** probability that XYZ finishes above the break-even, read from the option prices themselves.

| Spread | Debit | Max profit | Max loss | Reward:risk | Break-even | Market-implied POP |
|---|---|---|---|---|---|---|
| 90/100 | 7.42 | US$258 | US$742 | 0.35:1 | US$97.42 | 67% |
| 95/105 | 5.44 | US$456 | US$544 | 0.84:1 | US$100.44 | 53% |
| 100/110 | 3.22 | US$678 | US$322 | 2.1:1 | US$103.22 | 40% |
| 105/115 | 1.46 | US$854 | US$146 | 5.8:1 | US$106.46 | 25% |
| 110/120 | 0.49 | US$951 | US$49 | 19.4:1 | US$110.49 | 12% |

![Probability of profit versus reward-to-risk](images/m03-pop-vs-reward.png "As the strikes move up, reward-to-risk improves from 0.35:1 to more than 19:1, while the market-implied chance of profit falls from 67% to 12%.")

Moving the strikes up trades probability for payoff, smoothly and predictably. There is no spread on this list that is both likely to win and pays well when it does.

## Where the probabilities come from

A **probability of profit** (POP) is only as good as the distribution behind it. There are two common sources.

**Market-implied.** Option prices contain the market's risk-neutral distribution. The price of a very tight call spread, divided by its width and grossed up for interest, is the probability of finishing above that strike; in the limit, the probability that S_T > K is −e^(rT) × ∂C/∂K. Rubinstein (1994) showed how to recover a full implied distribution from option prices, and that the post-1987 S&P 500 distribution is strongly skewed to the left [2]. Because it uses the skewed prices, the market-implied POP of a bullish spread is a little higher, and the chance of a large fall a lot higher, than a simple bell curve would suggest.

**Your forecast.** Most platforms quote a POP from a lognormal model using one volatility number, either implied or historical. If you believe a stock will move at 20% volatility, a lognormal with 20% volatility is your distribution.

![Market-implied and lognormal distributions](images/m03-distributions.png "The market-implied distribution (gold) from the skewed prices has a fatter left tail and a peak slightly above the current price. A lognormal forecast with 20% volatility (teal dashed) is narrower. The bull put 100/90 (violet) loses only if XYZ falls into that left tail.")

> **Warning.** A broker's "probability of profit" is a model output, not a fact. Check which volatility it uses, whether it includes skew, and whether it is the probability of any profit at expiry or of reaching a profit target before expiry.

## Expected value: why fair prices give about zero

The **expected value** (EV) of a spread is the probability-weighted average of its P&L at expiry. Under the market-implied distribution the answer is almost exactly zero, because the option prices are, by construction, the discounted expected payoffs under that distribution. The only residue is interest: the 100/110 spread's market-implied EV is about **+US$1.60**, which is just the interest on the US$322 paid.

That gives a useful identity: for a fairly priced spread,

POP × average win ≈ (1 − POP) × average loss.

A 67% spread wins small and loses big; a 12% spread loses small and wins big. **Probability of profit on its own tells you nothing about whether a trade is good.** A trade only has positive expected value if your forecast is better than the market's.

> **Key point.** Compare every spread under two distributions: the market's (implied volatility and skew) and yours (for example, historical or forecast volatility and any directional drift). The difference between the two EVs is your estimated edge, and it is only as good as your forecast.

## Expected value under your forecast

Suppose your research says XYZ will actually move at **20%** volatility over the next 45 days, below the 25% the options imply. That gap between implied and realised volatility is common: academic studies find that index options have historically been priced above the volatility that followed, so that option buyers earned negative average returns, especially on puts [3].

| Spread | Market-implied EV | EV, forecast A (20% vol, no drift) | EV, forecast B (20% vol, +15% a year drift) |
|---|---|---|---|
| Bull call 95/105 (debit 5.44) | ≈ US$0 | −US$29 | +US$41 |
| Bull call 100/110 (debit 3.22) | ≈ US$0 | −US$50 | +US$12 |
| Bull call 105/115 (debit 1.46) | ≈ US$0 | −US$37 | +US$1 |
| Bull put 100/95 (credit 1.68) | ≈ US$0 | −US$6 | +US$27 |
| Bull put 100/90 (credit 2.53) | ≈ US$0 | +US$13 | +US$64 |
| Bull put 95/85 (credit 1.23) | ≈ US$0 | +US$42 | +US$66 |
| Bull put 90/80 (credit 0.54) | ≈ US$0 | +US$37 | +US$44 |

![Expected value under two forecasts](images/m03-ev-compare.png "With realised volatility of 20% against 25% implied (forecast A, teal), out-of-the-money debit spreads lose and most credit put spreads gain. Adding a bullish drift (forecast B, violet) makes every bullish spread positive.")

Three lessons follow:

1. **A volatility view favours one side.** If you expect realised volatility below implied, credit spreads (short options) have the edge; if above, debit spreads do.
2. **A directional view helps all bullish spreads,** but helps the out-of-the-money debit spreads least in this example because they need a large move.
3. **Small numbers, real uncertainty.** An edge of US$13 to US$42 a spread can vanish with slippage, and a forecast of 20% volatility might be wrong. Expected value is a guide to structure, not a promise.

> **Try it.** The Vertical spread analyser prices any vertical off a skewed curve and shows POP and EV under the market and under your own volatility and drift. Reproduce the table above, then change the forecast volatility to 30% and watch the signs flip.

## Choosing the width

The width sets how far the payoff reaches. Holding the long strike at 100:

| Spread | Debit | Max profit | Reward:risk | Market-implied POP |
|---|---|---|---|---|
| 100/105 | 2.15 | US$285 | 1.3:1 | 45% |
| 100/110 | 3.22 | US$678 | 2.1:1 | 40% |
| 100/120 | 3.71 | US$1,629 | 4.4:1 | 37% |

![Choosing the width](images/m03-width.png "From the 100 strike, a 5-point spread is cheap with a low ceiling; a 20-point spread costs a little more, reaches much further and starts to behave like the long call.")

Practical guidelines used by many traders, not rules:

- Place the **short strike near your price target**: beyond it you are paying for upside you do not expect.
- Size by **maximum loss**, not by number of contracts: if your risk budget for the idea is US$1,000, three 100/110 spreads (US$966) fit; one 90/100 spread already uses US$742.
- Prefer strikes with **tight quotes and open interest**. A wide bid-ask on either leg can consume most of a small edge.
- Remember the **expiry**: the same strikes with more time cost more and have flatter T+0 curves (Module 4).

## Summary

- Moving a spread's strikes further out of the money raises reward-to-risk and lowers the probability of profit; neither choice is inherently better [1].
- Market-implied probabilities come from option prices (S_T > K has probability −e^(rT) ∂C/∂K) and include the skew [2].
- At market prices every spread has an expected value near zero: POP × average win ≈ (1 − POP) × average loss.
- An edge exists only if your forecast differs from the market's; if realised volatility runs below implied, credit spreads gain, as the academic evidence on option returns suggests has often been the case [3].
- Put the short strike near your target, size by maximum loss and favour liquid strikes.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Vertical spread analyser](../tools/vertical-spread-analyser.html)

## Sources

1. Options Industry Council, *September Office Hours FAQs: Volatility Crush, Assignment Risk and Vertical Spreads (October 2026)*, <https://www.optionseducation.org/news/september-office-hours-faqs-volatility-crush,-assignment-risk-and-vertical-spreads> (accessed 17 December 2026).
2. Rubinstein, M., *Implied Binomial Trees, Journal of Finance 49(3), 1994*, <https://doi.org/10.1111/j.1540-6261.1994.tb00079.x> (accessed 17 December 2026).
3. Coval, J. and Shumway, T., *Expected Option Returns, Journal of Finance 56(3), 2001*, <https://doi.org/10.1111/0022-1082.00352> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
