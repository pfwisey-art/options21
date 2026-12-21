# Module 10: Accounts, structures and the Australian investor

*Level 8: Options in investment portfolios · Module 10 of 11 · US listed options · about 17 minutes*

How the account an overlay is run in, cash, margin, portfolio margin, a US retirement account or an Australian SMSF, limits what it can do, and the practical points for Australians running overlays on US holdings.

**Learning objectives.** By the end of this module you will be able to:

- Compare cash, margin, portfolio margin and retirement accounts for running overlays
- Outline the general constraints on options in an Australian SMSF
- Convert an overlay's US-dollar result into Australian dollars
- List the practical and tax points an Australian investor should raise with a registered tax agent

**Watch:** [Where the overlay lives (animated explainer, 77 seconds, MP4)](media/m10-animation.mp4) · [narration script](narration.md)

## The account sets the limits

An overlay policy can only use what the account allows. The same 30-delta covered call is allowed almost everywhere; an uncovered SPX call is allowed only in a margin or portfolio margin account with the right approval. Brokers also assign **options approval levels**, and their house rules can be stricter than the regulatory minimums described here [1].

![Accounts and what they allow](images/m10-accounts.png "Each account type limits which overlays can be run and whether margin can be used. Broker rules can be stricter.")

## US account types

- **Cash account.** Everything is paid in full. Long options, covered calls (shares held) and cash-secured puts (full strike value held in cash) are the usual overlays. Spreads in cash accounts are limited; Cboe rules allow certain spreads made only of European-style, cash-settled index options expiring together to be carried in a cash account, with the maximum risk deposited [2].
- **Margin (Regulation T) account.** Allows borrowing against eligible securities and, with approval, spreads and uncovered option writing under the strategy-based rules in Level 9. FINRA requires at least **US$2,000** of equity to trade on margin. Since **4 June 2026**, FINRA's former pattern day trader rules, with their US$25,000 minimum, have been replaced by intraday margin requirements, with a transition period for firms to 20 October 2027 [3].
- **Portfolio margin account.** Margin is based on the modelled loss of the whole portfolio across a range of price moves, which usually gives hedged portfolios much lower requirements. FINRA's interpretations require firms to set a minimum equity of **at least US$100,000** (more where the firm lacks full real-time monitoring) [1]. Level 9 explains the calculation.
- **US retirement accounts (IRAs).** Cannot borrow, so no margin, no short stock and no naked calls. Covered calls, cash-secured puts and long options are generally allowed, and some brokers permit defined-risk spreads [4]. These accounts are for US taxpayers; most Australian readers will not have one, but US-based family members might.

> **Key point.** An index overwrite with SPX or XSP calls against a share portfolio is treated as uncovered in a margin account under strategy-based rules, so it needs margin approval and collateral. The same overwrite with SPY calls against SPY shares is covered. Check how each overlay is margined before choosing the instrument.

## Options in an Australian SMSF: general constraints

Australian investors who want to run overlays in a **self-managed superannuation fund (SMSF)** face a different set of rules. This is general information only; superannuation law is complex and changes, and trustees should check current ATO guidance and their fund's trust deed, and obtain advice.

- **Investment strategy.** The trustees must prepare, implement and regularly review a written investment strategy that considers risk and return, diversification, liquidity and the members' circumstances. Using derivatives should be consistent with it, and the fund's trust deed must permit the investments [5].
- **No borrowing.** An SMSF generally cannot borrow money. The ATO has treated operating a margin lending account as a contravention, both as borrowing and as giving a charge over fund assets [6].
- **No charges over assets.** The regulations generally prohibit trustees from giving a charge over fund assets, subject to a limited exception for certain derivatives contracts. The ATO has treated depositing fund assets with a provider as security for margin obligations as a breach [7].

In practice, these rules point SMSFs towards fully paid strategies: covered calls over shares the fund owns, cash-secured puts, and bought puts and calls. Overlays that rely on a margin loan or on lodging fund assets as collateral need careful legal checking before use.

## Running a US overlay from Australia

![Running a US overlay from Australia](images/m10-au-flow.png "An Australian resident running an overlay on US holdings deals with a US broker, US withholding on dividends, and Australian tax.")

