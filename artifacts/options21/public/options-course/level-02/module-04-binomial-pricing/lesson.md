# Module 4: Binomial pricing

*Level 2: Pricing and volatility · Module 4 of 11 · US listed options · about 17 minutes*

One-step and multi-step binomial trees, the risk-neutral probability, the replicating portfolio, and how a Cox-Ross-Rubinstein tree prices American options and dividends.

**Learning objectives.** By the end of this module you will be able to:

- Price an option on a one-step tree by replication and by risk-neutral probability
- Build a Cox-Ross-Rubinstein tree from volatility, rate and time
- Price an American put by testing early exercise at every node
- Explain how dividends are handled and why trees converge to Black-Scholes

**Watch:** [Building a binomial tree (animated explainer, 64 seconds, MP4)](media/m04-animation.mp4) · [narration script](narration.md)

## Pricing by replication

The binomial model prices an option without any view on where the stock is going. The trick is **replication**: if you can build a portfolio of shares and borrowed cash that pays exactly what the option pays in every scenario, the option must cost the same as that portfolio, or there is an arbitrage. Cox, Ross and Rubinstein set out the method in 1979, and it remains the standard way to price American options [1][2].

## One step: the whole idea in miniature

> **Worked example.** XYZ is at US$100. In one year it will be either **US$120** (up) or **US$80** (down). The interest rate is 4% (continuously compounded). What is a one-year 100 call worth?
>
> 1. **Payoffs.** Up: 120 − 100 = 20. Down: 0.
> 2. **Hedge ratio (delta).** Buy Δ shares so the portfolio's spread matches the option's: Δ = (20 − 0) ÷ (120 − 80) = **0.5 shares**.
> 3. **Borrow.** In the down state, 0.5 shares are worth 40 while the call is worth 0, so borrow the present value of 40: 40 × e^(−0.04) = **US$38.43**.
> 4. **Cost.** 0.5 × 100 − 38.43 = **US$11.57**. That is the call's value, US$1,157 per contract.
>
> Check the up state: 0.5 × 120 − 40 = 20, exactly the call payoff. Down: 0.5 × 80 − 40 = 0. The portfolio replicates the call perfectly.

Notice what did *not* matter: the probability that the stock goes up. Two traders who disagree about XYZ's direction must still agree on the call's price, because both can replicate it.

![One-step binomial tree](images/m04-one-step.png "One-step tree for XYZ (S=100, up 120, down 80, r=4%). Holding 0.5 shares and borrowing 38.43 replicates the 100 call in both states, so the call is worth 11.57 today.")

## Risk-neutral probability

The same answer comes from a shortcut. Define the **risk-neutral probability** of an up move as

**p = (e^(rT) − d) ÷ (u − d)**

where u and d are the up and down multipliers (1.2 and 0.8 here). That gives p = (1.0408 − 0.8) ÷ 0.4 = **0.602**. The option value is the expected payoff under p, discounted at the risk-free rate: e^(−0.04) × (0.602 × 20 + 0.398 × 0) = **11.57**, as before.

p is not a forecast. It is the probability that would make a stock earn exactly the risk-free rate on average, which is the world in which replication makes risk preferences irrelevant. This idea, **risk-neutral pricing**, runs through all of option theory, including Black-Scholes and the N(d2) probabilities in Module 6 [2].

## Many steps: the Cox-Ross-Rubinstein tree

Real prices do not jump to one of two values, but if you slice the time to expiry into n small steps, a tree of up and down moves becomes a good description of how a stock can travel. Cox, Ross and Rubinstein chose the step sizes from volatility [1]:

- **u = e^(σ√Δt)** and **d = 1/u**, where Δt = T/n
- **p = (e^((r − q)Δt) − d) ÷ (u − d)**

You then work **backwards**: compute payoffs at the final nodes, and at each earlier node take the discounted risk-neutral average of the two nodes that follow.

