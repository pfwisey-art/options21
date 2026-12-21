# Module 7: Exercise and assignment

*Level 1: Foundations · Module 7 of 11 · US listed options · about 17 minutes*

How exercise notices flow through OCC and are randomly assigned, automatic exercise at expiry, pin risk, what you are left holding after assignment, and the basics of early exercise.

**Learning objectives.** By the end of this module you will be able to:

- Trace an exercise notice from holder to assigned writer
- Explain OCC exercise by exception and contrary instructions
- Describe pin risk and how to manage it
- Identify when early exercise is most likely

**Watch:** [From exercise to assignment (animated explainer, 63 seconds, MP4)](media/m07-animation.mp4) · [narration script](narration.md)

## Exercise and assignment in one sentence

When an option holder **exercises**, OCC **assigns** a writer of the same series, who must then fulfil the contract: deliver shares (short call), take delivery of shares (short put), or pay cash (short index option).

## How an exercise notice flows through the system

1. **The holder instructs their broker** to exercise, or the option is exercised automatically at expiry (see below).
2. **The broker (or its clearing firm) submits an exercise notice to OCC.** Only OCC clearing members deal directly with OCC; if your broker is not a clearing member, it clears through one.
3. **OCC assigns the exercise to clearing members** that have customer or firm accounts short that series, using a **random** allocation procedure [1].
4. **Each assigned clearing member allocates the assignment to one of its customers** who is short the series, using either a **random** method or **first-in, first-out (FIFO)**. FINRA Rule 2360 requires firms to use an approved, fixed method and to tell customers how it works [2][3].
5. **Settlement.** For stock and ETF options, shares and cash change hands through the National Securities Clearing Corporation on the first business day after exercise (T+1) [4]. For index options, cash equal to the in-the-money amount × US$100 is debited and credited.

![Exercise and assignment flow through OCC](images/m07-exercise-flow.png "An exercise notice travels from the holder's broker to OCC, which randomly assigns a clearing member with a short position; that firm allocates the assignment to a customer by a random or FIFO method.")

Because assignment is random, a writer cannot know in advance whether they will be the one assigned, and assignment can arrive on any business day for an American-style option. Writers usually find out the next morning (Australian residents: often before their working day starts, given the time difference).

### What each side ends up with

| Position exercised or assigned | Stock or ETF option (physical) | Index option (cash) |
|---|---|---|
| **Long call, exercised** | Pay strike × 100, receive 100 shares | Receive (settlement − strike) × US$100 |
| **Short call, assigned** | Deliver 100 shares, receive strike × 100. If you did not own the shares you are now **short** 100 shares | Pay (settlement − strike) × US$100 |
| **Long put, exercised** | Deliver 100 shares, receive strike × 100. If you did not own them you are now short | Receive (strike − settlement) × US$100 |
| **Short put, assigned** | Pay strike × 100, receive 100 shares (now **long** the stock) | Pay (strike − settlement) × US$100 |

These positions after exercise and assignment are called **deliverables**. A short call assigned without owning the stock leaves you with a short stock position that carries borrowing costs and unlimited risk, and your broker may close it for you if you lack margin.

## Automatic exercise at expiry: exercise by exception

At expiry OCC applies **exercise by exception** ("ex-by-ex"): any expiring equity or ETF option that is **in the money by at least US$0.01** per share, based on the closing price, is exercised automatically unless the clearing member instructs otherwise. Options in the money by less than that are not exercised automatically [5][6].

Holders can override ex-by-ex by giving their broker a **contrary exercise advice (CEA)**: either "do not exercise" an option that would be auto-exercised, or "exercise" one that would not be. The industry deadline for final exercise decisions is **5:30 pm ET** on expiration day; many brokers set an earlier internal deadline [5]. Since the move to T+1, OCC no longer accepts late exercise submissions [4].

