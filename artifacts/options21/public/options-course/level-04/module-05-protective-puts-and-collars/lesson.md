# Module 5: Protective puts and collars

*Level 4: Single-leg and stock-plus-option strategies · Module 5 of 7 · US listed options · about 28 minutes*

The cost of portfolio insurance, choosing the put strike, zero-cost collars, rolling a collar, and using collars on a concentrated holding.

**Learning objectives.** By the end of this module you will be able to:

- Calculate the cost of protective puts and compare strikes and tenors
- Build a collar and a zero-cost collar and state the floor and cap
- Roll a collar up after a rally
- Apply a collar to a concentrated holding and explain the trade-offs

**Watch:** [Insuring a share position (animated explainer, 69 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## A put as insurance

A **protective put** (called a **married put** when the shares and put are bought together) is the options equivalent of an insurance policy. You own the shares and buy a put: if the stock falls below the strike, the put gains dollar for dollar and your loss stops. If the stock rises, you keep all the upside, less the premium [1].

Like any insurance, it has three terms:

- **The deductible**: the distance from the current price down to the strike.
- **The premium**: what you pay for the cover.
- **The term**: the time to expiry.

Throughout this module XYZ is at US$100, options have 90 days to expiry and IV is 25%. Prices are Black-Scholes values, illustrative and not market data.

> **Worked example.** Own 100 XYZ at US$100 and buy one 95 put for 2.41 (US$241). At expiry the worst case is (95 − 100 − 2.41) × 100 = **-US$741**, however far XYZ falls. Break-even is 102.41. Upside is unlimited.

## The cost of insurance

The cheapest-looking puts are not always cheap, and the most protective are expensive. Rolled continuously, puts cost a meaningful share of the expected return on shares:

| Put strike | Days | Premium | Cost as % of stock | Annualised cost if rolled |
|---|---|---|---|---|
| 100 (at the money) | 30 | 2.69 | 2.7% | 32.7% |
| 100 (at the money) | 90 | 4.45 | 4.5% | 18.0% |
| 95 (5% out of the money) | 30 | 0.90 | 0.9% | 11.0% |
| 95 (5% out of the money) | 90 | 2.41 | 2.4% | 9.8% |
| 90 (10% out of the money) | 30 | 0.19 | 0.2% | 2.3% |
| 90 (10% out of the money) | 90 | 1.12 | 1.1% | 4.5% |

![The cost of insurance](images/m05-insurance-cost.png "Annualised cost of protective puts on XYZ, as a percentage of the share price, if bought repeatedly. At-the-money monthly puts are the most expensive to keep rolling; far out-of-the-money puts are cheap but only protect against large falls.")

Two patterns stand out. Moving the strike further out of the money cuts the cost sharply but raises the deductible. Longer tenors cost less per year than rolling short ones, because time value decays fastest near expiry. Cboe's **PPUT** index tracks the S&P 500 with a monthly 5% out-of-the-money put [2], a useful benchmark for how a permanent put programme has performed against the plain index.

> **Key point.** Permanent protection is rarely worth its cost. Protective puts are most useful for a defined risk window, such as an earnings report, a period when you cannot monitor the market, or a holding you are not permitted or willing to sell yet.

## Choosing the put strike

Start from the loss you can accept. If a fall of more than 5% plus the premium would force you to sell, a 95 strike matches that tolerance. If you only fear a crash, a 90 or 85 strike gives catastrophe cover for much less. A strike above the current price (an in-the-money put) is effectively converting most of the share position into a put option: little upside, high cost.

Margin rules recognise the hedge. For shares hedged with an American-style put, the maintenance requirement is the lower of 10% of the put strike plus any out-of-the-money amount, or 25% of the stock value [3]. For 100 XYZ with the 95 put that is US$1,450, compared with 25% of US$10,000 unhedged.

## The collar

A **collar** pays for the put by selling an out-of-the-money call against the same shares. You keep a floor, give up gains above the call strike, and pay much less, or nothing [4].

> **Worked example.** Own 100 XYZ at US$100, buy the 95 put for 2.41 and sell the 110 call for 1.89. Net debit: 0.52 per share. At expiry the floor is (95 − 100 − 0.52) × 100 = **-US$552** and the cap is (110 − 100 − 0.52) × 100 = **US$948**.

![Protective put versus collar](images/m05-pp-vs-collar.png "Shares only (dashed), protective put (teal) and collar (gold). Both hedges put a floor under the shares; the collar gives up gains above 110 in return for a much lower cost.")

Cboe's **CLL** index tracks a collar on the S&P 500 that buys 5% out-of-the-money quarterly puts and sells 10% out-of-the-money monthly calls [5].

### The zero-cost collar

Choose the call strike so its premium equals the put's. With these inputs, the 95 put (2.41) is paid for by the 108 call (2.38), a net cost of 0.03. The trade-off is a lower cap. In real markets equity puts usually trade at higher implied volatility than calls (**skew**, Level 2), so the zero-cost call strike is often closer to the current price than a flat-volatility model suggests.

A variation sells a further out-of-the-money put to cheapen the protection. Cboe's **CLLZ** index buys a put 2.5% out of the money, sells one 5% out of the money, and sells a call that pays for that put spread [6]. Protection then covers only the band between the two put strikes; Level 5 calls this structure a **fence**.

## Rolling a collar

Suppose XYZ rallies to US$112 with 30 days left. The 110 call is now worth 4.49 and the 95 put only 0.02: your gains above 110 are capped and the floor is far below. To **roll up**, close both legs and open a new 90-day collar, say buying the 105 put (2.26) and selling the 125 call (1.74). Including the cost of buying back the in-the-money call, the roll is a net debit of -US$499.

![Rolling a collar up](images/m05-roll-collar.png "After the rally, the original 95/110 collar (red) is replaced by a 105/125 collar (green). The floor rises from 95 to 105 and the cap from 110 to 125, with all cash flows included.")

Rolling locks in part of the rally as a higher floor. The cost is the buy-back of the in-the-money call, which you pay because the old cap was reached.

## Collars on a concentrated holding

Collars are widely used by investors with a large position in one stock, such as employee shares or an inheritance, who cannot or do not want to sell. Consider 2,000 XYZ worth US$200,000. Twenty 95/110 collars set a floor at about -US$11,040 for 90 days, at a net cost of 0.52 per share, and keep the shares (and the dividends) in your hands.

Points to weigh:

- **Assignment on the short calls** sells shares, which may be the very sale the collar was meant to avoid. Monitor ex-dividend dates and roll in-the-money calls before them [7].
- **Liquidity.** Twenty contracts in a liquid name is routine; in a thinly traded stock, use limit orders and consider spreading entries over time.
- **Tax.** A collar does not normally sell your shares, but assignment does. Rules vary by jurisdiction; get advice before collaring a large holding.

> **Australian note.** For an Australian investor holding US shares, the floor is in US dollars. A fall in USD against AUD still reduces the value in Australian dollars even if the collar holds. Currency hedging is a separate decision. Tax treatment of options used as hedges is general information only; consult a registered tax agent.

> **Try it.** The [protective put and collar builder](../tools/collar-builder.html) calculates floor, cap, net cost and break-even for any put and call strikes, with a payoff chart. The strategy cards cover a [SPY protective put](card-protective-put.html), an [AAPL collar](card-collar.html) and a [SPY zero-cost collar](card-zero-cost-collar.html).

## Summary

- A protective put sets a floor under shares and keeps the upside, at the cost of the premium [1].
- Rolled continuously, puts are expensive; they are most useful for defined risk windows.
- A collar sells a call to pay for the put, trading upside for a cheaper floor [4].
- Roll a collar up after a rally to lift both the floor and the cap.
- Cboe's PPUT, CLL and CLLZ indices benchmark these programmes [2][5][6].

## Resources

- [Strategy card: Protective put (married put)](card-protective-put.html)
- [Strategy card: Collar](card-collar.html)
- [Strategy card: Zero-cost collar](card-zero-cost-collar.html)
- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Protective put and collar builder](../tools/collar-builder.html)
- [Reg T margin calculator](../tools/margin-calculator.html)

## Sources

1. Options Industry Council, *Protective Put (Married Put)*, <https://www.optionseducation.org/strategies/all-strategies/protective-put-married-put> (accessed 17 December 2026).
2. Cboe Global Indices, *Cboe S&P 500 5% Put Protection Index (PPUT) methodology*, <https://cdn.cboe.com/api/global/us_indices/governance/PPUT_Methodology.pdf> (accessed 17 December 2026).
3. Cboe Global Markets, *Cboe Margin Manual*, <https://cdn.cboe.com/resources/membership/Margin_Manual.pdf> (accessed 17 December 2026).
4. Options Industry Council, *Collar (Protective Collar)*, <https://www.optionseducation.org/strategies/all-strategies/collar-protective-collar> (accessed 17 December 2026).
5. Cboe, *CBOE S&P 500 95-110 Collar Index (CLL) description*, <https://cdn.cboe.com/resources/indices/documents/newcollardescriptionoct1909.pdf> (accessed 17 December 2026).
6. Cboe Global Indices, *Cboe Zero-Cost Put Spread Collar Indices methodology (CLLZ)*, <https://cdn.cboe.com/api/global/us_indices/governance/Cboe_Zero-Cost_Put_Spread_Collar_Indices_Methodology.pdf> (accessed 17 December 2026).
7. Options Industry Council, *Exercising Options (early exercise and assignment)*, <https://www.optionseducation.org/optionsoverview/exercising-options> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
