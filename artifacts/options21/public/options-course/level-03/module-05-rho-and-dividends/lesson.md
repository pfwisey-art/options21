# Module 5: Rho and dividend sensitivity

*Level 3: The Greeks · Module 5 of 9 · US listed options · about 18 minutes*

Why interest rates barely register on short-dated options yet swing LEAPS by dollars per share, how dividend yield shifts calls down and puts up, and the exact rule for early exercise before an ex-dividend date.

**Learning objectives.** By the end of this module you will be able to:

- Calculate option value changes from interest-rate moves using rho
- Explain why rho matters most for LEAPS and deep in-the-money options
- Measure dividend sensitivity (psi) and explain how expected dividends reprice calls and puts
- Apply the early-exercise test for an American call before an ex-dividend date

**Watch:** [Rho, rates and dividends (animated explainer, 65 seconds, MP4)](media/m05-animation.mp4) · [narration script](narration.md)

## What rho measures

**Rho** is the change in an option's value for a one-percentage-point (100 basis points) rise in the risk-free interest rate, holding other inputs constant [1]. Under Black-Scholes-Merton, call rho is **+K·T·e^(−rT)·N(d2) ÷ 100** and put rho is **−K·T·e^(−rT)·N(−d2) ÷ 100** [2].

Long calls have **positive rho** and long puts have **negative rho**. The reason is simple financing arithmetic: buying a call lets you control the upside of 100 shares while keeping the strike price K in cash earning the risk-free rate until expiry. When rates rise, that interest income is worth more, so calls cost more. Buying a put delays the day you can sell shares and collect the strike cash, so higher rates reduce the present value of the strike and make puts cheaper.

During the decade of near-zero interest rates, many retail traders ignored rho altogether. With US 13-week Treasury bills around 4.39% and 52-week bills around 4.67% in December 2026 [3], interest rates again make a visible difference to option prices—especially on longer-dated contracts.

## Why rho matters for LEAPS and deep in-the-money options

Unlike gamma and theta, rho grows roughly **proportionally with time to expiry T** and rises as an option moves deeper into the money [4].

![Rho grows with time to expiry and moneyness](images/m05-rho-curves.png "Call rho (left) and put rho (right) for XYZ 100 options at 30 days, 180 days and 2 years. On a 30-day option the curve barely lifts off zero; on a 2-year LEAPS it approaches US$1.50 deep in the money.")

![Dollar rho per contract: weeklies versus LEAPS](images/m05-leaps-rates.png "Impact of a +1% rate rise on at-the-money XYZ 100 calls and puts per contract across five expiries. A 30-day call moves US$4; a 2-year LEAPS call moves US$96.")

| Days to expiry | ATM call rho (US$/share) | Per contract (+1% rate) | ATM put rho (US$/share) | Per contract (+1% rate) |
|---|---|---|---|---|
| 30 | +0.041 | +US$4 | −0.041 | −US$4 |
| 60 | +0.083 | +US$8 | −0.081 | −US$8 |
| 180 | +0.246 | +US$25 | −0.237 | −US$24 |
| 365 (1 year) | +0.494 | +US$49 | −0.467 | −US$47 |
| 730 (2-year LEAPS) | +0.960 | +US$96 | −0.887 | −US$89 |

> **Worked example.** An XYZ 2-year 100 LEAPS call (stock 100, IV 25%, r = 4%, illustrative) is worth 17.68 (US$1,768 per contract) with rho **+0.960**. If two-year Treasury yields rise by one percentage point to 5%, full revaluation puts the call at 18.65—a gain of **+US$0.97 per share** (+US$97 per contract). A deep in-the-money 2-year 80 call has rho **+1.111** (+US$111 per contract), because it is almost certain to pay the strike and therefore carries nearly a full two years of financing benefit.

On a 7-day or 30-day option, a 25-basis-point Federal Reserve move changes the price by roughly a penny—noise compared with delta, gamma and vega. On a portfolio of LEAPS stock replacements or long-dated collars, rho is a real exposure worth checking [2].

## Dividend sensitivity (psi)

Options holders do not receive cash dividends paid on the underlying shares. On the **ex-dividend date**, the share price typically drops by roughly the dividend amount, and forward prices reflect every expected dividend between today and expiry [1].

In Black-Scholes-Merton with continuous dividend yield q, sensitivity to a +1 percentage point rise in q is sometimes called **psi** (or dividend rho): **−T·S·e^(−qT)·N(d1) ÷ 100** for calls and **+T·S·e^(−qT)·N(−d1) ÷ 100** for puts. Higher expected dividends **lower call values** and **raise put values**.

![How dividend yield shifts call and put values](images/m05-dividend-shift.png "180-day XYZ 100 call (gold) and put (teal) as continuous dividend yield rises from 0% to 6% with r = 4%. At q = 4%, the forward equals the spot price (100) and the call and put have the exact same value (US$6.90).")

| Dividend yield q | 180-day 100 call (US$) | 180-day 100 put (US$) |
|---|---|---|
| 0% | 8.01 | 6.03 |
| 2% | 7.44 | 6.46 |
| 4% (equals r) | 6.90 | 6.90 |

