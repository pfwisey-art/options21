# Module 8: Volatility products: VIX, futures and ETPs

*Level 7: Advanced and specialist structures · Module 8 of 10 · US listed options · about 16 minutes*

VIX options and futures do not track spot VIX directly. Learn how the Wednesday Special Opening Quotation works, why VIX ETPs decay in contango, and the permanent lessons of 5 February 2018.

**Learning objectives.** By the end of this module you will be able to:

- Explain why spot VIX is not tradable and why VIX options are priced off the matching VIX future
- Describe VIX futures ($1,000) and VIX options ($100) specifications and Wednesday SOQ settlement
- Quantify how rolling long VIX futures in contango erodes VIX ETPs over time
- Recount the February 2018 Volmageddon shock (VIX +115.6%, XIV termination, SVXY/UVXY leverage reset and OCC #42683)

**Watch:** [VIX futures, VIX options and ETP decay (animated explainer, 105 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## Spot VIX is not tradable

The **Cboe Volatility Index (VIX)** measures the market's expectation of 30-day S&P 500 volatility, calculated from a strip of out-of-the-money SPX and SPXW options [1]. You cannot buy or sell spot VIX directly. Instead, traders use three listed wrappers:

- **VIX futures** (Cboe Futures Exchange): **$1,000** multiplier, cash-settled [2].
- **VIX options** (Cboe): **$100** multiplier, **European-style**, cash-settled [3].
- **VIX ETPs** (exchange-traded products such as VXX, UVXY and SVXY), which hold rolling portfolios of VIX futures.

## The #1 rule of VIX options: they track the future, not spot

Every standard VIX option expiry is paired with the **VIX future expiring on the same date**. By put-call parity, a 60-day VIX call or put is priced off the **60-day VIX future**, not spot VIX.

![VIX futures term structure: contango versus backwardation](images/m08-vix-term.png "In calm markets the VIX futures curve slopes upward (contango); in panics spot VIX shoots above the futures (backwardation).")

That explains a classic surprise for new VIX traders: spot VIX can jump from 14 to 20 in a single afternoon, yet a three-month VIX call barely moves because the three-month VIX future expects volatility to mean-revert before expiry. It also explains why **Cboe's Margin Manual warns** that firms may not recognise calendar spreads on VIX options as offsetting — the short front option and long back option have **different underlying futures** [4].

## Settlement: the Wednesday Special Opening Quotation (SOQ)

VIX futures and VIX options settle on a **Wednesday morning** (30 calendar days before the third Friday of the following month) to the **Special Opening Quotation (SOQ)** [1] [3]:

- Last trading day for VIX options is the **day before** settlement (typically Tuesday).
- SOQ is computed from **actual opening trade prices** of SPX/SPXW options expiring 30 days later — not mid-quotes. Opening auction imbalances can cause SOQ to print noticeably above or below spot VIX.

## VIX ETPs, contango and roll decay

Short-term VIX ETPs (such as VXX) maintain a constant 30-day average maturity by **selling front-month (M1) VIX futures and buying second-month (M2) VIX futures** every trading day.

Because the VIX futures curve is in **contango** (M2 > M1) roughly 80% of the time, the fund continuously **sells low and buys high**. Even if spot VIX finishes the year unchanged, that daily negative **roll yield** grinds the ETP lower month after month — a structural drag documented by Robert Whaley (2013) [5].

![How contango roll yield erodes a long VIX ETP](images/m08-etp-decay.png "At 6% to 10% monthly contango, a long short-term VIX ETP can lose 50% to 70% of its value in a single quiet year.")

> **Try it.** Open the [VIX futures roll and ETP decay simulator](../tools/vix-etp-roll-simulator.html) to vary the monthly contango spread and see how fast roll yield compounds over 3, 6 and 12 months.

## Lessons from February 2018 ("Volmageddon")

If long VIX ETPs decay in contango, why not buy an inverse VIX ETP and collect the roll yield forever? On **5 February 2018**, the market gave a brutal answer.

![February 2018 ('Volmageddon'): anatomy of a short-vol shock](images/m08-feb2018.png "A single 4.1% drop in the S&P 500 doubled VIX in one day and destroyed billions in short-volatility ETPs.")

- On 5 February 2018, the S&P 500 fell **4.1%**, and **VIX surged +115.6%** — its largest one-day percentage rise on record.
- During the cash session, **XIV** (VelocityShares Daily Inverse VIX Short-Term ETN) fell 14% and **SVXY** (ProShares Short VIX Short-Term Futures ETF) fell 32%. After the close, forced end-of-day rebalancing by inverse VIX funds drove VIX futures even higher, pushing XIV and SVXY down roughly **80%** after hours.
- On 6 February 2018, Credit Suisse announced an **acceleration event** for XIV (triggered because its intraday indicative value dropped to ≤20% of the prior close); XIV terminated on **21 February 2018**.
- After the close on **27 February 2018**, ProShares reduced **SVXY's** target leverage from **−1× to −0.5×** and **UVXY's** from **2× to 1.5×** [6]. Crucially, **OCC Information Memo #42683** ruled that **no contract adjustment** would be made to existing SVXY or UVXY options [7]. Traders holding options on those ETFs suddenly owned options on a half-volatility underlying.

> **Key point.** Volatility products carry **structural** risks (roll decay, daily leverage reset, issuer acceleration clauses, and non-adjusted option leverage changes) on top of market risk. Never treat a VIX ETP like a stock or a buy-and-hold hedge.

## Summary

- Spot VIX is not directly tradable; VIX options ($100, European, cash) price off the **matching VIX future** ($1,000), not spot VIX.
- VIX futures and options settle to the Wednesday morning **SOQ** derived from SPX opening trades.
- Contango roll yield steadily erodes long VIX ETPs; inverse VIX ETPs carry catastrophic spike and rebalancing risk, as 5 February 2018 proved.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [VIX futures roll and ETP decay simulator](../tools/vix-etp-roll-simulator.html)

## Sources

1. Cboe Global Indices, *Cboe Volatility Index (VIX) Methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/VIX_Methodology.pdf> (accessed 17 December 2026).
2. Cboe Futures Exchange, *VIX Futures Contract Specifications*, <https://www.cboe.com/tradable_products/vix/vix_futures/specifications> (accessed 17 December 2026).
3. Cboe Global Markets, *VIX Options*, <https://www.cboe.com/tradable_products/vix/vix_options/> (accessed 17 December 2026).
4. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
5. Whaley, R. E., *Trading Volatility: At What Cost? Journal of Portfolio Management 40(1), 2013*, <https://doi.org/10.3905/jpm.2013.40.1.095> (accessed 17 December 2026).
6. ProShares Trust II, *Form 8-K filed with the SEC, February 2018 (change in SVXY and UVXY investment objectives)*, <https://www.sec.gov/Archives/edgar/data/1415311/000119312518059052/d503117d8k.htm> (accessed 17 December 2026).
7. The Options Clearing Corporation, *Information Memo #42683: ProShares Short VIX Short-Term Futures ETF (SVXY) and Ultra VIX Short-Term Futures ETF (UVXY) leverage change, February 2018*, <https://infomemo.theocc.com/infomemos?number=42683> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
