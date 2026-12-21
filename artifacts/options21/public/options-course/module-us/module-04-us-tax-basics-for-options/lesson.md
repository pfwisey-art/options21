# Module 4: US tax basics for options

*US regulatory, tax and practical module · Module 4 of 7 · US listed options · about 16 minutes*

US-resident traders face rules such as Section 1256 60/40 treatment, wash sales and straddles. Most Australian residents are not taxed in the US on trading gains, but you need to know these rules to read US material correctly.

**Learning objectives.** By the end of this module you will be able to:

- Identify which options are Section 1256 contracts
- Apply the 60/40 rule and year-end mark-to-market to an example
- Explain how the wash sale rule applies to options
- Explain why most US trading-gain rules do not apply to non-resident Australians

**Watch:** [SPX versus SPY at tax time (animated explainer, 67 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Why a US tax lesson for Australians?

Most US options books, newsletters and broker articles are written for US taxpayers. They talk about **Section 1256**, the **60/40 rule** and **wash sales** as if these were facts about options. They are facts about US tax law. This module explains the rules so you can read that material correctly, then explains why most Australian residents are taxed on their trading in Australia instead.

> **Warning.** This is general information, not tax advice. US and Australian tax outcomes depend on your residency, your circumstances and current law. Speak to a registered tax agent, and a US tax adviser if you have US tax obligations.

## Section 1256 contracts

Section 1256 of the US Internal Revenue Code gives special treatment to a group of contracts that includes regulated futures contracts and **non-equity options** [1]. Broad-based index options such as **SPX**, **XSP**, **NDX** and **RUT** are non-equity options. Options on single stocks, narrow-based indices and, in general, ETFs such as **SPY** and **QQQ** are **equity options** and are not Section 1256 contracts [2].

Two rules follow for US taxpayers holding Section 1256 contracts:

1. **Mark-to-market.** Every open Section 1256 contract is treated as sold at fair market value on the last business day of the tax year, and the gain or loss is recognised that year [2].
2. **The 60/40 rule.** Any gain or loss is treated as 60% long-term and 40% short-term, regardless of how long the position was held [1].

![Bar chart of illustrative US tax on a $10,000 gain: SPX under 60/40 versus SPY short-term](images/m04-1256-vs-equity.png "With illustrative rates of 15% long-term and 35% short-term, 60/40 gives a blended 23%. This is why US writers call index options tax-efficient; it is irrelevant for most Australian residents.")

> **Worked example.** A US taxpayer makes US$10,000 on SPX options held for three weeks. Under 60/40, $6,000 is long-term and $4,000 short-term. At illustrative rates of 15% and 35%: 0.6 × 15% + 0.4 × 35% = 23%, so tax is $2,300. The same gain on SPY options held three weeks is all short-term: $3,500. The rates are illustrative only; actual US rates depend on income and filing status.

## Equity options: the general rules

For equity options, US taxpayers apply the ordinary capital gains rules described in IRS Publication 550 [2]:

- A purchased option that expires is treated as sold on the expiry date, giving a capital loss equal to the premium.
- A written option that expires gives the writer a short-term capital gain equal to the premium.
- If a call is exercised, the premium is added to the buyer's cost basis of the shares; if assigned, it is added to the writer's sale proceeds. Puts work the other way around.
- Holding period starts again for shares bought by exercise, and certain hedged positions are subject to the **straddle rules**, which can defer losses and suspend holding periods.

## The wash sale rule

Section 1091 disallows a loss on the sale of stock or securities if, within 30 days before or after the sale, you acquire substantially identical stock or securities, **or enter into a contract or option to acquire them** [3]. IRS Publication 550 confirms that the wash sale rules apply to losses from contracts and options to acquire or sell stock or securities [2].

![Timeline of a 61-day wash sale window around a loss sale, with call purchases inside and a later share purchase outside](images/m04-wash-sale.png "The window runs 30 days either side of the loss sale. Buying a call on the same stock inside the window triggers the rule; buying shares on day 40 does not.")

The disallowed loss is not lost forever: it is added to the basis of the replacement position. But it can move a loss into a later year, which matters for US taxpayers planning year-end trades.

## Non-resident Australians and US tax

An Australian resident who is a **nonresident alien** for US tax purposes is in a different position. IRS Publication 519 explains that capital gains of a nonresident alien are generally not taxed in the US unless they are effectively connected with a US trade or business, or the person was in the US for **183 days or more** during the tax year, in which case net US-source capital gains are taxed at 30% or a lower treaty rate [4].

Option premiums received and trading gains on US options are generally treated as capital in this sense, so for most Australians:

- No US tax is withheld on option trading gains.
- Section 1256 60/40 treatment and US wash sale rules do not decide your tax; Australian law does (Module 6).
- US withholding does apply to US dividends, and dividend-equivalent rules can apply to some deep in-the-money positions (Module 5).

> **Australian note.** Australia has its own rules for losses and for arrangements entered into to obtain a tax benefit, including the general anti-avoidance provisions. Selling and quickly rebuying a position to crystallise a loss can attract ATO scrutiny. Do not assume the absence of a US-style wash sale rule means anything goes.

## Summary

- Section 1256 covers non-equity options such as SPX, XSP, NDX and RUT, not SPY or single-stock options.
- For US taxpayers, Section 1256 contracts are marked to market at year end and taxed 60% long-term, 40% short-term.
- The US wash sale rule applies to options to acquire substantially identical securities within 30 days before or after a loss sale.
- Nonresident aliens are generally not taxed in the US on capital gains unless present 183 days or more, or effectively connected.
- For most Australian residents, US tax rules explain US commentary; Australian tax law decides the outcome.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Legal Information Institute, Cornell Law School, *26 U.S. Code § 1256: Section 1256 contracts marked to market*, <https://www.law.cornell.edu/uscode/text/26/1256> (accessed 17 December 2026).
2. Internal Revenue Service, *Publication 550, Investment Income and Expenses*, <https://www.irs.gov/publications/p550> (accessed 17 December 2026).
3. Legal Information Institute, Cornell Law School, *26 U.S. Code § 1091: Loss from wash sales of stock or securities*, <https://www.law.cornell.edu/uscode/text/26/1091> (accessed 17 December 2026).
4. Internal Revenue Service, *Publication 519, U.S. Tax Guide for Aliens*, <https://www.irs.gov/publications/p519> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