Notice that a 2-year 80 LEAPS call has psi of **−1.70** (US$170 per contract for a 1% jump in dividend yield). If a company unexpectedly raises, cuts or suspends its dividend—or declares a regular cash dividend larger than the market expected—calls and puts reprice immediately. Note that **ordinary cash dividends** do not trigger an OCC strike adjustment; only special dividends meeting OCC's criteria (generally at least US$0.125 per share and non-ordinary) are adjusted [5][6].

## Dividends and early exercise of American calls

As you saw in Level 2, an American call on a stock that pays **no dividends** should never be exercised early: selling the call always recovers its remaining time value. An upcoming **ex-dividend date** is the one major exception [2].

To receive a dividend you must own the shares before the ex-dividend date (for example, SPY's December 2026 distribution goes ex-dividend on Friday 18 December 2026 [7]). If you hold an in-the-money American call the afternoon before the ex-date, you face a choice:

- **Exercise** today: you give up the option's remaining extrinsic value (which equals the corresponding put plus interest saved on the strike, by put-call parity), and you capture the cash dividend D.
- **Hold** through the ex-date: you keep the option's protection and interest saving, but the stock opens lower by roughly D tomorrow.

Therefore, early exercise is optimal on the trading day immediately before the ex-dividend date when:

**Dividend D > corresponding put price + K·(1 − e^(−r·t_rem))**

In practice, traders compare the dividend directly against the call's remaining extrinsic value (or the matching put's bid price, which is nearly the same for short remaining life).

![Dividend early exercise on an American call](images/m05-early-exercise.png "20-day XYZ 90 call with a US$1.50 cash dividend in 5 days (IV 25%, r = 4%, 120-step CRR tree, illustrative). At S = 100 the European call drops to US$8.83 (below US$10 intrinsic) because it cannot capture the dividend; the American call holds US$10.05 because holders will exercise before the ex-date.")

> **Worked example.** XYZ trades at US$100 and goes ex-dividend US$1.50 in 5 days. You hold (or are short) a 20-day 90 call. Without the dividend, the matching 90 put is worth **US$0.07** and 20 days of interest on the US$90 strike at 4% is **US$0.20**, so holding gives up only US$0.27 of value to capture US$1.50. Because 1.50 > 0.27, rational holders exercise the call before the ex-date. A binomial tree with the discrete dividend prices the American call at **US$10.05** versus just **US$8.83** for a European call.

> **Warning.** If you are **short** an in-the-money call (including the short leg of a call spread or covered call) heading into an ex-dividend date, check whether the matching put is cheaper than the dividend. If it is, expect assignment after the close the day before the ex-date. On a naked short call or call spread, being assigned leaves you short shares overnight and **liable to pay the dividend** out of your account.

> **Australian note.** For Perth readers, the US close the afternoon before an ex-dividend date is **5:00 am AWST** during US standard time (4:00 am AWST during US daylight saving). Close or roll at-risk short calls during the US session *before* that close—you cannot avoid dividend assignment once the market closes on the day before ex-date.

> **Try it.** Open the [Greeks explorer](../tools/greeks-explorer.html), select **rho**, switch days to expiry from 30 to 730, and test how dividend yield q shifts call and put values.

## Summary

- Rho measures sensitivity to a +1% move in interest rates: positive for long calls, negative for long puts.
- Rho is tiny on short-dated options (US$4/contract on a 30-day ATM call) but large on LEAPS (US$96/contract on a 2-year ATM call).
- Higher expected dividends lower call values and raise put values; ordinary cash dividends are not adjusted by OCC.
- Exercise an American call on the day before an ex-dividend date when the dividend exceeds the matching put plus remaining interest on the strike.
- Short call writers must check the ex-dividend calendar or risk early assignment and owing the dividend.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m05-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Greeks explorer (rho and dividend yield)](../tools/greeks-explorer.html)

## Sources

1. Options Industry Council, *Understanding Options Greeks*, <https://www.optionseducation.org/advancedconcepts/understanding-options-greeks> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson), chapter on the Greek letters*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938> (accessed 17 December 2026).
3. US Department of the Treasury, *Daily Treasury Bill Rates (2026)*, <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_bill_rates&field_tdr_date_value=2026> (accessed 17 December 2026).
4. Sheldon Natenberg, *Option Volatility and Pricing, 2nd edition (McGraw-Hill)*, <https://www.mhprofessional.com/option-volatility-and-pricing-advanced-trading-strategies-and-techniques-2nd-edition-9780071818773-usa> (accessed 17 December 2026).
5. The Options Clearing Corporation, *Characteristics and Risks of Standardized Options (Options Disclosure Document)*, <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document> (accessed 17 December 2026).
6. The Options Clearing Corporation, *Equity Options product specifications*, <https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications> (accessed 17 December 2026).
7. State Street Global Advisors, *SPDR Dividend Distribution Schedule (calendar year 2026)*, <https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
