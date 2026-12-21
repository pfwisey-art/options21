# Module 10: Contract adjustments for corporate actions

*Level 1: Foundations · Module 10 of 11 · US listed options · about 17 minutes*

How OCC adjusts options for splits, reverse splits, special dividends, spin-offs and mergers, and how adjusted series are created, named and quoted.

**Learning objectives.** By the end of this module you will be able to:

- Explain why and how OCC adjusts option contracts
- Calculate the terms after whole-number and fractional splits
- Apply the special dividend adjustment rule
- Recognise adjusted series and check their deliverables

**Watch:** [Adjusting for a split (animated explainer, 62 seconds, MP4)](media/m10-animation.mp4) · [narration script](narration.md)

## Why contracts are adjusted

Corporate actions such as stock splits, special dividends, spin-offs and mergers change the number or value of shares an option was written on. If the contract terms were left alone, an option holder or writer could be unfairly helped or harmed by an event that has nothing to do with the market. So OCC adjusts the terms of affected options to preserve the economic value of positions as closely as possible [1].

Adjustment decisions for US-listed options are made by OCC's adjustment panel, and OCC publishes each decision in an **Information Memo** on its website, usually before the effective date. Information memos are the authoritative source for any adjustment; broker notices summarise them.

## What can change

An adjustment can change one or more of:

- **the number of contracts** you hold,
- **the strike price**,
- **the deliverable** (the number of shares, or the shares plus cash or other securities, delivered on exercise), and therefore the **multiplier**,
- **the option symbol**: adjusted, non-standard contracts get a numeral added to the root, such as XYZ1, then XYZ2 for a later adjustment [2].

## Stock splits and reverse splits

**Whole-number splits** (2-for-1, 3-for-1, 4-for-1 and so on) are usually handled by increasing the number of contracts and dividing the strike, so the contracts stay standard with 100 shares each.

> **Worked example: 2-for-1 split.** You hold 1 XYZ 200 call (100 shares). After a 2-for-1 split you hold **2 XYZ 100 calls**, each for 100 shares. Total exercise value is unchanged: 1 × 200 × 100 = US$20,000 before, and 2 × 100 × 100 = US$20,000 after.

**Fractional splits** (such as 3-for-2) and **reverse splits** usually change the deliverable instead. The number of contracts stays the same, the strike is divided by the split ratio, and each contract now delivers a non-standard number of shares.

> **Worked example: 3-for-2 split.** You hold 1 XYZ 60 call. After a 3-for-2 split you still hold **1 contract**, now on the adjusted root XYZ1, with a strike of 60 ÷ 1.5 = **US$40** and a deliverable of **150 shares**. Exercise value: 40 × 150 = US$6,000, the same as 60 × 100 before.

> **Worked example: 1-for-10 reverse split.** You hold 1 XYZ 5 put. After a 1-for-10 reverse split the deliverable becomes **10 new shares** per contract and the strike stays at US$5 per *old* share. Exercise now delivers 10 new shares for US$500 in total (equivalent to US$50 per new share). The strike is not multiplied by 10; instead the contract delivers fewer shares for the same total exercise price. Always read the OCC memo for the exact terms.

![Split adjustments compared](images/m10-split-adjustments.png "A 2-for-1 split doubles the number of contracts and halves the strike. A 3-for-2 split keeps one contract, divides the strike by 1.5 and changes the deliverable to 150 shares.")

## Cash dividends

**Ordinary cash dividends are not adjusted for.** A dividend paid under a company's regular dividend policy, whatever its size, is treated as ordinary, and option prices already reflect expected dividends [3].

**Special (non-ordinary) cash dividends** generally are adjusted, but only if the amount is at least **US$12.50 per contract** (12.5 cents per share on a standard contract). The usual adjustment reduces the strike price by the dividend amount on the ex-date [3].

> **Worked example: special dividend.** XYZ declares a one-off special dividend of US$3.00 per share. A 50 call is adjusted to a strike of **US$47** on the ex-date, still for 100 shares. Before the dividend the call was in the money by (S − 50); after the stock drops by about US$3 on the ex-date it is in the money by about (S − 3 − 47), the same amount.

## Spin-offs, rights and other distributions

When a company spins off a subsidiary or distributes other securities, the usual adjustment is to change the **deliverable** to include the distributed securities. For example, after a spin-off of one share of NewCo for every two XYZ shares, each XYZ option might deliver 100 XYZ shares plus 50 NewCo shares, with the strike unchanged. Rights offerings are adjusted when the rights have value. Each case is set out in its OCC memo.

## Mergers, takeovers and schemes

When a company is acquired:

- **For cash:** the deliverable becomes the cash amount per share × 100. Once the deal closes, the options are effectively a claim on fixed cash, and they normally have their expirations accelerated so that they expire soon after the merger closes.
- **For shares of the acquirer:** the deliverable becomes the acquirer's shares at the exchange ratio, for example 100 XYZ shares replaced by 75 ACQ shares.
- **For a mix of cash and shares:** the deliverable becomes the mix.

Takeover announcements also cause big jumps in the target's share price, which is a major gap risk for uncovered call writers (Module 9).

> **Australian note.** Australian takeovers are often done by scheme of arrangement. In the US most acquisitions are mergers approved by shareholders or tender offers. Either way, the principle is the same: OCC adjusts the option's deliverable to whatever a shareholder receives.

## How adjusted series are created and quoted

After an adjustment:

- The adjusted series continue to trade under the new root (for example XYZ1) until they expire, but exchanges generally **do not list new expiries** in adjusted series. New standard series (XYZ, 100 shares) are listed alongside them.
- Adjusted options often become **illiquid**, with wider spreads, because traders prefer standard series.
- Price quotes are still per "unit", but the dollar value of a quote must be multiplied by the new deliverable. A broker may show the multiplier as 150 rather than 100, or show a deliverable of "100 XYZ + 50 NEWCO".

> **Warning.** Always check the deliverable before trading an option with a numeral in its root. An XYZ1 call priced at 2.00 is not necessarily a US$200 contract.

![A special dividend adjustment](images/m10-special-dividend.png "A US$3.00 special dividend: the strike of a 50 call is reduced to 47, so the intrinsic value is the same before and after the ex-date drop.")

## Summary

- OCC adjusts options for corporate actions to preserve value, announced in OCC Information Memos.
- Whole-number splits increase contracts and reduce strikes; fractional and reverse splits change the deliverable and add a numeral to the root.
- Ordinary dividends are not adjusted; special dividends of at least US$12.50 per contract usually reduce the strike.
- Mergers and spin-offs change the deliverable to whatever shareholders receive.
- Adjusted series are non-standard and often illiquid; check the deliverable before trading.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m10-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [OCC option symbol decoder](../../tools/occ-symbol-decoder.html)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Information Memo #26853: Contract Adjustments and the Options Symbology Initiative*, <https://infomemo.theocc.com/infomemos?number=26853> (accessed 17 December 2026).
3. The Options Clearing Corporation, *Information Memo #54262: Changes to Cash Dividend Adjustment Policies, Guidelines (6 March 2024)*, <https://infomemo.theocc.com/infomemos?number=54262> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
