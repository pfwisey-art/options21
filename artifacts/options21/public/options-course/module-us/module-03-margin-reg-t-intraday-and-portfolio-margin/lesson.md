# Module 3: Margin: Reg T, intraday margin and portfolio margin

*US regulatory, tax and practical module · Module 3 of 7 · US listed options · about 17 minutes*

Margin decides how much capital each position ties up. This module covers cash and margin accounts, Regulation T and FINRA maintenance rules, the intraday margin standard that replaced the pattern day trader rule, and risk-based portfolio margin.

**Learning objectives.** By the end of this module you will be able to:

- Distinguish cash, Reg T margin and portfolio margin accounts
- Calculate Reg T margin for a short put and compare it with a cash-secured put
- Explain FINRA's intraday margin standard and what it replaced on 4 June 2026
- Describe how portfolio margin stress-tests a position

**Watch:** [Same trade, three margin regimes (animated explainer, 66 seconds, MP4)](media/m03-animation.mp4) · [narration script](narration.md)

## Three kinds of account

How much capital a position ties up depends on the account it sits in.

| Account | How positions are funded | Typical options use |
|---|---|---|
| **Cash account** | Fully paid; short puts fully cash-secured | Buying options, covered calls, cash-secured puts |
| **Reg T margin account** | Strategy-based rules: fixed formulas per position | Spreads, uncovered writing, borrowing against shares |
| **Portfolio margin account** | Risk-based: positions revalued across a range of price moves | Experienced traders with hedged books |

**Regulation T (Reg T)** is the Federal Reserve Board's rule on credit extended by brokers. It sets initial margin for margin equity securities at 50% of current market value [1]. FINRA Rule 4210 then sets **maintenance margin**, including 25% of the market value of long margin securities, and the formulas for options [2]. FINRA also requires at least US$2,000 of equity before you can trade on margin [3]. Brokers can and often do set higher house requirements.

## One trade, three requirements

Take a single trade and run it through each regime: **sell one XYZ 95 put for 2.50 (US$250) with XYZ at $100**, 30 days to expiry (illustrative, not market data). On Black-Scholes with a 4% rate, a 2.50 premium implies a volatility of about 42.1%.

**Cash account.** The put must be **cash-secured**: you hold the full obligation, the strike value of $9,500, less the $250 premium received, so **$9,250** of your cash is tied up.

**Reg T margin account.** The exchange formula for an uncovered equity option is 100% of the option's value plus 20% of the underlying value, less any out-of-the-money amount, with a minimum of the option's value plus 10% (of the strike value, for puts). Broad-based index options use 15% instead of 20% [4].

> **Worked example.** Premium $250. 20% of the stock value: 0.20 × $100 × 100 = $2,000. Out-of-the-money amount: ($100 − $95) × 100 = $500. Formula: $250 + $2,000 − $500 = **$1,750**. Minimum: $250 + 10% × $9,500 = $1,200. The larger figure applies, so the Reg T requirement is **$1,750**, about a fifth of the cash-secured amount.

**Portfolio margin.** Under FINRA Rule 4210(g), positions are revalued with an approved pricing model at ten equidistant intervals across a set range, and the requirement is the largest theoretical loss [2]. For a single stock the range is ±15%; for a high-capitalisation broad-based index it is +6% / −8%; for other broad-based indices ±10%. There is a floor of $0.375 multiplied by the contract multiplier ($37.50 for a standard contract).

![Bar chart comparing US$9,250 cash-secured, US$1,750 Reg T and about US$829 portfolio margin](images/m03-margin-compare.png "The same short put ties up very different amounts of capital. Lower margin means you could sell more puts on the same equity: more leverage, not less risk.")

Revaluing the put with Black-Scholes at its 42.1% implied volatility, a 15% fall to $85 raises the put's value enough to cost the writer about **$829**. That worst-case loss is the portfolio margin requirement, under half the Reg T figure.

