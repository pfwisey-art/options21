# Module 7: Options on futures

*Level 7: Advanced and specialist structures · Module 7 of 10 · US listed options · about 16 minutes*

CME options on E-mini S&P 500, Treasuries, crude oil, gold and agricultural futures: Black-76 pricing, SPAN futures margining, quarterly American versus weekly European exercise, and the commodity call skew.

**Learning objectives.** By the end of this module you will be able to:

- Distinguish options on futures from equity options in settlement, multiplier and exercise style
- Price an option on a future with the Black-76 model and explain why ATM futures calls and puts have equal value
- Compare SPAN / portfolio futures margining with Reg T equity option margin
- Explain why agricultural and energy commodities often exhibit call skew rather than equity put skew

**Watch:** [Options on futures and Black-76 (animated explainer, 96 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Why trade options on futures?

Outside US equities, some of the deepest and most liquid option markets in the world are **options on futures** listed on **CME Group** [1] [2]. They cover equity indexes (E-mini S&P 500, **ES**), US Treasury notes and bonds (**ZN**, **ZB**), WTI crude oil (**CL**), gold (**GC**) and agricultural commodities (corn **ZC**, soybeans **ZS**, wheat **ZW**).

Two features stand out immediately for traders — especially those in Perth:

1. **Nearly 24-hour trading.** CME Globex trades almost around the clock from Sunday evening to Friday afternoon US time, meaning liquid markets during the Australian daytime and evening.
2. **Delivery into a future.** Exercising an option on a future delivers a **long or short futures contract** (not shares of stock).

![Major CME Group options-on-futures specifications](images/m07-futures-map.png "Contract multipliers, exercise styles and skew profiles vary sharply across CME asset classes.")

For CME's flagship **E-mini S&P 500 (ES)** options (multiplier **$50 per index point**, half the size of SPX), quarterly options are **American-style** and exercise into the matching quarterly ES future, whereas weekly options (including Monday, Tuesday, Wednesday, Thursday and Friday expiries) are **European-style** and exercise into the next quarterly future, with automatic exercise for in-the-money contracts [1] [2].

## Black-76 pricing

In 1976, Fischer Black adapted Black-Scholes to options on futures [3]. Because entering a futures contract requires posting margin rather than paying the full notional price in cash, the futures price **F** already incorporates financing and dividends. There is no cost-of-carry drift term in the option formula:

- **C = e^(−rT) · [ F · N(d1) − K · N(d2) ]**
- **P = e^(−rT) · [ K · N(−d2) − F · N(−d1) ]**
- where **d1 = [ ln(F / K) + ½ σ² T ] / (σ √T)** and **d2 = d1 − σ √T**

![Black-76 symmetry on E-mini S&P 500 futures options](images/m07-black76.png "When K = F (at the money), a European futures call and put have the exact same theoretical value.")

> **Worked example.** On ES futures at 6,000 (60 days, IV 16%, r = 4%), both the 6,000 call and the 6,000 put price at **154.37 points** (US$7,718.50 at $50 per point). In equity Black-Scholes, by contrast, the ATM call would trade higher than the ATM put because of the 4% interest carry on the stock.

> **Try it.** Use the [Black-76 options-on-futures pricer](../tools/black76-pricer.html) to compute premiums, deltas, gammas, thetas and vegas across ES, CL, GC and ZC multipliers.

## Futures margining (SPAN and portfolio risk)

Options on futures are regulated by the CFTC and cleared by CME Clearing, not OCC. Instead of equity Reg T, futures brokers use risk-based portfolio margining (**SPAN** and CME's next-generation **SPAN 2** framework):

- Margin is set by simulating worst-case one-day price and volatility moves across the entire futures-and-options portfolio.
- Capital efficiency is dramatically higher than equity Reg T — which is a double-edged sword. High leverage means a sudden volatility spike can trigger **intraday margin calls** and forced liquidations if you do not hold large excess cash buffers.

## The commodity call skew

In Module 3 we saw that equity index options exhibit persistent **put skew**. Commodities frequently flip that script.

![Equity put skew versus agricultural commodity call skew](images/m07-skew-compare.png "Equities crash downward (put skew); grain and oilseed markets spike upward on droughts and supply shocks (call skew).")

CME research on agricultural options shows that out-of-the-money calls on corn, soybeans and wheat have traded at higher implied volatility than equivalent puts **74% to 99% of the time** since 2017, depending on the crop. Producers naturally hedge by selling calls or buying puts, while commercial buyers and speculators bid up upside calls against drought or supply disruption. Gold also frequently develops call skew during macroeconomic stress, whereas crude oil usually retains put skew except during acute geopolitical supply scares.

> **Key point.** Never copy-paste an equity option strategy (such as selling naked calls to fund puts) into an agricultural or energy future without checking which side carries the tail risk and skew.

> **Australian note.** Australian futures traders historically traded SPI 200 options on ASX 24. Moving to US CME futures options (ES, ZN, CL, GC) opens vastly deeper liquidity across 24-hour sessions, though you trade in USD and under US CFTC-regulated clearing.

## Summary

- CME options on futures deliver a futures contract upon exercise and trade nearly 24 hours a day.
- ES options ($50 multiplier) use American exercise on quarterlies and European exercise on weeklies.
- Black-76 replaces spot S with futures price F and removes carry drift, so ATM futures calls and puts have identical value.
- Futures SPAN margining is highly capital-efficient but amplifies leverage risk; agricultural commodities typically show **call skew** rather than put skew.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-76 options-on-futures pricer](../tools/black76-pricer.html)

## Sources

1. CME Group, *E-mini S&P 500 Tuesday and Thursday options: frequently asked questions*, <https://www.cmegroup.com/articles/faqs/e-mini-s-p-500-tuesday-and-thursday-options-frequently-asked-questions.html> (accessed 17 December 2026).
2. CME Group, *CME Rulebook Chapter 358A: Options on E-mini S&P 500 Stock Price Index Futures*, <https://www.cmegroup.com/content/dam/cmegroup/rulebook/CME/IV/350/358A/358A.pdf> (accessed 17 December 2026).
3. Black, F., *The pricing of commodity contracts, Journal of Financial Economics 3(1-2), 1976*, <https://doi.org/10.1016/0304-405X(76)90024-6> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
