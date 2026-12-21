# Module 3: Skew trades

*Level 7: Advanced and specialist structures · Module 3 of 10 · US listed options · about 16 minutes*

Implied volatility is not flat across strikes. Equity put skew makes downside puts richer than upside calls; risk reversals and put ratio spreads trade that slope directly, and introduce vanna.

**Learning objectives.** By the end of this module you will be able to:

- Measure volatility skew (25-delta put IV minus 25-delta call IV) and explain why equity skew slopes downward
- Construct risk reversals and put ratio spreads to monetise or buy skew
- Distinguish skew-neutral from skew-exposed positions
- Explain how vanna links changes in spot and implied volatility in skew trades

**Watch:** [Trading volatility skew and vanna (animated explainer, 84 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## What volatility skew is and why it exists

If you plot the implied volatility of every strike in a single SPY expiry, you do not get a flat line. You get a downward-sloping curve: **out-of-the-money puts trade at noticeably higher implied volatility than out-of-the-money calls** [1].

Traders track that slope with **25-delta skew** (25-delta put IV minus 25-delta call IV) or **90/110 skew** (IV at 90% of spot minus IV at 110% of spot).

![Equity volatility skew: normal vs stressed](images/m03-skew-curve.png "When equity markets sell off, both the overall level of implied volatility and the steepness of the downside skew jump together.")

Three forces create equity put skew [2]:

1. **Asymmetric crashes.** Equity markets grind up slowly and fall fast; return distributions have a fatter left tail than a right tail.
2. **Spot-volatility correlation.** When stocks drop, realised and implied volatility rise together (the "leverage effect").
3. **Structural hedging demand.** Pension funds, mutual funds and advisors persistently buy downside puts and sell upside calls (overwriting), pushing put IV up and call IV down.

(In Module 7 you will see the opposite pattern: agricultural commodities often display **call skew**, because supply shocks spike prices upward.)

## Risk reversals: buying or selling skew directly

A **bullish risk reversal** sells an out-of-the-money put and buys an out-of-the-money call in the same expiry — for example, on SPY at $600, selling the 30-day 560 put (24% IV) and buying the 630 call (14% IV).

Because the put trades at 10 volatility points higher than the call, you can often fund the upside call for a small debit or even a credit. The trade gives you:

- **Bullish delta** (similar to long stock outside the strikes, flat between them)
- **Short skew** (short high-IV put, long low-IV call)

![Risk reversal under a 10-point skew steepening](images/m03-risk-reversal-vanna.png "A 10-point jump in downside put IV hurts the risk reversal immediately, even before SPY reaches the 560 strike.")

Flipping the legs (long OTM put, short OTM call) creates a **bearish risk reversal** (or, when paired with long stock, a **collar**), which is **long skew**.

## Put ratio spreads: monetising rich downside skew

A **1×2 put ratio spread** buys one higher-strike put and sells two lower-strike puts — for example, buying 1 SPY 590 put (19.5% IV) and selling 2 SPY 565 puts (23% IV).

![Put ratio spread (1×2)](images/m03-put-ratio.png "Rich downside skew lets the two short 565 puts pay for most or all of the long 590 put, creating a tent-shaped profit zone with uncovered risk far below.")

When downside skew is steep, the two short puts pay for the long put, leaving little or no risk if SPY rallies, a large profit zone between 590 and about 540, and peak profit at 565. The catch sits below the lower break-even: the extra short put is **uncovered**, so losses accelerate like 100 shares of long stock if the market crashes.

> **Key point.** If you want the same skew-monetising shape without uncovered tail risk, buy a further-OTM put (such as a 540 put) to turn the ratio spread into a defined-risk **put butterfly** or **broken-wing butterfly**.

## Skew-neutral versus skew-exposed positions

Not every multi-leg trade has the same skew exposure:

- **Roughly skew-neutral:** an ATM straddle, a balanced butterfly centred at spot, or a tightly spaced vertical spread near the money.
- **Short skew:** a bullish risk reversal, a 1×2 put ratio spread, or a short OTM put funded by a long OTM call. They gain when skew flattens and lose when skew steepens.
- **Long skew:** a bearish risk reversal, a put backspread (short 1 higher put, long 2 lower puts), or a long-put collar. They gain when skew steepens.

## Vanna: the bridge between spot and skew

Skew trades bring a second-order Greek to the front of the desk: **vanna** [1].

**Vanna = ∂Delta / ∂IV = ∂Vega / ∂Spot**

Vanna tells you two equivalent things:

1. How much your **delta** changes when implied volatility moves.
2. How much your **vega** changes when the underlying price moves.

In a bullish risk reversal (short 560 put, long 630 call), if SPY drops toward 560, the short put moves closer to the money so your **short vega grows** right as implied volatility is rising. At the same time, higher IV pushes the 560 put's delta higher, making you even longer delta into a falling market. That compounding loop — spot down, vol up, skew steeper — is why short-skew positions must be stress-tested under **simultaneous** price and skew shocks, not one variable at a time.

> **Try it.** Open the [skew stress tool](../tools/skew-stress-tool.html) to build a risk reversal or put ratio spread and apply a 10-point skew steepening alongside a 5% or 10% spot drop.

## Margin and risk controls

Under Cboe Reg T rules, the uncovered short put in a risk reversal or 1×2 put ratio spread requires full uncovered equity/ETF option margin (100% of proceeds plus 20% of the underlying less the OTM amount, minimum 10% of the strike) [3]. Under FINRA Rule 4210(g) portfolio margin, stress testing covers +6%/−8% for high-cap broad indexes and ±15% for equities, with brokers commonly adding volatility-shock stresses on top [4].

## Summary

- Equity implied volatility slopes downward across strikes because crashes are fast, spot and vol move inversely, and institutions buy downside puts.
- Risk reversals and put ratio spreads monetise rich downside skew, but carry heavy left-tail exposure.
- Vanna links spot moves and volatility changes: when spot drops and skew steepens together, short-skew losses compound.
- Stress-test every skew trade for a simultaneous drop in price and steepening of the smile.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Strategy card: Risk reversal (bullish)](card-risk-reversal.html)
- [Strategy card: Put ratio spread (1×2)](card-put-ratio-spread.html)
- [Skew stress tool](../tools/skew-stress-tool.html)

## Sources

1. Colin Bennett, *Trading Volatility: Trading Volatility, Correlation, Term Structure and Skew*, <https://www.trading-volatility.com/> (accessed 17 December 2026).
2. Euan Sinclair (Wiley), *Volatility Trading, 2nd edition* (ISBN 978-1-118-41673-0).
3. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
4. FINRA, *Rule 4210. Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
