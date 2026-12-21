# Module 7: Concentrated positions

*Level 8: Options in investment portfolios · Module 7 of 11 · US listed options · about 17 minutes*

Protecting a large single holding, such as employee shares, an inheritance or a founder's stake, with collars and staged hedging, and the assignment, liquidity and tax issues that come with them.

**Learning objectives.** By the end of this module you will be able to:

- Explain why a concentrated holding carries risk that diversification would remove
- Construct a zero-cost collar and read the floor and cap
- Design a staged hedging plan in tranches
- Identify assignment, liquidity and tax issues in collaring a concentrated position

**Watch:** [Collaring a concentrated holding (animated explainer, 67 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Why concentration needs special treatment

A **concentrated position** is a single holding large enough that its own fortunes, rather than the market's, drive the investor's wealth. It often arises for good reasons: employee shares and options accumulated over a career, an inheritance, a founder's stake, or one early investment that grew. Single stocks routinely fall far more than the market; a diversified index spreads that **idiosyncratic risk** across hundreds of companies, a concentrated holding does not.

Three things make the obvious answer (sell and diversify) hard:

- **Tax.** Shares held for years may carry a large unrealised capital gain.
- **Restrictions.** Employees and directors face trading blackouts, lock-ups and employer approval rules; some cannot trade options on their employer's shares at all.
- **Attachment.** Investors often believe in the company and do not want to give up the upside.

Options cannot remove these constraints, but they can limit the downside while the investor diversifies in an orderly way [1].

## The collar

A **collar** combines the holding with a long put (the floor) and a short call (the cap). A **zero-cost collar** chooses strikes so the call premium pays for the put [2][3].

> **Worked example.** An investor holds 20,000 NVDA shares at US$180, worth **US$3.6 million** (illustrative, not market data). One-year options are priced with Black-Scholes at r 3.9%, with implied volatility of 50.4% for the 160 put and 41.5% for the 210 call, reflecting the usual skew in which downside puts carry higher volatility than upside calls.
>
> - **Buy 200 one-year 160 puts** at 21.75: cost US$435,000.
> - **Sell 200 one-year 210 calls** at 21.58: receive US$431,600.
> - **Net cost: US$3,467**, about 0.1% of the holding's value.
>
> For the next year, the holding is worth at least 160 × 20,000 = **US$3.2 million** and at most 210 × 20,000 = **US$4.2 million**, before the small net premium.

![A zero-cost collar on a concentrated holding](images/m07-collar.png "Value of 20,000 NVDA shares in one year, unhedged and with a 160/210 zero-cost collar. Value is held between a US$3.2 million floor and a US$4.2 million cap.")

## The floor-cap trade-off

At zero net cost, a higher floor forces a lower cap. Using the same illustrative volatility assumptions, one-year zero-cost collars on NVDA at 180 run from a 130 floor with a cap near 237, to a 175 floor with a cap near 196.

| Floor (put strike) | 130 | 140 | 150 | 160 | 170 | 175 |
|---|---|---|---|---|---|---|
| Floor as % of price | 72% | 78% | 83% | 89% | 94% | 97% |
| Zero-cost cap (call strike) | 236.8 | 227.5 | 218.4 | 209.5 | 200.7 | 196.3 |
| Cap as % of price | 132% | 126% | 121% | 116% | 112% | 109% |

![The zero-cost collar trade-off](images/m07-frontier.png "Each point is a one-year zero-cost collar on NVDA at 180. Raising the floor from 72% to 97% of today's price pulls the cap down from 132% to 109%.")

Choose the floor first, from the loss the investor cannot afford, and accept the cap it implies. Choosing the cap first tends to leave too little protection.

## Staged hedging

Putting the whole collar on in one day concentrates a second risk: the strikes and volatility on that day. **Staged hedging** collars the holding in tranches, for example a third now, a third in three months and a third in six, and staggers the expiries so the tranches roll at different times. The investor can also combine collars with a planned sale schedule, selling a tranche each year as the collars expire.

![Staged hedging](images/m07-staged.png "Collaring a concentrated holding in three tranches spreads the timing risk of the strikes and makes it easier to sell in stages.")

## Practical issues

- **Early assignment of the short calls.** NVDA options are American-style. If the shares rise well above the cap, the calls can be assigned, forcing a sale of shares with a large gain. Plan whether to let that happen or to roll the calls up and out, which costs money.
- **Liquidity and size.** 200 contracts in a single strike is large for some stocks. Split across strikes and expiries, work orders patiently (Level 9, Module 6), or use **FLEX options**, which allow custom strikes and dates on Cboe [4].
- **Margin.** A collar whose calls are covered by the shares needs no margin on the call; the put is paid in full. Brokers' treatment of collars on restricted shares varies.
- **Employer rules.** Many companies prohibit employees and directors from hedging their own shares. Check the share plan and trading policy first.
- **Dividends.** Expected dividends lower call prices and raise put prices, so a dividend-paying stock tends to need a lower cap for the same floor.

## Rolling and managing a collar near expiry

A collar is rarely a single trade left to expire untouched. Three outcomes arise as expiry approaches:

- **The share finishes between the strikes.** Both options expire worthless. The holder keeps the shares and decides whether to sell a planned tranche, leave them unhedged, or write a new collar for the next period.
- **The share finishes below the put strike.** The put can be exercised to sell the shares at the floor, or closed for its intrinsic value to keep the shares while collecting the cash offset — a choice that depends on whether the holder wants to reduce the position or keep deferring tax.
- **The share finishes above the call strike.** The shares will be called away at the cap unless the holder buys back the call before expiry, which costs the amount above the strike and turns the cap into a cash outlay rather than a sale.

> **Australian note.** Australians with US employee share plans (for example through a US parent company) face both the plan rules and Australian tax rules for employee share schemes and options. Collars, call assignment and staged sales can each be taxable events. This is an area for a registered tax agent and, ideally, a licensed adviser who can give personal advice.

## Summary

- A concentrated holding carries single-company risk that diversification would remove; tax, restrictions and attachment often delay selling.
- A zero-cost collar sets a floor with a put and pays for it with a call that caps the upside.
- At zero cost, a higher floor means a lower cap; choose the floor first.
- Staged hedging in tranches spreads the timing risk and supports a gradual sale plan.
- Watch early assignment, liquidity, employer rules and tax before collaring.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Beta-weighted hedge calculator](../tools/hedge-ratio-calculator.html)

## Sources

1. Lawrence G. McMillan, *Options as a Strategic Investment, 5th edition (Prentice Hall Press, 2012)*, <https://www.optionstrategist.com/products/options-as-a-strategic-investment> (accessed 17 December 2026).
2. Options Industry Council, *Collar strategy*, <https://www.optionseducation.org/strategies/all-strategies/collar-protective-collar> (accessed 17 December 2026).
3. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
4. Cboe Global Markets, *FLEX Options*, <https://www.cboe.com/tradable-products/equity-indices/flex-options/specifications> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
