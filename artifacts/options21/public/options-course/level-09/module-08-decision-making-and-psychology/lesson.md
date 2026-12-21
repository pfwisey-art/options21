# Module 8: Decision-making and psychology

*Level 9: Trade management, margin and risk · Module 8 of 9 · US listed options · about 16 minutes*

How loss aversion, the disposition effect, overconfidence and revenge trading distort options decisions — and how checklists, sizing and circuit breakers neutralise them.

**Learning objectives.** By the end of this module you will be able to:

- Explain Kahneman and Tversky's prospect theory and why loss aversion drives traders to hold losing short options
- Recognise the disposition effect, overconfidence bias, revenge trading and outcome bias in live trading
- Replace willpower with structural defences: checklists, GTC orders, small size and cool-off pauses
- Separate decision quality from outcome luck when reviewing trades

**Watch:** [Decision-making and psychology (animated explainer, 57 seconds, MP4)](media/m08-animation.mp4) · [narration script](narration.md)

## Why smart traders break their own rules

Most trading education focuses on formulas, Greeks and payoff diagrams — then assumes the trader will execute them like a robot. In reality, live money triggers evolutionary instincts that work *against* probabilistic trading. Knowing the Black-Scholes formula does not stop your heart rate from spiking when a short put spread gaps against you overnight.

The solution is not trying harder to be "emotionless". The solution is **structural**: designing position sizes, checklists, automated orders and circuit breakers so that normal human emotions cannot cause permanent financial damage.

## Prospect theory and loss aversion

In 1979, psychologists Daniel Kahneman and Amos Tversky published **Prospect Theory** [1], demonstrating two findings that explain almost every bad options decision:

1. **Loss aversion:** The psychological pain of losing US$1,000 is roughly **2 to 2.5 times** as intense as the pleasure of gaining US$1,000.
2. **Asymmetric risk attitude:** People are **risk-averse in gains** (eager to grab a sure $300 now rather than risk losing it) and **risk-seeking in losses** (willing to take a dangerous gamble to avoid locking in a sure $1,000 loss).

![Why losses hurt roughly twice as much as gains feel good](images/m08-prospect.png "Kahneman & Tversky's prospect theory value function explains why traders cut winners early and hold losers too long.")

In 1998, Terrance Odean documented this exact behaviour in real brokerage accounts and termed it the **disposition effect** [2]. In options trading, the disposition effect is lethal because short options already have negative skew: grabbing small profits while refusing to cut losing short puts turns a modest statistical edge into a slow-motion blow-up.

## Five behavioural traps and their structural defences

![Five behavioural traps and their structural defences](images/m08-biases.png "Match each cognitive bias with an external rule rather than relying on willpower.")

1. **Loss aversion and the disposition effect.** *Symptom:* cancelling your stop alert because "it is oversold and must bounce". *Defence:* write the exit trigger before entry, size small enough that taking the loss does not hurt emotionally, and accept that small losses are the normal cost of doing business.
2. **Overconfidence after a winning streak.** *Symptom:* ten straight profitable short put spreads in a quiet market convince you the strategy is "easy", so you triple contract size right before a Volmageddon-style regime shift. *Defence:* strict fixed-fraction sizing (Module 2) and a written rule prohibiting discretionary size increases mid-quarter.
3. **Revenge trading.** *Symptom:* immediately opening an oversized, off-plan trade to "win back" a painful loss before the close. *Defence:* a mandatory **24-hour cool-off rule** after any full-stop loss or any day exceeding your daily loss limit.
4. **Outcome bias ("resulting").** *Symptom:* praising a reckless, oversized trade because it happened to expire worthless, or abandoning a sound plan after two unlucky losses. *Defence:* grade every trade in your journal with a binary **Process Score (Followed Plan: Yes / No)** separate from dollar P&L.
5. **Action bias (boredom trading).** *Symptom:* trading thin Tier-3 chains or low-volatility setups simply because cash is sitting idle. *Defence:* keep idle cash earning Treasury bill yields so doing nothing has a positive return.

## The 60-second pre-trade checklist

![The 60-second pre-trade behavioural checklist](images/m08-checklist.png "Five fast yes/no gates that catch impulsive trades before capital is committed.")

Surgeons and airline pilots use checklists not because they lack skill, but because checklists prevent preventable errors under fatigue or stress. Before transmitting any options order, answer five yes/no questions:

1. Does this setup match my written trading plan?
2. Is worst-case or stress-test risk within my 1%–2% per-trade limit and book heat cap?
3. Is the bid-ask spread tight, with no surprise earnings or ex-dividend trap?
4. Are my profit target, loss trigger and max-one-roll rule already written down?
5. Am I calm, rested and trading for edge — not tired, frustrated or trying to recover a loss?

If *any* answer is No, close the order ticket.

## Account-level circuit breakers

Include an explicit **circuit breaker** in your trading plan:
- **Level 1 (−5% monthly drawdown):** Automatically cut new position size in half for the rest of the month.
- **Level 2 (−10% monthly drawdown):** Stop opening new trades for one full week; audit every trade in your journal for sizing errors, correlation concentration or regime mismatch before resuming at reduced size.

> **Australian note.** Fatigue is a major hidden bias for Australian traders watching US markets late at night in AWST. Never make discretionary adjustments at 2:00 am Perth time — prepare orders and alerts during the day, place GTC limit targets, and let your written rules do the work overnight.

## Building a sustainable trading routine

Behavioural errors spike when trading competes with daily work, family stress or lack of sleep. Three simple habits protect decision quality over years:
- **Separate analysis time from market hours.** Scan chains, calculate position sizes and write down order prices while the market is closed.
- **Limit screen watching.** Checking P&L every five minutes amplifies loss aversion and tempts mid-trade tinkering; check positions at fixed scheduled times (or rely on price alerts).
- **Keep risk genuinely small.** The single fastest cure for trading anxiety is cutting contract size in half — when a full stop-out is only 0.5%–1% of equity, following your written rules becomes effortless.

## External accountability

Even experienced traders benefit from external accountability: sharing your one-page written plan and monthly process-score summary with a trusted peer or study group makes it much harder to rationalise breaking your own rules. Simply knowing you will have to explain an off-plan trade at the end of the month stops most impulsive clicks before they happen.

## Summary

- Prospect theory explains why losses hurt roughly twice as much as gains feel good, driving traders to cut winners early and hold losers too long.
- Guard against overconfidence after winning streaks, revenge trading after losses, outcome bias and boredom trading.
- Replace willpower with structure: small fixed-fraction sizing, a 60-second pre-trade checklist, GTC orders and account-level drawdown circuit breakers.
- Never make discretionary trading decisions while fatigued late at night.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m08-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Position sizer & Kelly calculator](../tools/position-sizer.html)

## Sources

1. Daniel Kahneman and Amos Tversky, Econometrica 47(2), *Prospect Theory: An Analysis of Decision under Risk (1979)*, <https://doi.org/10.2307/1914185> (accessed 18 December 2026).
2. Terrance Odean, Journal of Finance 53(5), *Are Investors Reluctant to Realize Their Losses? (1998)*, <https://doi.org/10.1111/0022-1082.00072> (accessed 18 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