For a one-year XYZ option with 25% volatility, 4% rate and four quarterly steps, u = 1.1331, d = 0.8825 and p = 0.5089. The tree gives a European 100 call of **11.24** and a European 100 put of **7.32**.

## American options: check for early exercise at every node

The tree's great advantage over a formula is that it handles **early exercise**. At each node, compare the value of continuing (the discounted average) with the value of exercising now, and keep the larger. For the four-step American 100 put the tree finds three nodes where exercising beats waiting, all in the low-price corner of the tree, and values the put at **8.03**, against **7.32** for the European put. The difference, 0.71, is the **early-exercise premium**.

![Four-step American put tree](images/m04-crr-tree.png "Four-step Cox-Ross-Rubinstein tree for a one-year XYZ 100 put (S=100, IV 25%, r=4%). Each node shows the share price and the option value; red nodes are where early exercise beats holding. American value 8.03 versus European 7.32.")

For the American call on a non-dividend stock the tree never finds an early-exercise node, and the American and European calls are identical, as Module 2 proved.

## Dividends on a tree

Discrete cash dividends make a recombining tree awkward, because the share price drops by a fixed dollar amount, not a percentage. A common practical fix, the **escrowed dividend** method, builds the tree on the share price minus the present value of the dividends and adds that present value back when testing early exercise [2][3].

> **Worked example.** A six-month XYZ 100 call (S = 100, 25% volatility, 4% rate) with a US$2.00 dividend in three months is worth **6.91** as a European option and **6.98** as an American option on a 500-step tree. The extra 0.07 is the value of being able to exercise just before the ex-dividend date.

## How many steps?

![Binomial convergence](images/m04-convergence.png "One-year XYZ 100 call priced on Cox-Ross-Rubinstein trees with 1 to 200 steps. The price zig-zags between odd and even step counts and converges to the Black-Scholes value of 11.84.")

With one step the call is 14.15, with four steps 11.24, with 100 steps 11.81 and with 500 steps 11.83, closing in on the Black-Scholes value of **11.84**. The odd-even zig-zag happens because the strike falls on or between nodes. In practice 100 to 500 steps price a listed option to within a cent or two, which is why brokers' American-option Greeks are usually tree-based. The European limit of the CRR tree *is* the Black-Scholes formula, the subject of Module 5.

> **Try it.** In the pricer, choose the American put, set four steps and open tree view. Then raise the steps to 200 and watch the price settle. Repeat with a dividend to see early-exercise nodes appear on the call side.

## Summary

- A binomial tree prices an option by replicating it with shares and borrowing; the hedge ratio is the option's delta.
- Risk-neutral probability p = (e^(rT) − d) ÷ (u − d) is a pricing device, not a forecast.
- Cox-Ross-Rubinstein trees set u = e^(σ√Δt), d = 1/u and work backwards from expiry.
- American options are priced by checking early exercise at every node; the gap over the European value is the early-exercise premium.
- With a few hundred steps the tree converges to Black-Scholes for European options.

## Resources

- [Slides for this module (PowerPoint)](slides.pptx)
- [Narration audio (MP3)](media/m04-narration.mp3)
- [Narration script](narration.md) and [presenter script](presenter-script.md)
- [Black-Scholes and binomial pricer (tree view)](../tools/bs-binomial-pricer.html)

## Sources

1. John C. Cox, Stephen A. Ross and Mark Rubinstein, *Option Pricing: A Simplified Approach, Journal of Financial Economics 7(3), 1979, pp. 229-263*, <https://doi.org/10.1016/0304-405X(79)90015-1> (accessed 17 December 2026).
2. John C. Hull, *Options, Futures, and Other Derivatives, 11th edition (Pearson)*, <https://www.pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000005938/9780136939917> (accessed 17 December 2026).
3. Espen Gaarder Haug, *The Complete Guide to Option Pricing Formulas, 2nd edition (McGraw-Hill)*, <https://openlibrary.org/books/OL7299213M/The_Complete_Guide_to_Option_Pricing_Formulas> (accessed 17 December 2026).

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
