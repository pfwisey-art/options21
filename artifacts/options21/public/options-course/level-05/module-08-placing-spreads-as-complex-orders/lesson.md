# Module 8: Placing spreads as complex orders

*Level 5: Vertical and directional spreads · Module 8 of 8 · US listed options · about 20 minutes*

How US spreads are entered as one complex order, why legging in one leg at a time is risky, and what happens when the short leg of a spread is assigned early or the stock pins the short strike at expiry.

**Learning objectives.** By the end of this module you will be able to:

- Describe how a complex order is priced and filled on US options exchanges
- Explain legging risk and how complex orders reduce it
- Explain what happens when the short leg of a spread is assigned early, and how the long leg protects you
- Manage pin risk and expiry-day procedures for spreads

**Watch:** [Placing and managing spreads (animated explainer, 67 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## One order for the whole spread

The curriculum calls this module "placing spreads as combination orders", the ASX term. On US options exchanges the equivalent is a **complex order**: a single order with two or more option legs (and sometimes a stock leg) that is priced and filled as one package at a **net price**. For the 100/110 bull call spread you do not bid for the 100 call and offer the 110 call separately; you bid a net debit, for example 3.22, for the pair.

Cboe's technical specification for its complex order book sets out the main features [1][2]:

| Feature | Cboe US options exchanges |
|---|---|
| Legs | At least 2, up to 16 (up to 100 on C1 floor-routed orders) |
| Net price increment | US$0.01 for complex orders of any ratio, except SPX/SPXW/SPXO, where the net price must be in US$0.05 steps (boxes and rolls may use US$0.01) |
| Leg execution prices | May be in US$0.01 increments in all classes, including SPX |
| Ratios | Must be entered in lowest terms (2:2 is sent as 1:1); the ratio lets the order fill in smaller pieces while keeping the proportions |
| Legging into single-option books | Permitted for complex orders with four or fewer legs |
| Auctions | A Complex Order Auction (COA) can be started in all classes |

![How a complex order is filled](images/m08-complex-order-flow.png "A complex order can rest on the complex order book and match another complex order, start a Complex Order Auction, or (with four or fewer legs) trade against the single-option order books. In each case all legs fill together or none do.")

A net price in one-cent steps matters: even when each leg's quoted market is several cents wide, the spread as a package can often trade inside the sum of the legs' spreads, because market makers price and hedge the package.

> **Key point.** Enter spreads as one complex order with a **net limit price**. You control the total you pay or receive, and you never hold one leg without the other.

## Reading a net price

- A **debit** spread is entered as a net debit: "buy the 100/110 call spread at 3.22 debit". You want to pay less, so a lower limit is better.
- A **credit** spread is entered as a net credit: "sell the 100/110 bear call spread at 3.22 credit". You want to receive more.
- Brokers label the action **buy to open** or **sell to open** for the package, and show the legs underneath. Check the legs, ratio and net price before sending.
- For a 1x2 ratio, the net price is the price of the single leg minus twice the price of the other. Cboe's example: buy 1 contract at 2.00 and sell 3 at 0.50 gives a net debit of 2.00 − 1.50 = 0.50 [2].

> **Worked example.** You want the XYZ 100/110 bull call spread. The 100 call is quoted 3.65 bid, 3.83 ask; the 110 call is 0.44 bid, 0.60 ask. Buying the legs separately at the ask and selling at the bid would cost 3.83 − 0.44 = **3.39**. The midpoint of the package is (3.74 − 0.52) = **3.22**. A complex order with a net debit limit of 3.25 might fill near the middle, saving about US$14 per spread compared with crossing both leg markets.

## Legging risk

**Legging** means entering the legs of a spread as separate orders. It is tempting when you think you can get a better price on one leg, but it creates **legging risk**:

![Legging risk](images/m08-legging-risk.png "If the long call fills and XYZ rises before the short call is sold, the short call may fill at a worse price, or not at all, leaving you with a plain long call and more money at risk than you planned.")

1. **Price risk between fills.** Suppose you buy the 100 call at 3.74 and XYZ jumps before you sell the 110 call. If the 110 call then sells for only 0.40, the spread costs 3.34 instead of 3.22. If XYZ falls, the 110 call sells for less too, and you pay more.
2. **Position risk.** If the second leg never fills, you hold a single option with different Greeks, margin and risk from the spread you planned. A credit spread whose long protective leg is missing is an uncovered short option.
3. **Margin and approval.** Brokers may treat the filled leg on its own until the other leg fills, which can trigger a margin call or a rejection if your account is not approved for uncovered options.

Legging is occasionally used deliberately by experienced traders, for example to leg out of a winning spread by closing one leg, but beginners should treat the spread as one order, entering and exiting.

## Early assignment of the short leg

US stock and ETF options are **American-style**, so the short leg of a spread can be assigned before expiry. Assignment is random among short positions in that series [3]. Two situations matter most:

- **Short calls before an ex-dividend date.** A holder may exercise a deep in-the-money call early to capture the dividend if the call's remaining time value is less than the dividend. OIC notes that a rough estimate of that time value is the price of the matching put [4].
- **Short puts deep in the money.** A put holder may exercise early to receive the strike cash and earn interest on it, when that interest exceeds the put's time value [4].

![Early assignment timeline](images/m08-assignment-timeline.png "Assignment happens overnight after an exercise. You learn of it the next morning, usually after the window to exercise your paired long option for that session has closed, so the long leg is still there but must be managed during the next session.")

What you are left with depends on the spread:

| Spread | Short leg assigned | Resulting position |
|---|---|---|
| Bull call spread | Short call | Short 100 shares + long call (a synthetic long put): defined risk |
| Bear call spread | Short call | Short 100 shares + long higher call: loss still capped by the long call |
| Bull put spread | Short put | Long 100 shares + long lower put: loss still capped by the long put |
| Bear put spread | Short put | Long 100 shares + long higher put |

Because the long option remains, the maximum loss of the spread does not increase, but the position now includes shares, uses different margin and may owe or receive a dividend. OIC explains that exercise and assignment notices are processed after the close, and that by the time a trader learns of an assignment, the window to exercise a paired long option for that session has usually already closed; many traders therefore close a short option before the close if they want to avoid assignment [4].

> **Warning.** If you are assigned on a short call, do not simply sell the long call and forget the shares: that leaves you short stock. Decide whether to exercise the long call (selling shares at its strike) or to buy back the shares and sell the call, and check which gives the better result after costs.

European-style index options such as SPX cannot be exercised early, so spreads on them have no early-assignment risk; they are also cash-settled, so expiry leaves cash rather than shares [4].

## Pin risk and expiry

**Pin risk** arises when the underlying closes very close to a short strike at expiry. OCC automatically exercises equity options that are in the money by US$0.01 or more unless the holder instructs otherwise [3][5]. But prices can move after the close, and holders can submit contrary instructions, so you cannot be sure whether a short option that is only slightly in the money, or slightly out of the money at the close, will be assigned.

![Pin risk near the short strike](images/m08-pin-risk.png "For the 100/110 bull call spread, a close just below 110 leaves you with an exercised long call (long shares), while a close just above 110 normally leaves you flat because both legs are exercised. Right at 110 the outcome is uncertain.")

For a bull call spread held to expiry:

- **XYZ below 100:** both calls expire worthless; you lose the debit.
- **XYZ between 100 and 110:** the long call is exercised and the short call expires; you are long 100 shares from the next session.
- **XYZ above 110:** both calls are exercised; the shares bought and sold cancel, and you receive the width.
- **XYZ very close to 110:** uncertain. You may end up long shares, short shares or flat, and a weekend gap can change the value of a share position you did not plan to hold.

The simplest protection is to **close spreads before the expiry close**, especially when the underlying is near either strike. For a Perth-based trader, the 4:00 pm ET close is 5:00 am AWST the next day while the US is on standard time (4:00 am AWST during US daylight saving time), so plan the exit during the Friday evening session in Perth for a Friday expiry.

> **Australian note.** US brokers set their own cut-off times for exercise instructions, which may be earlier than the exchange close [6]. Check your broker's deadlines, and remember that a notice of assignment will arrive overnight, Perth time.

> **Try it.** Use the Spread margin calculator to see how the margin changes if one leg of a credit spread is missing, and the Multi-leg P&L simulator to see the payoff around the short strike.

## Summary

- US spreads are entered as complex orders with one net price; on Cboe exchanges the net price can be in US$0.01 steps (US$0.05 for SPX), and all legs fill together or none do [1][2].
- Legging in one leg at a time exposes you to price moves between fills and to holding a single leg with different risk and margin.
- The short leg of a stock or ETF spread can be assigned early, most often short calls before an ex-dividend date and deep in-the-money short puts; the long leg still caps the loss, but you are left with a share position to manage [4][3].
- Pin risk near the short strike at expiry can leave an unexpected share position; close spreads before the expiry close.
- European-style index options such as SPX have no early exercise and settle in cash.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Spread margin calculator](../tools/spread-margin-calculator.html)

## Sources

1. Cboe Global Markets, *Cboe Titanium US Options Complex Book Process (technical specification)*, <https://www.cboe.com/document/tech-spec/document/technical-specifications/cboe-titanium-u.s.-options-complex-book-process> (accessed 17 December 2026).
2. Cboe Global Markets, *Complex Book Process: Ratios and net price increments*, <https://www.cboe.com/document/tech-spec/content/technical-specifications/cboe-titanium-u.s.-options-complex-book-process/complex-order-basics/ratios> (accessed 17 December 2026).
3. Options Industry Council, *Options Assignment (FAQ)*, <https://www.optionseducation.org/referencelibrary/faq/options-assignment> (accessed 17 December 2026).
4. Options Industry Council, *September Office Hours FAQs: Volatility Crush, Assignment Risk and Vertical Spreads (October 2026)*, <https://www.optionseducation.org/news/september-office-hours-faqs-volatility-crush,-assignment-risk-and-vertical-spreads> (accessed 17 December 2026).
5. The Options Clearing Corporation, *OCC Rules, Rule 805 (expiration exercise procedure)*, <https://www.theocc.com/getcontentasset/9d3854cd-b782-450f-bcf7-33169b0576ce/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/occrules.pdf> (accessed 17 December 2026).
6. FINRA, *Information Notice, 3 February 2021: options expiration and exercise cut-off times*, <https://www.finra.org/rules-guidance/notices/information-notice-020321> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