![Bar chart of the short put's loss at eleven valuation points from −15% to +15%](images/m03-pm-stress.png "Portfolio margin revalues the position at each point. Losses (red) grow as the stock falls; the largest one, at −15%, sets the requirement.")

> **Warning.** If XYZ falls 30% overnight, a portfolio-margin account that sold ten puts on $9,000 of equity is wiped out and more. Portfolio margin measures risk across a range; it does not cap losses outside it.

## Who can use portfolio margin

Portfolio margin is limited to eligible participants. For individual customers, FINRA requires approval for **uncovered options** first, and positions in unlisted derivatives require at least US$5 million of equity; accounts under US$5 million must also be margined for intraday risk [2]. Brokers set their own minimum equity and experience requirements on top, so check your broker's current terms.

## The pattern day trader rule is gone

For two decades, US margin accounts lived with the **pattern day trader (PDT) rule**: four or more day trades in five business days made you a pattern day trader, and you then needed US$25,000 of equity to keep day trading.

FINRA replaced those requirements in their entirety with a new **intraday margin standard**, effective **4 June 2026** [5]. Firms may phase in the change over 18 months, until **20 October 2027**, so your broker may still be running the old system.

![Table comparing the old PDT rules with the new intraday margin standard](images/m03-pdt-vs-intraday.png "The new standard checks exposure, not trade counts. It applies to every margin account except good-faith and portfolio margin accounts.")

How the new standard works [5][3]:

- There is **no day-trade count** and **no US$25,000 minimum**.
- The firm determines an **intraday margin deficit**: broadly, the largest shortfall between the margin required and the account's equity after any transaction that reduces your margin headroom (an "IML-reducing transaction", such as a purchase or a short sale).
- The 25% maintenance requirement on long margin securities applies throughout the day, not only at the close, and covers activity such as 0DTE options.
- A deficit must be satisfied **as promptly as possible**, by net deposits or by an increase in the account's margin level. Repeatedly failing to satisfy deficits can see the account **restricted for up to 90 days**.
- Firms may monitor in real time and block trades that would create a deficit, or make a single end-of-day calculation.

> **Australian note.** US trading hours fall overnight in Perth (Module 7). Under the intraday standard a deficit created at 1:00 am AWST is still your responsibility. Keep a buffer of excess equity, and know how quickly you can fund the account in USD.

> **Try it.** Use the [margin comparison calculator](../tools/margin-calculator.html) to compare cash-secured, Reg T and a portfolio-margin style stress test for your own short put or call.

## Summary

- Reg T sets 50% initial margin for margin securities; FINRA Rule 4210 sets maintenance and options margin.
- An uncovered equity option needs premium plus 20% of the underlying less the out-of-the-money amount, with a 10% floor (15% for broad-based index options).
- Portfolio margin charges the worst modelled loss across a range (±15% for stocks, +6%/−8% for major indices).
- FINRA's intraday margin standard replaced the PDT rule and its US$25,000 minimum from 4 June 2026, with phase-in to 20 October 2027.
- Lower margin means more leverage per dollar, not less risk.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m03-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Margin comparison calculator](../tools/margin-calculator.html)

## Sources

1. US Government (eCFR), *12 CFR Part 220, Credit by Brokers and Dealers (Regulation T), section 220.12 Supplement: margin requirements*, <https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220> (accessed 17 December 2026).
2. FINRA, *Rule 4210. Margin Requirements (including paragraph (g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
3. FINRA, *Understanding the New Intraday Margin Requirements (investor insight, 20 April 2026)*, <https://www.finra.org/investors/insights/intraday-margin-requirements> (accessed 17 December 2026).
4. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
5. FINRA, *Regulatory Notice 26-10: FINRA Adopts New Intraday Margin Standards to Replace the Day Trading Margin Requirements (20 April 2026)*, <https://www.finra.org/rules-guidance/notices/26-10> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
