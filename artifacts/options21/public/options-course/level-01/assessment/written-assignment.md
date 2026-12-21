# Level 1 assessment: written assignment (assignment scenario)

**Length:** 600 to 900 words. **Marks:** 20. Answer in plain English as if explaining to a new client. General information only; do not give personal advice.

## Scenario

Sophie lives in Perth and trades US-listed options through a broker that offers US markets. On Monday she holds:

1. **200 shares of XYZ**, bought at US$92, and **2 short XYZ 100 calls** (American-style) expiring on Friday, written for 3.10 each. XYZ is now trading at **US$108.00**. The calls are quoted 8.10 bid, 8.30 ask.
2. **1 short XYZ 105 put**, expiring the same Friday, written for 2.20.

XYZ has announced a quarterly dividend of **US$1.50 per share**, with the ex-dividend date on **Wednesday**. On **Friday** XYZ closes at **US$105.02** at 4:00 pm ET and trades at US$104.90 in after-hours trading at 5:15 pm ET.

## Questions

1. **(4 marks)** Explain, step by step, how an exercise of XYZ calls by a holder would lead to Sophie being assigned. Name the organisations involved and how the assigned party is chosen.
2. **(4 marks)** How likely is early assignment of Sophie's short calls before Wednesday's ex-dividend date, and why? Show the comparison you are making.
3. **(4 marks)** If both calls are assigned, what happens to Sophie's account? Include the cash and share movements and her overall profit or loss on the stock and calls (ignore fees and the dividend).
4. **(4 marks)** Explain the risk Sophie faces on her short 105 put at Friday's close. What would happen under OCC's exercise-by-exception rule, and why is the outcome uncertain?
5. **(4 marks)** In Perth time, when would Sophie realistically learn whether she has been assigned on the put, and what could she have done on Friday to avoid the uncertainty?

---

## Model answer

**1. How assignment works.** A holder of XYZ 100 calls tells their broker to exercise. The broker, or the clearing firm it uses, submits an exercise notice to the Options Clearing Corporation (OCC). OCC does not match the holder to the original seller; it randomly assigns the exercise to one of the clearing members that has accounts short XYZ 100 calls of that expiry. That clearing member then allocates the assignment to one of its customers who is short the series, using either a random method or first-in, first-out, as approved under FINRA Rule 2360 and disclosed to customers. If Sophie's broker's allocation selects her, she must deliver 100 shares per contract at US$100. Stock settlement occurs on the first business day after exercise (T+1).

**2. Early assignment before the ex-dividend date.** A call holder does not receive the dividend unless they own the shares before the ex-date, so a holder may exercise on Tuesday (the last day before the ex-date) if the dividend is worth more than the time value they would give up. The calls are 8.00 in the money (108 − 100). At the mid-price of 8.20, their time value is only about **0.20**, far less than the **US$1.50** dividend. A holder could gain about 1.30 per share by exercising rather than holding, so early assignment of Sophie's calls at the end of Tuesday (US time) is **highly likely**. (More precisely, holders compare the dividend with the value of the equivalent put; with the 100 put far out of the money, that is close to the call's time value.)

**3. If both calls are assigned.** Sophie must deliver 200 shares and receives 200 × US$100 = **US$20,000**. She owns the shares, so the calls are covered and she simply ends up with no XYZ shares and no calls. On the shares bought at US$92 and effectively sold at US$100: +US$8 × 200 = **US$1,600**. She also keeps the call premium: 3.10 × 100 × 2 = **US$620**. Total: **US$2,220** before fees. She does not receive the US$1.50 dividend (US$300 on 200 shares) because she no longer holds the shares on the ex-date. Her covered calls capped her upside at US$100 per share, which is the trade-off she accepted when she wrote them.

**4. Pin risk on the short 105 put.** At the 4:00 pm close XYZ is US$105.02, so the 105 put is **2 cents out of the money**. Under exercise by exception, OCC automatically exercises equity options that are at least US$0.01 in the money, so this put would **not** be exercised automatically. However, holders can submit contrary exercise instructions until 5:30 pm ET (or their broker's earlier cut-off), and at 5:15 pm the stock is trading at US$104.90 after hours, which would make the put 10 cents in the money. Some holders may choose to exercise. Because assignment is random, Sophie cannot know whether she will be assigned. If she is, she must buy 100 shares at US$105 (US$10,500) and will start the next trading session long XYZ, exposed to any gap at the open. This is **pin risk**.

**5. Timing in Perth and how to avoid it.** During US standard time Perth is 13 hours ahead of US Eastern Time (12 hours during US daylight saving). The 4:00 pm ET close on Friday is 5:00 am Saturday in Perth, and the 5:30 pm ET instruction deadline is 6:30 am Saturday. OCC processes exercises and assignments after that, so Sophie would usually see any assignment in her account over the weekend, before the market reopens at 9:30 am ET Monday (10:30 pm Monday in Perth). To avoid the uncertainty she could have **bought back the 105 put before the close on Friday** (cheap with XYZ just above 105 and minutes to expiry), or rolled it to a later expiry. Closing near-the-money short options before expiry is the standard way to remove pin risk.

## Marking rubric

| Question | Full marks require |
|---|---|
| 1 | Broker → OCC; random assignment to clearing members; random or FIFO allocation to customers; delivery at the strike; T+1 |
| 2 | Time value ≈ 0.20 compared with the US$1.50 dividend; conclusion that early exercise on the day before the ex-date is likely; reason (holder captures the dividend) |
| 3 | Deliver 200 shares, receive US$20,000; +US$1,600 stock gain; +US$620 premium; total US$2,220; dividend forgone |
| 4 | Put 2c OTM at close, not auto-exercised; holders can still exercise until 5:30 pm ET; after-hours price ITM; random assignment; resulting long stock and gap risk |
| 5 | Correct Perth conversion (5:00 am and 6:30 am Saturday AWST in US standard time); assignment known over the weekend; close or roll the put before the close |

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