> **Warning.** Automatic exercise can create a large share position you did not plan for. An in-the-money XYZ 100 call auto-exercised at expiry means paying US$10,000 for 100 shares. If you do not have the cash or margin, your broker may sell positions to cover, possibly at a bad price on Monday's open. Close or roll in-the-money options before expiry unless you intend to exercise.

![Expiration-day timeline in US Eastern and Perth time](images/m07-expiry-timeline.png "Key expiration-day times for standard US equity options, shown in US Eastern Time and the equivalent Perth (AWST) time during US standard time.")

## Pin risk

**Pin risk** arises when the underlying closes at or very near a short option's strike on expiration day. The writer cannot know whether holders will exercise, because:

- the closing price can move in after-hours trading before the 5:30 pm ET decision deadline, and news after the close can change holders' decisions;
- holders can submit contrary instructions, so an option slightly out of the money may still be exercised and one slightly in the money may be abandoned.

The writer may discover over the weekend that they hold an unexpected long or short stock position, and the stock can gap when the market reopens on Monday (late Monday night or early Tuesday morning in Perth). Cash-settled European index options such as SPX do not carry this physical-delivery pin risk, though a PM-settled index option can still finish just in or out of the money.

![Pin risk near the strike](images/m07-pin-risk.png "When the stock closes within a few cents of the strike, assignment is uncertain until after the decision deadline. The safest approach is to close short options before expiry.")

> **Key point.** The cheapest way to manage pin risk is to buy back short options that are near the money before the close on expiration day, even if they look likely to expire worthless.

## Early exercise basics

Because US stock and ETF options are American-style, a holder can exercise any time before expiry. Usually that makes no sense: exercising throws away the option's extrinsic value, and selling the option would raise more money. Early exercise is rational mainly in two situations:

- **Calls just before an ex-dividend date.** A call holder does not receive the dividend. If the dividend exceeds the remaining extrinsic value of an in-the-money call (more precisely, the value of the equivalent put), it can pay to exercise the day before the stock goes ex-dividend to capture it. Call writers on dividend-paying stocks therefore face higher early assignment risk on the last trading day before the ex-date.
- **Deep in-the-money puts.** A deep ITM put has little extrinsic value. Exercising early gets the strike price in cash now, which can then earn interest. When interest rates are meaningful, this interest can outweigh the remaining time value.

Level 2 covers the maths of early exercise. For now remember: **if you write American-style options, assignment can happen at any time**, most often when the option is deep in the money with little time value left or just before an ex-dividend date.

## Summary

- Exercise notices go from broker to OCC; OCC randomly assigns clearing members, which allocate to customers by a random or FIFO method.
- At expiry, equity options at least US$0.01 in the money are exercised automatically unless a contrary instruction is given by the 5:30 pm ET deadline (or the broker's earlier cut-off).
- Pin risk is the uncertainty of assignment when the stock closes near the strike; close near-the-money short options before expiry.
- Early exercise is mainly a concern for calls before ex-dividend dates and deep in-the-money puts.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m07-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)

## Sources

1. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
2. FINRA, *Rule 2360. Options*, <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360> (accessed 17 December 2026).
3. FINRA, *Options Allocation of Exercise Assignment Notices*, <https://www.finra.org/filing-reporting/regulatory-filing-systems/options-allocation-exercise-assignment-notices> (accessed 17 December 2026).
4. The Options Clearing Corporation, *Information Memo #54618: Elimination of Late Exercise Process (T+1)*, <https://infomemo.theocc.com/infomemos?number=54618> (accessed 17 December 2026).
5. FINRA, *Information Notice, 3 February 2021: options expiration and exercise cut-off times*, <https://www.finra.org/rules-guidance/notices/information-notice-020321> (accessed 17 December 2026).
6. The Options Clearing Corporation, *OCC Rules, Rule 805 (expiration exercise procedure)*, <https://www.theocc.com/getcontentasset/9d3854cd-b782-450f-bcf7-33169b0576ce/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/occrules.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