- **Form W-8BEN.** A US broker will ask a non-US investor to certify foreign status on IRS Form W-8BEN, which is also how a reduced treaty rate of withholding on US dividends is claimed [8][9].
- **Foreign income and offsets.** US tax withheld on dividends may be claimable as a foreign income tax offset in the Australian return, subject to the rules [10].
- **Section 1256 is a US rule.** US investors often read that broad-based index options such as SPX receive "60/40" tax treatment. That is a US tax rule under section 1256 of the US Internal Revenue Code [11]; it does not determine how an Australian resident is taxed in Australia.
- **Time zones.** The US regular session, 9:30 am to 4:00 pm ET, is 10:30 pm to 5:00 am AWST while the US is on standard time (December), and 9:30 pm to 4:00 am AWST during US daylight time. Rolls and exercise decisions fall overnight in Perth, so overlay rules should allow orders to be placed in advance.

## Currency

An overlay run in US dollars produces US-dollar results, while an Australian investor spends and is taxed in Australian dollars. Translating the result:

**A$ return = (1 + US$ return) × opening AUD/USD ÷ closing AUD/USD − 1**

| US$ return | AUD/USD ends at 0.60 | 0.65 (unchanged) | 0.70 |
|---|---|---|---|
| +10% | +19.2% | +10.0% | +2.1% |
| 0% | +8.3% | 0.0% | −7.1% |
| −10% | −2.5% | −10.0% | −16.4% |

![The same US result in Australian dollars](images/m10-currency.png "A US-dollar return translated into Australian dollars for different closing AUD/USD rates, starting at 0.65.")

A carefully designed hedge that holds a US-dollar loss to 10% can still become a 16% Australian-dollar loss if the Australian dollar rises, or a small loss if it falls. Decide in the overlay policy whether the program and its benchmark are measured in US or Australian dollars, and whether currency is hedged separately.

> **Australian note.** Australian residents are generally taxed in Australia on their worldwide income and gains, and the Australian treatment of option premiums, closed positions, exercises and assignments has its own rules (covered in the US regulatory, tax and practical module). Keep records in both currencies and of the exchange rate for every transaction, and see a registered tax agent before starting an overlay program.

## Summary

- The account sets the limits: cash, margin (US$2,000 minimum equity), portfolio margin (firm minimum of at least US$100,000) and IRAs each allow different overlays.
- FINRA replaced the pattern day trader rules with intraday margin requirements from 4 June 2026.
- An Australian SMSF generally cannot borrow or give charges over its assets, which points it towards fully paid overlays consistent with its written investment strategy.
- Australians running US overlays deal with W-8BEN, US dividend withholding, Australian tax and an overnight time zone.
- Currency moves can add to or cancel an overlay's result; choose the benchmark currency in advance.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m10-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. FINRA, *Rule 4210. Margin Requirements*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
2. Cboe Global Markets, *Strategy-based Margin (Cboe Rule 10.3 summary)*, <https://www.cboe.com/markets/us/options/margin/strategy-based-margin/> (accessed 17 December 2026).
3. FINRA, *Understanding the New Intraday Margin Requirements*, <https://www.finra.org/investors/insights/intraday-margin-requirements> (accessed 17 December 2026).
4. Charles Schwab, *What Options Strategies Are Allowed in an IRA?*, <https://www.schwab.com/learn/story/trading-options-retirement-account> (accessed 17 December 2026).
5. Australian Taxation Office, *Create your SMSF investment strategy*, <https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/self-managed-super-funds-smsf/setting-up-an-smsf/create-your-smsf-investment-strategy> (accessed 17 December 2026).
6. Australian Taxation Office, *ATO ID 2007/58: SMSF operating a margin account (borrowing and charge over assets)*, <https://www.ato.gov.au/law/view/document?docid=AID/AID200758> (accessed 17 December 2026).
7. Australian Taxation Office, *ATO ID 2007/57: SMSF depositing fund assets as security for CFD margins*, <https://www.ato.gov.au/law/view/document?docid=AID/AID200757> (accessed 17 December 2026).
8. Internal Revenue Service, *Instructions for Form W-8BEN*, <https://www.irs.gov/instructions/iw8ben> (accessed 17 December 2026).
9. Internal Revenue Service, *Tax Treaty Table 1: Tax rates on income other than personal service income*, <https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf> (accessed 17 December 2026).
10. Australian Taxation Office, *Foreign income tax offset*, <https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/claiming-a-foreign-income-tax-offset> (accessed 17 December 2026).
11. Internal Revenue Service, *Publication 550: Investment Income and Expenses (section 1256 contracts and straddles)*, <https://www.irs.gov/publications/p550> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
