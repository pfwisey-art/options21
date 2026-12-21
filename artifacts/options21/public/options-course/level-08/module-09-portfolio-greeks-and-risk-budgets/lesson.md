# Module 9: Portfolio Greeks and risk budgets

*Level 8: Options in investment portfolios · Module 9 of 11 · US listed options · about 16 minutes*

Adding up a portfolio's shares and option overlays in one unit: beta-weighted delta to the S&P 500, aggregate theta and vega, and risk budgets set for each program and for the whole book.

**Learning objectives.** By the end of this module you will be able to:

- Calculate beta-weighted delta in SPY share equivalents for shares and options
- Aggregate theta, vega and gamma across a portfolio's overlays
- Set risk limits per program and for the whole book
- Read a daily risk report and a whole-book scenario

**Watch:** [One number for the whole book (animated explainer, 68 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## One unit for the whole book

By this point a portfolio may hold shares, covered calls, index puts and a collar, each run as a separate program. Each has its own delta, theta and vega, and each is quoted on a different underlying. To answer "how much market risk do I have?", convert everything to a common unit.

The standard unit is **beta-weighted delta**: the number of shares of a benchmark, here SPY, that would gain or lose the same amount as the position for a given move in the S&P 500 [1].

**Beta-weighted delta (SPY shares) = position delta in shares × beta × (underlying price ÷ SPY price)**

For shares, the position delta is the number of shares. For options, it is the option's delta × contracts × 100. Beta links each underlying to the S&P 500.

## A worked portfolio

> **Worked example.** An illustrative US$996,000 book (not market data; SPY 680):
>
> | Position | Beta | Beta-weighted delta (SPY shares) |
> |---|---|---|
> | 1,000 AAPL at 270 | 1.10 | +437 |
> | 500 MSFT at 480 | 1.00 | +353 |
> | 1,000 NVDA at 180 | 1.80 | +476 |
> | 450 SPY at 680 | 1.00 | +450 |
> | Short 4 SPY 698 calls, 30 days (overwrite) | 1.00 | −122 |
> | Long 14 XSP 662.5 puts, 91 days (hedge) | 1.00 | −351 |
> | Short 10 NVDA 210 calls, one year (collar) | 1.80 | −225 |
> | Long 10 NVDA 160 puts, one year (collar) | 1.80 | −137 |
> | **Whole book** | | **+881** |
>
> The shares alone are equivalent to about 1,716 SPY shares. With the overlays, the book behaves like **881 SPY shares**, about US$599,000 of S&P 500 exposure. A 1% move in the S&P 500 is worth roughly US$6,000 to the book today, not the US$11,700 the shares alone would suggest.

![Beta-weighted delta of a portfolio](images/m09-bw-delta.png "Each holding and overlay converted to SPY share equivalents. The overlays remove almost half of the shares' market exposure.")

Delta changes as prices move, which is why the same calculation must be repeated daily. Beta is estimated from past returns and is itself uncertain: NVDA's beta of 1.8 here is illustrative.

## Theta, vega and gamma across the book

The other Greeks add up directly in dollars (Black-Scholes values from the same example):

| Greek | Meaning for the book | Book total |
|---|---|---|
| **Theta** | Dollars gained or lost per day from time decay, all else equal | −US$43 a day |
| **Vega** | Dollars gained or lost per one-point rise in implied volatility | +US$1,155 |
| **Gamma** | Change in beta-weighted delta for a 1% S&P 500 move | +13.6 SPY shares |

The short calls earn theta (+US$77 and +US$48 a day) and lose if volatility rises; the long puts cost theta (−US$133 and −US$35 a day) and gain if volatility rises. Together the book is **long volatility**: it pays a little each day for protection that gains if markets become turbulent. That is a deliberate choice in this portfolio's policy, not an accident, and it is the kind of fact a per-program view hides.

## Risk budgets

A **risk budget** is a set of limits, written in the overlay policy, for each Greek, both for each program and for the whole book. Example limits for this portfolio:

![Daily risk report](images/m09-risk-report.png "A daily report compares the book's Greeks with the limits in the policy. Here every measure is within its budget.")

- **Delta**: whole book between +600 and +1,600 SPY shares (about 40% to 110% of the shares' exposure).
- **Theta**: the protection program may cost no more than US$150 a day, about 5.5% of the portfolio a year.
- **Vega**: between −US$2,000 and +US$3,000 per volatility point, so no program turns the book into a large short-volatility bet.
- **Gamma**: no worse than −60 SPY shares per 1% move, to limit how quickly a short-option book's delta can run away in a fast market.

Program limits stop one overlay growing quietly. For example, the overwrite program might be limited to calls on no more than 50% of each holding and a maximum short vega of −US$1,000. Whole-book limits catch combinations: three overlays, each within its own budget, can still add up to more short volatility than the investor intended.

> **Key point.** Limits are set when you are calm and enforced when you are not. The report's job is to say "within" or "breach", and the policy's job is to say what happens on a breach (reduce, hedge or stop writing).

## Whole-book scenarios

Greeks describe small moves. For large moves, revalue every position at each scenario. With each stock moving by its beta times the index move, and the options revalued one week later at unchanged implied volatility:

![Whole-book scenario](images/m09-scenario.png "Book profit and loss for S&P 500 moves from −25% to +15%. The overlays cut the loss in a 20% fall from about US$233,000 to about US$58,000, and give up part of the gain in a rally.")

At a 20% fall in the S&P 500, the shares alone lose about US$233,000 and the hedged book about US$58,000. Level 9 extends this into full stress tests, including implied-volatility shocks and correlation breaks, and gives you a tool to run them.

> **Try it.** The [beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html) converts a portfolio's beta and value into SPX, XSP or SPY contracts; Level 9's stress-test tool revalues a whole book.

## Summary

- Beta-weighted delta converts every share and option into SPY share equivalents so the whole book can be read as one number.
- Theta, vega and gamma add up directly; the total reveals whether the book is long or short volatility.
- Risk budgets set limits per program and for the whole book, with a written action on a breach.
- Greeks are local; revalue the whole book in scenarios for large moves.
- Recalculate daily, because delta and beta both change.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html)

## Sources

1. Lawrence G. McMillan, *Options as a Strategic Investment, 5th edition (Prentice Hall Press, 2012)*, <https://www.optionstrategist.com/products/options-as-a-strategic-investment> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
