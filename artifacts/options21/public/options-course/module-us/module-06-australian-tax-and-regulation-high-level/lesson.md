# Module 6: Australian tax and regulation (high level)

*US regulatory, tax and practical module · Module 6 of 7 · US listed options · about 16 minutes*

For an Australian resident, the Australian Taxation Office decides how your US option results are taxed, and ASIC's regime shapes the information and services you receive. This module gives a high-level, general-information map.

**Learning objectives.** By the end of this module you will be able to:

- Explain the difference between trader (revenue) and investor (capital) treatment
- Describe CGT event D2 and what happens to a premium when an option is exercised
- Work a covered call on US shares through assignment in AUD
- Explain general advice, AFSL and DDO context for course and broker material

**Watch:** [A covered call in Australian dollars (animated explainer, 65 seconds, MP4)](media/m06-animation.mp4) · [narration script](narration.md)

## The ATO decides most outcomes

For an Australian resident, worldwide income, including gains and losses on US options, is taxed in Australia. This module gives a high-level map of how the Australian Taxation Office (ATO) approaches options and how ASIC's regime shapes the information and services you receive. It is general information only and every item should be checked with a registered tax agent for your circumstances.

## Trader or investor

The first question changes everything: are you carrying on a business of trading, or investing? The ATO's guidance on shares sets out the difference [1]:

![Table comparing investor (capital account) and trader (revenue account) treatment](images/m06-trader-investor.png "Profits, losses, premiums and the CGT discount are all treated differently. Which column applies depends on facts, not on what you call yourself.")

- A **share trader** carries on a business: gains are ordinary income and losses are deductible against other income.
- A **share investor** holds investments: profits are subject to capital gains tax (CGT), and capital losses can only offset capital gains (or be carried forward).

The ATO looks at facts such as the repetition, volume and regularity of trades, whether you trade to a plan, how organised and businesslike you are, and the amount of capital involved. Options traders who trade frequently to a written plan may be closer to the trader end; investors who write occasional covered calls over long-term holdings are usually on capital account.

> **Warning.** Do not choose a classification because it gives a better answer this year. If you change from investor to trader or back, the treatment changes too [1].

## CGT event D2: writing an option

For an investor, **granting** (writing) an option is **CGT event D2**. The event happens when the option is granted, and the capital gain is the capital proceeds from the grant (the premium) less the expenditure to grant it [2]. That means a covered call premium is generally assessable in the income year you write the call, even if the call has not yet expired.

The legislation also deals with what happens next [3]: if the option is **exercised**, the gain or loss from the grant is disregarded and the grant and exercise are treated as one transaction. For a call you wrote over shares you own, the premium then forms part of the capital proceeds from disposing of the shares. If you have already returned the premium as a gain in an earlier year, you may need to amend that return.

For a purchased call option, the premium is generally part of the cost base of the shares acquired if you exercise (ITAA 1997 s 134-1(1), table item 1). For a purchased put option that you exercise, the premium is generally included in the cost base (second element) of the shares you dispose of by exercising it (table item 2). A purchased option that expires generally gives a capital loss.

## Worked example: a covered call through assignment

An Australian resident investor (capital account):

- Buys 100 XYZ shares at US$50 when AUD/USD is 0.65: cost base **A$7,692.31**.
- Fourteen months later writes one XYZ 55 call for 1.60 (US$160) at 0.66: **A$242.42**.
- Receives a US$0.25 dividend (US$25), with 15% (US$3.75) withheld under the treaty, at 0.65: dividend **A$38.46**, US tax **A$5.77**.
- Is assigned: sells 100 shares at US$55 (US$5,500) at 0.64: **A$8,593.75**.

![Bar chart of the covered call in Australian dollars: cost base, premium, assignment proceeds, capital gain and discounted gain](images/m06-covered-call-aud.png "Because the call was exercised, the premium joins the share sale proceeds. Each USD amount uses the exchange rate on its own date.")

Capital proceeds = A$8,593.75 + A$242.42 = A$8,836.17. Capital gain = A$8,836.17 − A$7,692.31 = **A$1,143.87** (before brokerage; calculated from unrounded amounts). Because the shares were owned for at least 12 months, an eligible individual may apply the **50% CGT discount**, giving **A$571.93**. The A$38.46 dividend is assessable, and the A$5.77 of US tax withheld may be claimable as a **foreign income tax offset (FITO)**, provided the dividend is included in assessable income [4].

> **Australian note.** Converting your USD cash back to AUD can also give a foreign currency gain or loss under the ATO's forex rules [5], and you need the exchange rates the ATO accepts for each date [6]. Keep a spreadsheet of every premium, exercise, assignment and roll with dates and rates.

## Record-keeping for rolls and assignments

Options create many small CGT events. For each one record: date, contract (OCC symbol), opening or closing, premium in USD, AUD/USD rate, AUD amount, and how it ended (expired, closed, exercised or assigned). Rolls are two transactions: closing the old option and opening a new one. The capstone's paper trading journal uses exactly these fields.

