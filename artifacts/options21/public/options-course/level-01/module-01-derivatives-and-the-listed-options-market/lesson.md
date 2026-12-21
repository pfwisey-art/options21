# Module 1: Derivatives and the listed options market

*Level 1: Foundations · Module 1 of 11 · US listed options · about 19 minutes*

What a derivative is, how options differ from forwards, futures and warrants, and why standardised, centrally cleared options transformed the market.

**Learning objectives.** By the end of this module you will be able to:

- Define a derivative and an underlying asset
- Compare forwards, futures, options and warrants
- Outline the history of US listed options from 1973
- Explain how standardisation and OCC clearing make options accessible

**Watch:** [Obligation versus right (animated explainer, 77 seconds, MP4)](media/m01-animation.mp4) · [narration script](narration.md)
**Presenter introduction:** [watch (15 seconds, MP4; AI-generated presenter)](media/m01-presenter-intro.mp4)


## What a derivative is

A **derivative** is a contract whose value comes from (is *derived* from) the price of something else, called the **underlying**. The underlying can be a share such as Apple (AAPL), an exchange-traded fund such as the SPDR S&P 500 ETF Trust (SPY), a share index such as the S&P 500 (SPX), a commodity, a currency or an interest rate. The derivative itself has no value apart from that link: if the underlying did not exist, neither would the contract.

Derivatives exist to move risk from people who do not want it to people who are willing to carry it for a price. A wheat farmer who fears falling prices, a fund manager who fears a market fall, and a speculator who wants a leveraged view on Nvidia are all using the same idea: agree today on terms for a transaction that happens, or might happen, in the future.

### Four relatives: forwards, futures, options and warrants

| | **Forward** | **Future** | **Listed option** | **Warrant** |
|---|---|---|---|---|
| What it is | Private agreement to buy or sell at a set price on a set date | Standardised, exchange-traded forward | Standardised right (not obligation) to buy or sell at a set price | Security issued by a company or financial institution giving a right to buy or sell |
| Obligation | Both sides obligated | Both sides obligated | Buyer has a right; seller (writer) has an obligation if assigned | Holder has a right; issuer has the obligation |
| Where it trades | Over the counter (OTC), bilateral | Futures exchange (for example CME) | US options exchanges (Cboe, Nasdaq, NYSE and others) | Stock exchange or OTC |
| Who guarantees it | Each counterparty bears the other's credit risk | Futures clearing house | The Options Clearing Corporation (OCC) | The issuer |
| Upfront cost | Usually none | Initial margin (a deposit) | Buyer pays a premium; seller may post margin | Holder pays the price of the warrant |
| Who can create more | The two parties | Any two traders | Any two traders (new contracts are created when a buyer and a writer both open) | Only the issuer |

The key distinction for this course is between an **obligation** and a **right**. With a forward or future, both parties must transact at the agreed price no matter what the market does, so the payoff is a straight line: every dollar the underlying moves is a dollar gained by one side and lost by the other. An option buyer has a choice. If the market moves the wrong way the buyer simply lets the option expire, so the loss is capped at the premium paid. That choice is what bends the payoff line and gives options their distinctive "hockey stick" shape.

![Long forward versus long call payoff](images/m01-forward-vs-option.png "A forward obligates both sides, so profit and loss are symmetric. A call option gives the buyer the right but not the obligation, so the downside stops at the premium paid.")

> **Key point.** A forward or future locks in a price for both sides. An option locks in a price for the buyer only if the buyer wants it, and the buyer pays a premium for that flexibility.

## A short history of listed options

Options are old. Contracts resembling options were written on tulip bulbs in seventeenth-century Holland, and in nineteenth-century New York "put and call brokers" matched buyers and sellers privately. That over-the-counter (OTC) market had serious problems: every contract had its own terms, there was no transparent price, there was almost no way to exit a position before expiry except by finding the original counterparty, and each side depended on the other to honour the deal.

The modern market began on **26 April 1973**, when the Chicago Board Options Exchange (CBOE, now Cboe Global Markets) opened as the first exchange for listed options. Trading started with **call options on 16 stocks**, and **911 contracts** changed hands on the first day [1]. The same year Fischer Black and Myron Scholes published their option pricing model, and Robert Merton extended it; together they gave traders a common language for valuing options, which you will study in Level 2.

Also in 1973, CBOE set up a clearing subsidiary, CBOE Clearing Corporation. In 1975 the US Securities and Exchange Commission (SEC) approved its transformation into **The Options Clearing Corporation (OCC)**, an industry clearing house serving every US options exchange [2]. **Put options** were introduced on **3 June 1977**, initially as a limited SEC pilot [1]. Index options followed in 1983, including options on the S&P 500 (SPX), which remain among the most actively traded options in the world.

![Timeline of the US listed options market](images/m01-timeline.png "Key milestones in the US listed options market, from CBOE's opening in 1973 to daily expiries and record volumes.")

