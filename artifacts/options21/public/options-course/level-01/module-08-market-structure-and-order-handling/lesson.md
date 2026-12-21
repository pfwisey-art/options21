# Module 8: Market structure and order handling

*Level 1: Foundations · Module 8 of 11 · US listed options · about 17 minutes*

Exchanges, brokers, market makers, OPRA and OCC; novation; order types; price-time and pro-rata priority; complex multi-leg orders; and the 2026 replacement of the pattern day trader rule.

**Learning objectives.** By the end of this module you will be able to:

- Describe the roles of brokers, exchanges, market makers, OPRA and OCC
- Explain novation and why it removes counterparty risk
- Choose appropriate order types for options
- Explain complex (multi-leg) orders and matching priority

**Watch:** [The life of an order (animated explainer, 54 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## The players

A US options trade passes through several organisations, each with a defined role [1].

| Participant | Role |
|---|---|
| **You (the customer)** | Places orders through a broker |
| **Broker-dealer** | Registered with the SEC, a member of FINRA. Approves your options account, accepts and routes your orders, holds your positions, and calculates margin. Your broker may be a clearing member of OCC itself or may clear through one |
| **Options exchange** | Runs the order book and matching engine. There were around 20 US options exchanges in 2026, operated by groups including Cboe, Nasdaq, NYSE (ICE), MIAX and MEMX [2] |
| **Market makers** | Exchange members who continuously quote bids and offers in their assigned options |
| **OPRA** | Consolidates quotes and trades from every exchange into one data feed [3] |
| **OCC** | The clearing house. Becomes the counterparty to every trade through novation, guarantees performance, and processes exercise and assignment |
| **Regulators** | The SEC oversees exchanges, OCC and broker-dealers; FINRA supervises broker-dealers' conduct |

![US options market structure](images/m08-market-structure.png "How an order moves from a customer through a broker to an exchange, where it is matched, and then into clearing at OCC. OPRA distributes prices from every exchange.")

## Clearing and novation

When your buy order matches a sell order on an exchange, the trade is reported to OCC through the two sides' clearing members. OCC then **novates** the trade: the original contract between buyer and seller is replaced by two contracts, one between the buyer's clearing member and OCC, and one between OCC and the seller's clearing member. From then on, the buyer's counterparty is OCC [1].

OCC protects itself by requiring clearing members to post margin and contribute to a clearing fund, and clearing members in turn collect margin from their customers. This chain of guarantees is why you do not need to worry about who sold you an option.

![Novation through OCC](images/m08-novation.png "Before novation the buyer and seller face each other. After novation each faces OCC, which is guaranteed by clearing member margin and the clearing fund.")

## Market makers and quoting obligations

Market makers supply the liquidity that makes a multi-strike, multi-expiry market workable: few individual traders would want the same strike and expiry at the same moment. In return for benefits such as lower fees and favourable margin treatment, market makers accept obligations. On Cboe, for example, a market maker must keep continuous electronic quotes in at least **60% of the series** in its appointed classes for **90% of the time** it is required to quote, with quotes within maximum width limits [4].

Market makers make money on the bid-ask spread and manage their risk by hedging, typically with the underlying stock or futures. They are not trying to bet against you; they are trying to stay roughly neutral and earn the spread. Understanding how they hedge becomes important in Level 10.

## Order types

| Order type | What it does | When to use it |
|---|---|---|
| **Market order** | Buy or sell immediately at the best available price | Rarely in options: spreads can be wide and prices jump. Many brokers restrict market orders on options |
| **Limit order** | Buy at or below, or sell at or above, a stated price | The default for options. Start at the mid-price and adjust |
| **Stop (stop-loss) order** | Becomes a market order once a trigger price trades | Can fill far from the trigger in fast or thin markets |
| **Stop-limit order** | Becomes a limit order once triggered | Protects price, but may not fill |
| **Day / good-til-cancelled (GTC)** | How long the order stays live | Day orders expire at the close; GTC orders stay until filled or cancelled (brokers set limits) |
| **Contingent (conditional) orders** | Triggered by another price, such as the underlying stock price | Offered by many brokers; executed by the broker's systems, not the exchange |

> **Key point.** Use limit orders for options. A market order in an illiquid series can be filled at the ask of a very wide spread, or worse if the quote moves.

## How orders are matched: priority rules

Each exchange publishes its matching rules. Many use **price-time priority**: the best price trades first and, at the same price, the earliest order trades first. Some options exchanges and classes use **pro-rata** allocation, where orders at the best price share the fill in proportion to their size, often with priority overlays for public customer orders [5]. In practice this means your limit order at the best bid or offer may be filled only partially, or behind larger orders.

Because the same option trades on many exchanges, US rules require exchanges not to trade through a better price displayed on another exchange, and brokers have a duty of **best execution** for customer orders. Some brokers receive payment for order flow when they route retail options orders, and must disclose their routing arrangements in quarterly reports under SEC Rule 606.

![A simple limit order book](images/m08-order-book.png "An illustrative order book for one option series. Price-time priority fills the best price first, then the oldest order at that price.")

## Complex (multi-leg) orders

A **complex order**, also called a combination, spread or multi-leg order, combines two or more options (and sometimes stock) into one order with a single **net price**, such as "buy the 100 call and sell the 110 call for a net debit of 3.10". US exchanges run separate **complex order books** that match multi-leg orders as a package and can also fill them against the individual leg quotes [5]. The advantages are:

- **No legging risk**: both legs fill together or not at all, so you are never left with half a strategy.
- **Better pricing**: the net price can be filled inside the combined bid-ask spread of the individual legs.

Every strategy card from Level 4 onwards specifies the complex order used to enter it.

## The pattern day trader rule has changed

For years, FINRA's "pattern day trader" rule required margin accounts that made four or more day trades in five business days to keep at least US$25,000 in equity. On 14 April 2026 the SEC approved FINRA's replacement of those provisions with an **intraday margin standard**, effective **4 June 2026**. There is no longer a US$25,000 minimum or a pattern-day-trader label; instead, margin accounts must keep enough equity for their intraday exposure, and repeated failures to meet intraday margin calls can lead to restrictions [6][7][8]. Your broker's own policies still apply. The US regulatory, tax and practical module covers margin in detail.

## Summary

- Your order goes from a FINRA-member broker to one of around 20 US options exchanges; matched trades clear through OCC, which becomes everyone's counterparty by novation.
- Market makers provide continuous quotes under exchange obligations and earn the spread.
- Use limit orders. Exchanges match by price-time or pro-rata rules; brokers owe best execution.
- Complex orders fill multi-leg strategies as one package at a net price.
- The US$25,000 pattern day trader rule was replaced by an intraday margin standard on 4 June 2026.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. Databento, *OPRA: data feed specifications (list of participating US options venues)*, <https://databento.com/docs/datasets/opra-pillar> (accessed 17 December 2026).
3. Options Price Reporting Authority, *OPRA FAQs*, <https://www.opraplan.com/faqs> (accessed 17 December 2026).
4. Cboe Global Markets, *Regulatory Circular RG19-032: Market-Maker Appointments and Quoting Obligations*, <https://cdn.cboe.com/resources/regulation/circulars/regulatory/RG19-032.pdf> (accessed 17 December 2026).
5. Cboe Global Markets, *Cboe Titanium US Options Complex Book Process: order book matching*, <https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-titanium-u.s.-options-complex-book-process/order-book-matching> (accessed 17 December 2026).
6. US Securities and Exchange Commission, *Release 34-105226: Order approving amendments to FINRA Rule 4210 (intraday margin)*, <https://www.sec.gov/rule-release/34-105226> (accessed 17 December 2026).
7. FINRA, *Regulatory Notice 26-10*, <https://www.finra.org/rules-guidance/notices/26-10> (accessed 17 December 2026).
8. FINRA, *Understanding the New Intraday Margin Requirements*, <https://www.finra.org/investors/insights/intraday-margin-requirements> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
