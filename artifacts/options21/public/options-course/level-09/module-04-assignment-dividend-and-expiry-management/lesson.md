# Module 4: Assignment, dividend and expiry management

*Level 9: Trade management, margin and risk · Module 4 of 9 · US listed options · about 16 minutes*

How OCC exercise-by-exception works, why pin risk and after-hours moves break vertical spreads, how to spot early dividend assignment, and why closing early is the cleanest defence.

**Learning objectives.** By the end of this module you will be able to:

- Explain OCC Rule 805 exercise-by-exception ($0.01 threshold) and the 5:30 pm ET contrary exercise cutoff
- Identify pin risk and after-hours spread split risk on expiration Friday
- Apply the dividend-versus-put-value test to spot early call assignment risk
- Implement a clean pre-expiry closing protocol suited to an AWST schedule

**Watch:** [Assignment, dividend and expiry management (animated explainer, 67 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Why the last 48 hours are the most dangerous

A short option worth US$0.05 on Friday afternoon feels harmless — why pay a commission to buy back a nickel? That mindset causes more avoidable blow-ups than almost any bad market call. Between Friday 4:00 pm ET and Monday 9:30 am ET, a seemingly dead short option can turn into a full 100-share-per-contract stock position, exposing the account to an unhedged weekend gap and a Monday morning margin call [1][2].

## OCC Rule 805: Exercise-by-Exception

The Options Clearing Corporation (OCC) uses an automatic procedure called **Exercise-by-Exception** (OCC Rule 805) [2]:

- Any expiring **equity or ETF option** that finishes **US$0.01 or more in the money** based on the official 4:00 pm ET closing price is automatically exercised — unless the holder submits a **Contrary Exercise Advice (CEA)** or "Do Not Exercise" (DNE) instruction.
- The OCC cutoff for contrary instructions is **5:30 pm ET** on expiration day (most retail brokers set an earlier internal cutoff, often 4:30 pm or 5:00 pm ET).

![Expiration Friday: why pin risk happens after the bell](images/m04-expiry-timeline.png "The 90-minute gap between the 4:00 pm ET stock close and the 5:30 pm ET OCC cutoff creates after-hours assignment risk.")

## Pin risk and after-hours spread split risk

**Pin risk** occurs when a stock closes right at (or within pennies of) your short strike on expiration Friday. You do not know until Saturday morning whether you have been assigned, leaving you with an unknown stock position (short or long 100 shares per contract) heading into Monday's open.

Even more dangerous is **after-hours spread split risk** on a defined-risk vertical spread:

**Worked example.** You hold a SPY $680/$685 bear call credit spread (short 10 × $680 calls, long 10 × $685 calls). At 4:00 pm ET Friday, SPY closes at **$679.50** — both legs appear to expire worthless. At 4:25 pm ET, surprise macroeconomic news pushes SPY to **$682.00** in after-hours trading. Holders of the $680 calls file contrary exercise notices before 5:30 pm ET. Your 10 long $685 calls expire worthless and unexercised, while you are assigned **short 1,000 shares of SPY at $680** (US$680,000 notional!). If SPY gaps to $695 on Monday morning, your "defined-risk" $5-wide spread just lost **US$15,000** instead of its planned $5,000 max risk.

> **Warning.** Never leave a short option or vertical spread open into 4:00 pm ET on expiration day just to squeeze out the last $0.05 of profit. Paying $0.05 to close removes 100% of pin risk and after-hours split risk.

## Early assignment and the dividend test

American-style equity and ETF options can be exercised by the buyer on *any* business day before expiry [1]. In practice, rational holders rarely exercise early because exercising forfeits remaining time value — with one major exception: **short in-the-money calls right before an ex-dividend date** [3].

A call holder does not receive the stock's dividend unless they exercise the call *before* the ex-dividend date. When is early exercise economically attractive? Whenever:

**Upcoming Dividend > Remaining Extrinsic Value of the Call (approx. Matching Put Value)**

![When is a short call at risk of early dividend assignment?](images/m04-dividend.png "Comparing the matching put value across strikes against a $1.25 dividend for a $192 stock with 5 DTE.")

In the chart above (stock at $192, 5 DTE, upcoming dividend $1.25):
- The $170, $175, $180 and $185 puts are all worth less than $1.25 ($0.00 to $0.25). Short calls at those strikes face **high early-assignment risk** on the afternoon *before* the ex-dividend date.
- If assigned on a naked or spread short call, you wake up short the shares on the ex-dividend date — meaning **you owe the $1.25 dividend out of pocket** (a "payment in lieu of dividend").
- The $190 put ($1.32) is just above $1.25 — close enough to monitor carefully — while the $195 put ($3.99) carries negligible dividend assignment risk.

## Operational checklist for expiry and dividends

![Five expiry and assignment hazards](images/m04-checklist.png "Simple pre-expiry rules eliminate almost every assignment surprise.")

1. **Close short equity options early.** Many disciplined books close or roll short legs at **7 to 21 DTE**, or at latest by Thursday afternoon (or early Friday) before expiry.
2. **Check ex-dividend dates at entry and weekly.** If a short ITM call has less extrinsic value than the dividend, close or roll the day *before* the ex-dividend date.
3. **Know your broker's liquidation desk.** If an account cannot fund an impending assignment on Friday afternoon, brokers routinely force-close options around 2:00–3:30 pm ET at unfavourable market prices. Close your own trades before the risk desk does.
4. **Consider European-style cash-settled index options (SPX, XSP).** They cannot be exercised early, have no dividend assignment, and settle to cash rather than shares.

> **Australian note.** Expiration Friday 4:00 pm ET falls at **4:00 am–5:00 am Saturday AWST** in Perth. Because you will likely be asleep during the final hours of expiration day, close or roll expiring short equity options on **Thursday night AWST** (or place GTC limit orders to close at $0.05 well in advance) rather than waiting for Friday.

## Summary

- OCC Rule 805 automatically exercises expiring equity options >= $0.01 ITM at 4:00 pm ET, with contrary instructions accepted until 5:30 pm ET.
- Pin risk and after-hours moves can split a vertical spread, leaving you with an unhedged stock position over the weekend.
- Short ITM calls face early assignment the day before ex-dividend whenever the upcoming dividend exceeds the matching put value.
- Close short equity options before expiry afternoon — and on Thursday night AWST for Australian traders — or use European-style cash-settled SPX/XSP options where appropriate.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [US options margin calculator (Reg T & PM)](../tools/margin-calculator.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 18 December 2026).
2. The Options Clearing Corporation, *OCC Rule 805 — Expiration Exercise Procedure (Exercise-by-Exception $0.01 threshold)*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications> (accessed 18 December 2026).
3. The Options Clearing Corporation, *Options Exercise, Assignment and Dividend Risk*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
