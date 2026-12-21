# Module 1: Who regulates US options

*US regulatory, tax and practical module · Module 1 of 7 · US listed options · about 16 minutes*

The SEC, FINRA, the options exchanges and OCC each do a different job. Knowing who does what tells you where the rules come from and where your protections stop.

**Learning objectives.** By the end of this module you will be able to:

- Describe the roles of the SEC, FINRA, the exchanges and OCC
- Explain how OCC clearing protects both sides of a trade
- Distinguish SIPC protection from protection against market losses
- Check a US broker's registration on FINRA BrokerCheck

**Watch:** [Four layers of oversight (animated explainer, 62 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## Four layers behind every trade

When you buy an SPX put or sell an AAPL covered call from Perth, your trade sits inside a layered system of US regulation. Each layer does a different job, and knowing which is which tells you where a rule comes from, who enforces it, and where your protection stops.

| Layer | Organisation | What it does for you |
|---|---|---|
| Federal regulator | **Securities and Exchange Commission (SEC)** | Oversees exchanges, clearing agencies and brokers; approves their rules |
| Self-regulatory organisation | **FINRA** (Financial Industry Regulatory Authority) | Writes and enforces rules for broker-dealers: account opening, supervision, margin |
| Markets | The **options exchanges** (Cboe, Nasdaq, NYSE and others) | List contracts and set trading rules, hours, position and exercise limits |
| Clearing | **The Options Clearing Corporation (OCC)** | Clears and guarantees every US listed option |
| Broker failure | **SIPC** | Restores customer securities and cash if a member broker fails |

![Flowchart of the SEC overseeing FINRA, the exchanges and OCC, with your broker and you underneath](images/m01-regulator-map.png "Read top to bottom: the SEC oversees the self-regulators and the clearing house; FINRA examines your broker; your trades go to an exchange and are cleared by OCC.")

## The SEC: the federal regulator

The **SEC** is the US federal agency responsible for protecting investors, maintaining fair, orderly and efficient markets, and facilitating capital formation [1]. For options traders its most important role is indirect: every exchange rule, FINRA rule and OCC rule change is filed with the SEC, and the SEC approves it or lets it take effect. When we cite an exchange or FINRA rule in this course, the SEC sits behind it.

The SEC's investor education site, Investor.gov, also publishes plain-language bulletins on options, including what to expect when opening an options account [2].

## FINRA: the rules your broker lives by

**FINRA** is a self-regulatory organisation that writes and enforces rules for the broker-dealers that deal with the public, and examines them for compliance [3]. Two FINRA rules shape your day-to-day experience more than any other:

- **Rule 2360 (Options)** covers how a firm opens and approves an options account, delivers the Options Disclosure Document, and supervises options trading [4]. Module 2 unpacks it.
- **Rule 4210 (Margin Requirements)** sets maintenance margin, the margin on uncovered options, portfolio margin and, since 4 June 2026, the new intraday margin standard [5]. Module 3 covers it.

> **Key point.** Approval levels and margin calls are not your broker being difficult. They flow from FINRA rules your broker must follow, and a broker may always set stricter house requirements on top.

## The exchanges: where the contracts live

US options trade on many competing exchanges, all quoting the same standardised contracts. The exchanges decide which classes and series are listed, the strike intervals and expiry cycles, trading hours and the rules for market makers. They also set **position limits** and **exercise limits**, the maximum number of contracts one person can hold or exercise on the same side of the market. Index products such as SPX are listed only on Cboe; most stock and ETF options trade on many venues at once.

## OCC: the guarantee behind every contract

The **Options Clearing Corporation** is the clearing house for all US listed options [6]. Once a trade is matched, OCC becomes the buyer to every seller and the seller to every buyer, a process called **novation**. Your contract is then with OCC, not with the stranger who took the other side. OCC protects that guarantee with margin collected from its clearing members and a clearing fund.

OCC also publishes the document every options trader must receive, *Characteristics and Risks of Standardized Options*, often called the **ODD** [7]. It describes how options work, exercise and assignment, and the risks of each type of position.

> **Warning.** OCC guarantees the performance of the contract between clearing members. It does not guarantee your broker, and it does not protect you from losing money on a trade.

## SIPC and what it does not cover

The **Securities Investor Protection Corporation (SIPC)** steps in when a member broker fails and customer assets are missing. Its protection is limited to US$500,000 per customer, which includes a US$250,000 limit for cash, and there is no requirement that a customer live in or be a citizen of the United States [8].

![Four cards showing OCC clearing, customer protection, SIPC limits and the risks no one covers](images/m01-protection-layers.png "Each layer covers a different failure. Notice the red card: market losses, assignment and margin calls are never covered by anyone.")

SIPC does not protect against a fall in the value of your positions, bad advice or a trade that goes wrong. It is protection against broker failure, not market risk.

> **Australian note.** Many brokers that serve Australians operate through an Australian entity that introduces your account to a US broker-dealer. Your protections then depend on both: Australian licensing and client money rules for the local entity (Module 6), and US rules, including SIPC, for the US firm that holds your assets. Read the account agreement to see which entity holds your assets.

## Checking a US firm: BrokerCheck

**FINRA BrokerCheck** is a free search of registered broker-dealers and their representatives, including disciplinary history [9]. Before you open an account, search the US firm named in your account agreement and confirm it is a FINRA member and, from its own disclosures, a SIPC member.

> **Try it.** Find the US clearing or carrying broker named in your current or intended broker's client agreement and look it up on BrokerCheck. Note its CRD number, its registration status and any disclosures.

## Summary

- The SEC is the federal regulator and approves the rules of FINRA, the exchanges and OCC.
- FINRA Rule 2360 governs options account opening and supervision; Rule 4210 governs margin.
- The exchanges list contracts and set trading rules, hours and position and exercise limits.
- OCC is the central counterparty to every US listed option and publishes the ODD.
- SIPC covers up to US$500,000 (including US$250,000 cash) if a member broker fails; nothing covers market losses.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. US Securities and Exchange Commission, *About the SEC: mission*, <https://www.sec.gov/about/mission> (accessed 17 December 2026).
2. US Securities and Exchange Commission (Investor.gov), *Opening an Options Account: Investor Bulletin*, <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-77> (accessed 17 December 2026).
3. FINRA, *About FINRA*, <https://www.finra.org/about> (accessed 17 December 2026).
4. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).
5. FINRA, *Rule 4210. Margin Requirements (including paragraph (g) portfolio margin)*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210> (accessed 17 December 2026).
6. The Options Clearing Corporation, *About OCC*, <https://www.theocc.com/company-information/about-occ> (accessed 17 December 2026).
7. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
8. Securities Investor Protection Corporation, *What SIPC Protects*, <https://www.sipc.org/for-investors/what-sipc-protects> (accessed 17 December 2026).
9. FINRA, *BrokerCheck*, <https://brokercheck.finra.org/> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
