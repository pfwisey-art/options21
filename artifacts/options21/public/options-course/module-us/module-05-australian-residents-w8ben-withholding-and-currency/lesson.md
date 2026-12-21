# Module 5: Australian residents: W-8BEN, withholding and currency

*US regulatory, tax and practical module · Module 5 of 7 · US listed options · about 16 minutes*

An Australian with a US brokerage account deals with US forms and withholding but is taxed mainly in Australia. This module covers Form W-8BEN, treaty withholding on dividends, Section 871(m), US estate tax exposure and currency.

**Learning objectives.** By the end of this module you will be able to:

- Explain what Form W-8BEN does and when it expires
- Calculate US withholding on a dividend with and without treaty benefits
- Describe when Section 871(m) and US estate tax can matter
- Track AUD/USD effects on option trades

**Watch:** [What W-8BEN changes (animated explainer, 52 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## Two tax systems, one account

An Australian resident with a US brokerage account is usually a **nonresident alien** for US tax purposes and an **Australian resident** for Australian tax purposes. The US side is mostly paperwork and withholding; the Australian side decides most of the tax you pay (Module 6). This module covers the US paperwork, the currency leg behind every trade, and two less obvious US exposures.

> **Warning.** General information only. Confirm your own position with a registered tax agent, and with a US tax adviser if you have any US connections such as citizenship, a green card or long stays in the US.

## Form W-8BEN

**Form W-8BEN** is the IRS form a foreign individual gives to a US withholding agent, such as your broker, to establish that they are not a US person and, where relevant, to claim a reduced rate of withholding under a tax treaty [1]. Brokers ask for it when you open an account, usually electronically.

Key points from the IRS instructions [1]:

- Part I identifies you: name, country of citizenship, permanent residence address (not a PO box) and, where required, a foreign tax identifying number. For Australians this is generally your tax file number, although your broker's form explains what it needs.
- Part II is the treaty claim: country of residence (Australia) and, where needed, the article and rate claimed.
- **Expiry.** A W-8BEN generally remains valid from the date it is signed until the **last day of the third succeeding calendar year**, unless a change in circumstances makes information on it incorrect. A form signed on 17 December 2026 is therefore valid until 31 December 2029.
- **Change in circumstances.** If you become a US resident, change your permanent address to another country, or other details change, you must give the broker a new form within 30 days.

> **Key point.** Without a valid W-8BEN, your broker may treat you as an undocumented account and withhold at the full 30% rate, or apply backup withholding. Put the expiry date in your calendar.

## Withholding on dividends

US-source dividends paid to a nonresident alien are subject to 30% US withholding unless a treaty reduces the rate. Under the US-Australia treaty, the general rate on dividends for an Australian resident is **15%** [2].

![Bar chart: US$300 withheld without a W-8BEN versus US$150 with a treaty claim on a US$1,000 dividend](images/m05-withholding.png "A valid W-8BEN halves the US tax withheld on dividends. The 15% withheld may then be claimable as a foreign income tax offset in your Australian return.")

> **Worked example.** You hold 400 shares of a US company that pays a quarterly dividend of US$0.625 per share: 400 × 0.625 = US$250. With a valid W-8BEN, 15% or US$37.50 is withheld and US$212.50 is credited. Without it, 30% or US$75 is withheld.

This matters for options traders running **covered calls** on US shares: the dividends on your shares are taxed this way, and dividend timing also drives early-exercise risk on short calls (Level 4).

## Option premiums and trading gains

Option premiums you receive and gains you make trading US options are generally capital gains for US purposes and, for a nonresident alien who is not in the US for 183 days or more, are not taxed in the US (Module 4) [3]. Your broker generally does not withhold on them.

## Section 871(m): dividend equivalents

**Section 871(m)** treats certain payments on derivatives that reference US shares as **dividend equivalents**, subject to the same withholding as dividends. It targets positions that replicate share ownership. Under IRS transition rules, it applies to **delta-one** transactions, and the rules for non-delta-one transactions have been deferred repeatedly. IRS Notice 2026-61 extends the phase-in so that the non-delta-one rules will not apply to transactions issued through 2028 [4].

For most listed options traders, 871(m) is rarely triggered, but deep in-the-money options and some combinations that behave like owning or shorting the shares can be caught, and brokers may withhold on them around ex-dividend dates.

## US estate tax exposure

A less obvious risk: **US estate tax** can apply to the US-situs assets of a non-US person who dies holding them, and US shares are US-situs assets. The IRS requires an estate tax return (Form 706-NA) for a nonresident non-citizen whose US-situs gross estate exceeds US$60,000 [5]. The US and Australia have an estate tax treaty, listed on the IRS estate and gift tax treaties page, which can change the outcome [6]. Listed options are generally short-dated and small relative to share holdings, but an overlay program on a large US share portfolio should include estate planning advice.

## The currency leg

Your US account is in **USD**; your Australian tax return is in **AUD**. Every trade therefore has a currency leg.

![Line chart showing a US$1,000 profit is worth A$1,667 at 0.60 and A$1,333 at 0.75](images/m05-currency.png "The same USD result is worth more AUD when the Australian dollar is weaker. Over a year, AUD/USD moves can rival your option P&L.")

Practical points:

- Record the AUD/USD rate for each transaction date, or use the rates and methods the ATO accepts [7].
- Holding USD cash and converting it back can itself produce a foreign exchange gain or loss under the ATO's forex rules [8].
- Converting AUD to USD costs a spread. Compare broker FX rates; on frequent small conversions the cost adds up.

> **Try it.** Use the [AUD/USD trade converter](../tools/aud-trade-converter.html) to translate a US option trade into AUD at the rates on each date.

## Summary

- Form W-8BEN establishes foreign status and claims treaty benefits; it expires at the end of the third calendar year after signing.
- With a valid W-8BEN, US dividend withholding for an Australian resident is generally 15% instead of 30%.
- Option premiums and trading gains are generally not subject to US withholding for nonresident aliens.
- Section 871(m) can apply to delta-one positions; IRS Notice 2026-61 defers the non-delta-one rules through 2028.
- US shares can create US estate tax exposure above US$60,000, subject to the US-Australia treaty; every trade also has an AUD/USD leg.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [AUD/USD trade converter](../tools/aud-trade-converter.html)

## Sources

1. Internal Revenue Service, *Instructions for Form W-8BEN*, <https://www.irs.gov/instructions/iw8ben> (accessed 17 December 2026).
2. Internal Revenue Service, *Tax Treaty Table 1: Tax Rates on Income Other Than Personal Service Income*, <https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf> (accessed 17 December 2026).
3. Internal Revenue Service, *Publication 519, U.S. Tax Guide for Aliens*, <https://www.irs.gov/publications/p519> (accessed 17 December 2026).
4. Internal Revenue Service, *Notice 2026-61: Extension of the Phase-in Period for the Enforcement and Administration of Section 871(m)*, <https://www.irs.gov/pub/irs-drop/n-26-61.pdf> (accessed 17 December 2026).
5. Internal Revenue Service, *Instructions for Form 706-NA (estate of a nonresident not a citizen)*, <https://www.irs.gov/instructions/i706na> (accessed 17 December 2026).
6. Internal Revenue Service, *Estate and gift tax treaties (international)*, <https://www.irs.gov/businesses/small-businesses-self-employed/estate-gift-tax-treaties-international> (accessed 17 December 2026).
7. Australian Taxation Office, *Foreign exchange rates*, <https://www.ato.gov.au/tax-rates-and-codes/foreign-exchange-rates-overview> (accessed 17 December 2026).
8. Australian Taxation Office, *Foreign exchange gains and losses*, <https://www.ato.gov.au/businesses-and-organisations/corporate-tax-measures-and-assurance/foreign-exchange-gains-and-losses> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
