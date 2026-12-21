# Module 9: Why use options, and what can go wrong

*Level 1: Foundations · Module 9 of 11 · US listed options · about 16 minutes*

Leverage, hedging, income, defined risk and flexibility, matched against time decay, magnified losses, uncovered writer risk, liquidity risk and gap risk.

**Learning objectives.** By the end of this module you will be able to:

- Explain five main uses of options
- Quantify leverage with a worked example
- Identify the main risks for buyers and writers
- Explain why stop orders do not protect against gaps

**Watch:** [Leverage cuts both ways (animated explainer, 59 seconds, MP4)](media/m09-animation.mp4) · [narration script](narration.md)

## Why people use options

Options are flexible tools. The same contract can be used to speculate, to protect a portfolio, or to generate income, depending on which side you take and what else you hold. The OIC and SEC investor materials list the same core uses [1][2].

### 1. Leverage

An option controls 100 shares for a fraction of their price. If XYZ trades at US$100, buying 100 shares costs US$10,000, while a 100-strike call might cost US$320. If XYZ rises to US$110 by expiry:

| | Outlay | Value at expiry (XYZ US$110) | Profit | Return |
|---|---|---|---|---|
| 100 shares | US$10,000 | US$11,000 | US$1,000 | **+10%** |
| One 100 call | US$320 | US$1,000 | US$680 | **+213%** |

That is leverage: a small percentage move in the stock produces a large percentage move in the option. But leverage works both ways, as the next section shows.

![Leverage cuts both ways](images/m09-leverage.png "Percentage return at expiry on 100 shares bought at US$100 versus one 100 call bought for US$3.20, across expiry prices. The call returns far more on a rise and loses 100% if the stock finishes at or below the strike.")

### 2. Hedging (insurance)

An investor who owns 100 shares of XYZ at US$100 can buy a 95-strike put. Whatever happens, they can sell their shares at US$95 until expiry, so their loss is capped at the US$5 per share fall to the strike plus the premium paid. This is the **protective put**, covered in Level 4. Index puts on SPX, XSP or SPY can hedge a whole diversified portfolio.

![A protective put limits the downside](images/m09-protective-put.png "100 shares bought at US$100 with and without a 95-strike put bought for US$1.30. The put caps the loss at US$630 in exchange for a lower profit if the stock rises.")

### 3. Income

Writing options collects premium. Investors who own shares can write covered calls against them, collecting premium in exchange for capping their upside; investors who would be happy to buy a stock lower can write cash-secured puts. Cboe publishes benchmark indices, such as the BXM (S&P 500 BuyWrite Index), that track systematic option-writing strategies; Level 8 examines them.

### 4. Defined risk

A long option, or a spread with a long option protecting a short one, has a maximum loss known on the day you open it. That lets traders size positions precisely, which is harder to do with shares and a stop-loss that can be gapped through.

### 5. Flexibility

Options let you express views that shares cannot: that a stock will stay in a range, that it will move sharply in either direction, that volatility will rise or fall, or that a move will happen by a certain date. Levels 4 to 7 build these strategies.

## What can go wrong

Every one of those benefits has a matching risk. The OCC's *Characteristics and Risks of Standardized Options* sets out the risks in detail, and you should read it in full before you trade [3].

### Time decay

Option buyers pay extrinsic value that disappears by expiry. You can be right about direction and still lose money if the move comes too late or is too small. In the leverage example, XYZ must finish above US$103.20, not just above US$100, for the call buyer to profit.

### Leverage magnifying losses

The same leverage that turned a 10% stock rise into a 213% option gain turns a flat or falling stock into a **100% loss** of the premium. Buying options with money you cannot afford to lose, or buying many more contracts than the equivalent share position, is how beginners empty their accounts.

### Uncovered writer risk

A writer of an uncovered call has **unlimited** potential loss; a writer of an uncovered put can lose almost the full strike value. Losses can be many times the premium collected. If a stock jumps on a takeover bid, an uncovered call writer may face a loss of tens of thousands of dollars per contract overnight. Brokers require high options approval levels and margin for uncovered writing (Module 11), and can close positions without notice if margin is not met.

![An overnight gap against an uncovered call writer](images/m09-gap-risk.png "An uncovered 100 call written for US$3.20. If the stock gaps from US$98 to US$130 on a takeover bid, the loss is US$2,680 per contract with no chance to exit in between.")

### Liquidity risk

Many option series trade rarely. Wide bid-ask spreads raise costs, and in a fast market quotes can widen sharply just when you need to exit. Always check volume, open interest and the spread before trading (Module 5).

### Gap risk

Prices can jump between one trade and the next, especially overnight and around earnings announcements. Stop orders do not protect against gaps: they trigger at the next available price. Australian residents trading US options face an extra practical issue: the US session runs overnight in Australia, so positions can move while you sleep.

### Other risks

- **Assignment and exercise risk** for writers of American-style options (Module 7).
- **Corporate actions** that change the contract's deliverable (Module 10).
- **Currency risk** for Australian residents: gains and losses are in US dollars, and the AUD/USD rate can add to or offset them.
- **Operational risk**: entering the wrong series, quantity or side. Check every order before sending.

> **Warning.** Do not trade options with money you cannot afford to lose. Do not write uncovered options until you fully understand the margin and assignment consequences. Paper trade first.

## Summary

- Options offer leverage, hedging, income, defined risk and flexibility.
- The matching risks: time decay, leverage magnifying losses, unlimited or large writer losses, liquidity and gap risk, assignment and corporate action risks, and currency risk for Australians.
- Read OCC's *Characteristics and Risks of Standardized Options* before trading.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m09-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Payoff diagram builder](../../tools/payoff-builder.html)

## Sources

1. Options Industry Council, *What is an Option?*, <https://www.optionseducation.org/optionsoverview/what-is-an-option> (accessed 17 December 2026).
2. US Securities and Exchange Commission (Investor.gov), *An Introduction to Options: Investor Bulletin*, <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-63> (accessed 17 December 2026).
3. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
