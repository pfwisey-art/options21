# Module 4: How verticals behave through time

*Level 5: Vertical and directional spreads · Module 4 of 8 · US listed options · about 19 minutes*

How a vertical's value converges to its width or to zero, why the last part of the profit arrives late, and how delta, gamma, theta and vega of a spread change with price and time.

**Learning objectives.** By the end of this module you will be able to:

- Describe how a vertical spread's value converges to its width or zero as expiry approaches
- Explain why an in-the-money spread trades well below its width until late in its life
- Interpret the delta and gamma profile of a spread at different times to expiry
- Identify where a spread's theta and vega change sign and use it in trade management

**Watch:** [A spread through time (animated explainer, 67 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Two fixed end points

A vertical spread has a simple life. At expiry it is worth between zero and its width: for the 100/110 bull call spread, between 0 and 10.00 per share (US$0 to US$1,000 per contract). Before expiry its value is somewhere in between, and how fast it moves towards one end or the other depends on the share price and the time left. Understanding that path explains when to take profits, when to cut losses and why expiry week is different.

All figures use the Level 5 teaching example: bull call spread 100/110 bought for 3.22, XYZ at US$100 at entry, 45 days to expiry, Black-Scholes values from the skewed IV curve (illustrative, not market data).

## The value curve steepens

![Value of a vertical through time](images/m04-value-through-time.png "With 45 days left the spread's value (teal) is a gentle S-curve. As expiry approaches the curve steepens towards the expiry payoff (dotted): 0 below 100, 10 above 110, and a straight line in between.")

| XYZ price | 45 days left | 30 days | 15 days | 5 days | 1 day |
|---|---|---|---|---|---|
| US$95 | 1.50 | 1.02 | 0.43 | 0.05 | 0.00 |
| US$100 | 3.23 | 2.79 | 2.07 | 1.19 | 0.53 |
| US$105 | 5.37 | 5.29 | 5.18 | 5.07 | 5.01 |
| US$110 | 7.34 | 7.61 | 8.13 | 8.87 | 9.49 |
| US$115 | 8.71 | 9.07 | 9.57 | 9.94 | 10.00 |
| US$120 | 9.46 | 9.71 | 9.93 | 9.99 | 10.00 |

Three patterns stand out:

- **At the midpoint (US$105) the value barely changes.** The long call's time decay and the short call's time decay almost cancel, so the spread sits near half its width.
- **Below the midpoint, time is the enemy.** At US$100 the spread loses about a third of its value over the first 30 days (3.23 to 2.07), then three quarters of what remains over the last two weeks (2.07 to 0.53 with one day left).
- **Above the midpoint, time is a friend, but a slow one.** At US$110 the spread is worth 7.34 straight away but only 8.87 with five days left.

## Why the last dollar comes late

If XYZ jumps to US$115 the day after you buy, you might expect the spread to be worth close to 10. It is worth **8.71**. The short 110 call still has time value, which the market will pay for the chance that XYZ falls back below 110. You have made US$549 of the US$678 maximum (81%), and the remaining US$129 arrives only as time passes.

![Convergence to width or zero](images/m04-convergence.png "Spread value against days since entry for XYZ held at five fixed prices. Out-of-the-money spreads drain towards zero; in-the-money spreads climb towards 10, but most of the final dollar arrives in the last two weeks.")

This is why many spread traders **take profits early**. Holding to collect the last 10% to 20% of the maximum keeps all of the downside risk open for a small reward, and the OIC notes that holding a spread into expiry adds risk, especially near the short strike [1]. A common rule of thumb is to close debit spreads at 50% to 80% of maximum profit and credit spreads at 50% of the credit, but that is a management choice, not a rule.

> **Key point.** A vertical cannot be worth more than its width or less than zero. Before expiry it trades between those limits, and an in-the-money spread will normally trade below its width until close to expiry because the short leg still carries time value.

## Delta and gamma of a spread

Delta tells you how much the spread's value changes for a US$1 move in XYZ (in shares per contract); gamma tells you how fast delta changes.

![Delta and gamma of a spread](images/m04-delta-gamma.png "Left: delta is a hump between the strikes that becomes taller and narrower as expiry nears. Right: gamma is positive near the long strike and negative near the short strike, and both lobes sharpen close to expiry.")

| XYZ price | Delta, 45 days | Delta, 15 days | Delta, 5 days | Gamma, 45 days | Gamma, 5 days |
|---|---|---|---|---|---|
| US$95 | +27.5 | +16.9 | +4.3 | +3.11 | +3.27 |
| US$100 | +40.5 | +50.2 | +51.3 | +1.78 | +13.60 |
| US$105 | +43.1 | +67.8 | +91.4 | −0.78 | −0.15 |
| US$110 | +34.2 | +45.0 | +48.6 | −2.53 | −13.72 |
| US$115 | +20.8 | +14.8 | +4.2 | −2.58 | −2.99 |

A spread's delta is never more than 100 per contract (the most it can gain from a US$1 move is the width's worth of a 1:1 position) and, for a bull call spread, never negative. Early in its life the delta is low and spread out. Near expiry it concentrates between the strikes: with five days left, the spread behaves almost like 91 shares at US$105 and like almost nothing at US$95 or US$115.

**Gamma** follows the legs. Near the long strike the long call dominates, so the spread is **long gamma**: delta rises as XYZ rises, which helps you. Near the short strike the short call dominates, so the spread is **short gamma**. With five days left the gamma at either strike is about ±13.7, roughly eight times its value at entry.

## Theta and vega change sign

![Theta and vega of a spread](images/m04-theta-vega.png "Theta (left) and vega (right) of the bull call spread at three times to expiry. Both change sign near the 105 midpoint: below it the spread pays time decay and gains from rising IV; above it the spread earns time decay and is hurt by rising IV.")

| XYZ price | Theta, 45 days | Theta, 15 days | Vega, 45 days | Vega, 15 days |
|---|---|---|---|---|
| US$95 | −US$2.84 | −US$4.19 | +US$8.98 | +US$4.82 |
| US$100 | −US$2.38 | −US$6.49 | +US$6.34 | +US$7.05 |
| US$110 | +US$1.38 | +US$5.07 | −US$7.70 | −US$7.52 |
| US$115 | +US$1.99 | +US$3.85 | −US$9.06 | −US$5.27 |

The rule is easy to remember: **the spread inherits the Greeks of whichever leg is closer to the money.** Below the midpoint that is the long call, so the spread is long gamma, long vega and pays theta, like a long option. Above the midpoint it is the short call, so the spread is short gamma, short vega and collects theta, like a credit spread. Natenberg describes the same behaviour: a vertical spread's sensitivity to volatility and time depends on where the underlying sits relative to the two strikes [2].

> **Worked example.** The same trade, two stories. With 15 days left and XYZ at US$100, the spread loses US$6.49 a day to time and would gain about US$7 if IV rose one point. If XYZ were instead at US$110, it would earn US$5.07 a day and lose about US$7.50 for each one-point rise in IV. A rise in volatility helps a losing bull call spread and hurts a winning one.

## Using the profile to manage the trade

- **Losing side (below the long strike).** Time works against you and gets worse each week. If the thesis is intact and time remains, you may hold; if not, close early while the spread retains some value rather than watching it decay to zero.
- **Winning side (above the short strike).** Each day adds a little value, but you are short gamma: a sharp reversal through the short strike gives back profit quickly. Close when the remaining profit is small relative to the risk.
- **Expiry week.** Gamma is at its largest and the value swings sharply around either strike. If XYZ is near the short strike on expiry day, you face **pin risk**: you will not know until after the close whether the short call will be assigned. OCC automatically exercises equity options that are one cent or more in the money at expiry unless the holder instructs otherwise [3][4]. Module 8 covers this in detail.

> **Australian note.** US options expire at the end of the 4:00 pm ET session, which is 5:00 am AWST on Saturday while the US is on standard time (or 4:00 am AWST during US daylight saving time). Plan expiry-week exits in your Friday-night trading session in Perth rather than relying on waking up for the close.

> **Try it.** In the Multi-leg P&L simulator, build the 100/110 bull call spread and drag the days-to-expiry slider from 45 to 1. Watch the T+0 curve steepen and the Greeks table change sign as you move the price across 105.

## Summary

- A vertical is worth between zero and its width; before expiry its value is an S-curve that steepens towards the expiry payoff.
- An in-the-money spread trades below its width until late because the short leg keeps time value, so the last part of the profit arrives slowly and many traders take profits early [1].
- Delta is a hump between the strikes that sharpens near expiry; gamma is positive near the long strike and negative near the short strike.
- Theta and vega change sign around the midpoint: below it the spread behaves like a long option, above it like a credit spread [2].
- Expiry week brings large gamma and pin risk near the short strike; OCC exercises equity options one cent or more in the money unless instructed otherwise [3].

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Multi-leg P&L simulator](../tools/multi-leg-pnl-simulator.html)

## Sources

1. Options Industry Council, *Bull Call Spread (Debit Call Spread)*, <https://www.optionseducation.org/strategies/all-strategies/bull-call-spread-debit-call-spread> (accessed 17 December 2026).
2. Natenberg, S., *Option Volatility and Pricing, 2nd edition (McGraw-Hill, 2014), ISBN 9780071818773*, <https://www.biblio.com/9780071818773> (accessed 17 December 2026).
3. Options Industry Council, *Options Assignment (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 17 December 2026).
4. The Options Clearing Corporation, *OCC Rules, Rule 805 (expiration exercise procedure)*, <https://www.theocc.com/getcontentasset/9d3854cd-b782-450f-bcf7-33169b0576ce/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/occrules.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