The market has grown enormously since. OCC cleared a record **15.2 billion options contracts in 2025** (15,207,163,554), up 24.4% from 12.2 billion in 2024 [3]. In 2026, contracts with zero days to expiry (0DTE) made up roughly 60% to 66% of SPX options volume each month, reaching a record 66.2% in July, a sign of how much short-dated trading now dominates index options [4]. As of September 2026 there were around 20 separate US options exchanges, owned by a small number of exchange groups, all clearing through OCC [5].

> **Australian note.** Australia's own exchange-traded options market opened in Sydney on 3 February 1976, the first outside North America [6]. This course focuses on US-listed options, which offer far more underlyings, expiries and liquidity. Australian residents can usually access them through a broker that offers US options; the US regulatory, tax and practical module covers how.

## Why standardisation and central clearing changed everything

The 1973 innovation was not the option itself but the *listed, standardised and centrally cleared* option. Three features made options accessible to ordinary investors.

**1. Standardised terms.** Every listed equity option on a given underlying shares the same contract size (normally 100 shares), the same set of strike prices and the same expiration dates. The only thing left to negotiate is the price, the **premium**. Because thousands of traders are quoting the same contract, prices become competitive and visible to everyone.

**2. A secondary market.** Because contracts are identical, a buyer can sell an option to someone else before expiry, and a writer can buy back an identical option to cancel the obligation. You are never locked in until expiry, as you would be with a private contract.

**3. Central clearing and novation.** When a trade is matched on an exchange, OCC steps in between the two sides through a process called **novation**: it becomes the buyer to every seller and the seller to every buyer. Each trader's counterparty is OCC, not the stranger on the other side of the trade. OCC manages that risk by collecting margin from its clearing members and maintaining default resources. In 2012 the US Financial Stability Oversight Council designated OCC a *systemically important financial market utility*, reflecting its central role [2].

![Bilateral OTC trading versus central clearing through OCC](images/m01-otc-vs-cleared.png "Left: in an OTC market every pair of traders carries the other's credit risk. Right: with central clearing each trader faces OCC, which guarantees performance.")

Together these features also created a single, standard disclosure regime. Before an investor's options account can be approved, US brokers must provide the **Options Disclosure Document**, *Characteristics and Risks of Standardized Options*, published by OCC [7][8]. Module 11 covers it in detail.

> **Key point.** Listed options are standardised, so they can be traded and closed out on an exchange, and centrally cleared, so you rely on OCC rather than on the person who took the other side of your trade.

## Where options fit in the wider derivatives world

US-listed options fall into two regulatory families:

- **Options on securities** (shares, ETFs and stock indices such as SPX, NDX and RUT) are regulated by the **SEC**. They trade on securities options exchanges and clear through OCC. These are the focus of this course.
- **Options on futures** (for example options on E-mini S&P 500 futures, crude oil or gold futures) trade mainly on CME Group exchanges and are regulated by the **Commodity Futures Trading Commission (CFTC)**. They are covered in Level 7.

Brokers that deal with US retail customers are also members of **FINRA**, the self-regulatory organisation that supervises broker-dealers and writes rules such as FINRA Rule 2360 on options accounts [8].

## Summary

- A derivative takes its value from an underlying asset. Forwards and futures obligate both sides; options give the buyer a right and the writer an obligation; warrants are issued by a company or bank.
- Listed options began with CBOE on 26 April 1973 (calls on 16 stocks). OCC took its current form in 1975, and puts arrived in 1977.
- Standardised contracts, a liquid secondary market and central clearing through OCC are what make listed options practical for individual investors.
- The US options market is now very large: a record 15.2 billion contracts cleared in 2025.

> **Try it.** Write down one example of each instrument from your own experience or reading: a forward (for example a fixed-price contract to buy a car next month), a future, an option and a warrant. For each, say who carries the obligation.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m01-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. Cboe Global Markets, *The Creation of Listed Options at Cboe*, <https://www.cboe.com/insights/posts/the-creation-of-listed-options-at-cboe> (accessed 17 December 2026).
2. The Options Clearing Corporation, *Celebrating 50 Years (2023 Annual Report)*, <https://annualreport.theocc.com/2023/celebrating-50-years> (accessed 17 December 2026).
3. The Options Clearing Corporation, *OCC Annual 2025 and December 2025 Volume (5 January 2026)*, <https://www.theocc.com/newsroom/views/2026/01-05-occ-annual-2025-and-december-2025-volume> (accessed 17 December 2026).
4. Cboe Global Markets, *Market Metrics That Matter: Derivatives July 2026 Volume Highlights*, <https://www.cboe.com/insights/posts/market-metrics-that-matter-derivatives-july-2026-volume-highlights/> (accessed 17 December 2026).
5. Databento, *OPRA: data feed specifications (list of participating US options venues)*, <https://databento.com/docs/datasets/opra-pillar> (accessed 17 December 2026).
6. ASX, *Celebrating 50 years of the Australian equity options market*, <https://www.asx.com.au/blog/celebrating-50-years-of-the-australian-equity-options-market> (accessed 17 December 2026).
7. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
8. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
