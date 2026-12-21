# Module 6: Short-dated and 0DTE options

*Level 7: Advanced and specialist structures · Module 6 of 10 · US listed options · about 16 minutes*

Daily expirations now account for the majority of SPX volume. Zero-days-to-expiration options compress gamma and theta to the extreme — demanding tighter risk controls, smaller size and disciplined execution.

**Learning objectives.** By the end of this module you will be able to:

- Trace the growth of daily expiries on SPX, XSP, SPY and QQQ
- Quantify how ATM gamma and theta explode as time to expiry approaches zero
- Explain liquidity, bid-ask slippage and intraday jump risk in 0DTE structures
- Design strict risk controls (defined risk, stop rules and sizing) for short-dated trading

**Watch:** [Short-dated and 0DTE options (animated explainer, 91 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## The rise of daily expirations (0DTE)

For decades, US index options expired once a month, then once a week, then three times a week. In **April and May 2022**, Cboe added Tuesday (18 April 2022) and Thursday (11 May 2022) SPX expirations, giving traders an expiration on **every single US trading day** [1]. Mini-SPX (**XSP**), **SPY** and **QQQ** followed.

Adoption was explosive. According to Cboe's July 2026 market metrics, **0DTE (zero-days-to-expiration) contracts reached a record 66.2% of total SPX option volume**, while XSP 0DTE options averaged **138,000 contracts per day** [2].

## Gamma and theta at the extreme

The Black-Scholes formulas show why a 0DTE option feels like a completely different instrument from a 30-day option: both **ATM gamma** and **ATM theta** scale as **1 / √T** [3].

- At 30 days to expiry, ATM gamma is small and delta shifts smoothly.
- With two hours left on expiration day, ATM gamma spikes to more than **ten times** its 30-day level. A 0.5% move in SPX can flip a 15-delta option past 60 delta in minutes.

![ATM gamma explodes as expiration approaches](images/m06-gamma-explosion.png "As time to expiry shrinks toward zero, gamma concentrates into a razor-sharp spike right at the strike.")

Theta behaves just as dramatically. Out-of-the-money options shed most of their value in the first half of the session if the index stays quiet, while at-the-money options cling to convexity until the final hour before plunging to zero at 4:00 pm ET.

![Intraday time decay on expiration day](images/m06-theta-cliff.png "On expiration day, OTM options decay steeply in the morning while ATM options retain value and gamma risk right into the closing bell.")

## Intraday jumps, not smooth diffusion

A common beginner mistake is to look at high 0DTE win rates — say, an iron condor winning 85% of quiet days — and assume the trade is "easy income". Academic research by Bandi, Fusari and Renò (2023) demonstrates that **intraday jumps**, not smooth Brownian motion, dominate 0DTE option pricing and risk [4].

![0DTE SPX iron condor (5920/5945/6055/6080)](images/m06-0dte-risk.png "A typical 0DTE credit spread collects a modest credit against a wide maximum loss; one surprise macro headline can wipe out a week or month of quiet gains.")

Because you have **no time left** to roll or wait for a rebound, a single sudden 1.5% intraday move — from a surprise CPI print, an FOMC press conference or a geopolitical headline — can take a short 0DTE spread straight to maximum loss before a manual stop order can fill.

## Liquidity, execution and settlement

- **Prefer European cash-settled SPX or XSP.** If you trade 0DTE on physically settled **SPY** or **QQQ**, an option that finishes one cent in the money at 4:00 pm ET — or moves in the money during the 4:00 to 5:30 pm ET exercise window — can leave you holding or short 100 shares per contract overnight. SPX and XSP settle cleanly in cash [1] [5].
- **Market orders on 4-leg stops are dangerous.** During a fast intraday spike, bid-ask spreads on 0DTE wings widen sharply. Using a wide limit order or closing the threatened side first avoids catastrophic slippage.
- **Former Pattern Day Trader (PDT) rule.** Opening and closing a 0DTE position on the same day used to count as a day trade under FINRA's pattern day trader rules. FINRA replaced those requirements in their entirety with a new **intraday margin standard** under FINRA Rule 4210, effective **4 June 2026**; there is no day-trade count and no US$25,000 minimum. Firms may phase in the change until **20 October 2027**, so your broker may still apply the old PDT rules during the transition [6].

## Why risk controls must be tighter

If you trade 0DTE options at all, tighten every rule from Level 6:

1. **Defined risk only.** Always buy protective wings; never sell uncovered 0DTE options.
2. **Size for a full max-loss day.** Assume that at least once a quarter a jump will hit maximum loss through your stop. Size so a full loss is no more than 1% to 2% of account equity.
3. **Respect the macro clock.** Know when CPI (8:30 am ET), FOMC decisions (2:00 pm ET) and press conferences (2:30 pm ET) hit.
4. **Pre-defined exit.** Set a profit target (often 50% to 75% of credit to avoid final-hour pin risk) and a dollar stop before entry.

> **Australian note.** In December (US EST), the US cash session runs from **10:30 pm to 5:00 am AWST** (9:30 pm to 4:00 am AWST during US daylight time). Trading 0DTE requires active monitoring through the session — never enter a 0DTE short-gamma trade and go to sleep.

## Summary

- Daily SPX expirations launched in April–May 2022 and reached 66.2% of SPX volume by July 2026 (Cboe).
- ATM gamma and theta scale as 1 / √T, creating extreme intraday sensitivity in the final hours.
- Intraday jumps dominate 0DTE risk; there is no time left to recover from a sudden gap.
- Use European cash-settled products (SPX/XSP), defined-risk wings, small position sizes and strict pre-trade exit rules.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Cboe Global Markets, *S&P 500 Index Options product specifications*, <https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/> (accessed 17 December 2026).
2. Cboe Global Markets, *U.S. Options Market Statistics*, <https://www.cboe.com/us/options/market_statistics/> (accessed 17 December 2026).
3. Sheldon Natenberg (McGraw-Hill), *Option Volatility and Pricing, 2nd edition*, <https://search.worldcat.org/title/884631034> (accessed 17 December 2026).
4. Bandi, F., Fusari, N. and Renò, R., *0DTE Option Pricing (SSRN working paper 4503344, 2023)*, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4503344> (accessed 17 December 2026).
5. Cboe Global Markets, *XSP (Mini-SPX) Index Options*, <https://www.cboe.com/tradable_products/sp_500/mini_spx_options/> (accessed 17 December 2026).
6. FINRA, *Rule 4210. Margin Requirements (including 4210(g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