## Regulation and conduct in Australia

Options are **financial products** and **derivatives** under the Corporations Act. Three ASIC settings matter for you:

- **General advice.** This course is published under an Australian financial services licence (AFSL 247412) as general information and general advice. ASIC's RG 244 explains the difference between factual information, general advice and personal advice, and why a general advice warning appears on every page [7].
- **Licensing of brokers.** A business providing financial services to Australian retail clients generally needs an AFSL or an exemption. You can check an Australian entity on ASIC's professional registers [8].
- **Design and distribution obligations (DDO).** A target market determination is required for a financial product where, for example, a disclosure document or Product Disclosure Statement must be prepared for it, or where regulations require one (Corporations Act 2001 s 994B(1)). Issuers and distributors of such products must take reasonable steps so the product reaches consumers in the target market; ASIC's RG 274 explains how [9]. This is why an Australian broker may ask you questions about your objectives before giving you options access, in addition to the US approval process.

### ASIC warning on short-dated options and online brokers

In August 2026, ASIC warned retail investors about complex and high-risk products offered by online brokers. ASIC reviewed nine entities between March and June 2026. These entities offered short-dated exchange traded options (ETOs), futures and fractional shares to retail investors. Some offered fee-free or discounted trading, or incentives such as cash vouchers or airline reward points [10].

ASIC warned that short-dated ETOs use leverage, which can magnify gains and losses, and are highly susceptible to time decay. Investors can lose money quickly if the market does not move as anticipated.

The review found deficiencies in some entities' target market determinations, and onboarding shortcomings, such as repeated or unlimited attempts to pass onboarding questionnaires. It also found unclear disclosure of the risks and costs of fractional trading. Five entities improved their compliance practices, including two that stopped onboarding options clients while remediation was under way; one entity exited the Australian market after the review. **ASIC presented its findings thematically and did not attribute them to individual entities.** It said the findings did not apply to every entity reviewed.

ASIC suggests that investors answer four questions before investing: Do I understand this product? Is this product right for me? Where is my money held, and do I own the underlying asset? Can I afford the potential loss? Source: [ASIC 26-193MR: ASIC warns retail investors about risky products offered by online brokers](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-193mr-asic-warns-retail-investors-about-risky-products-offered-by-online-brokers) (August 2026).

## Summary

- The ATO's trader-versus-investor distinction decides whether gains are income or capital, and how losses are used.
- Writing an option is CGT event D2 when granted; if exercised, grant and exercise are one transaction and the premium joins the share proceeds.
- Convert each USD amount at the rate on its own date; US tax withheld on dividends may be a foreign income tax offset.
- Keep a complete record of every premium, roll, exercise and assignment with dates and AUD/USD rates.
- This course is general information under an AFSL; check your broker on ASIC's register and expect DDO questions.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m06-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [AUD/USD trade converter](../tools/aud-trade-converter.html)

## Sources

1. Australian Taxation Office, *Share investing versus share trading*, <https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/shares-and-similar-investments/share-investing-versus-share-trading/> (accessed 17 December 2026).
2. Australian Taxation Office, *CGT events (including D2, granting an option)*, <https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/cgt-events> (accessed 17 December 2026).
3. AustLII, *Income Tax Assessment Act 1997, section 104-40: Granting an option: CGT event D2*, <https://www5.austlii.edu.au/au/legis/cth/consol_act/itaa1997240/s104.40.html> (accessed 17 December 2026).
4. Australian Taxation Office, *Claiming a foreign income tax offset*, <https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/claiming-a-foreign-income-tax-offset> (accessed 17 December 2026).
5. Australian Taxation Office, *Foreign exchange gains and losses*, <https://www.ato.gov.au/businesses-and-organisations/corporate-tax-measures-and-assurance/foreign-exchange-gains-and-losses> (accessed 17 December 2026).
6. Australian Taxation Office, *Foreign exchange rates*, <https://www.ato.gov.au/tax-rates-and-codes/foreign-exchange-rates-overview> (accessed 17 December 2026).
7. ASIC, *RG 244 Giving information, general advice and scaled advice*, <https://asic.gov.au/regulatory-resources/find-a-document/regulatory-guides/rg-244-giving-information-general-advice-and-scaled-advice/> (accessed 17 December 2026).
8. ASIC, *Professional registers search*, <https://www.asic.gov.au/online-services/search-asic-registers/professional-registers-search> (accessed 17 December 2026).
9. ASIC, *RG 274 Product design and distribution obligations*, <https://www.asic.gov.au/regulatory-resources/find-a-document/regulatory-guides/rg-274-product-design-and-distribution-obligations> (accessed 17 December 2026).
10. ASIC, *26-193MR ASIC warns retail investors about risky products offered by online brokers*, <https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-193mr-asic-warns-retail-investors-about-risky-products-offered-by-online-brokers> (August 2026; accessed 29 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
