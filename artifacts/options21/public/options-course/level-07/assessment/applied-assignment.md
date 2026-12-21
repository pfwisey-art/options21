# Level 7 assessment: applied analysis assignment

## Task

Complete all three parts below (total 1,200 to 1,800 words, showing every formula and intermediate calculation).

1. **SPX box spread financing (35 marks).** Price a 180-day European SPX 5800/6200 long box spread using a live or hypothetical quote, derive the implied annualised financing rate (effective compound and continuous), compare it with a 6-month US Treasury yield, and explain why the same box must never be traded on American-style single-stock options.
2. **Skew trade under a 10-point steepening (35 marks).** Construct a 30-day bullish risk reversal or 1×2 put ratio spread on SPY, record its entry prices and implied volatilities across strikes, then stress-test the position under (a) a 5% spot drop alone, and (b) a 5% spot drop combined with a 10-point downside skew steepening. Explain the role of **vanna** in the extra loss.
3. **VIX ETP contango decay (30 marks).** Using a realistic VIX futures curve in contango (state M1 and M2), explain mathematically why a constant-maturity long VIX ETP (such as VXX) loses value over 12 months even if spot VIX finishes unchanged, and summarise what 5 February 2018 demonstrated about inverse VIX ETPs.

## Rubric (100 marks; pass 65)

| Criterion | Excellent | Satisfactory | Not yet |
|---|---|---|---|
| SPX box rate & early-assignment analysis (35) | Exact payout, compound & continuous rates; clear Treasury comparison; thorough European vs American explanation (28-35) | Correct implied rate with minor rounding or brief style note (20-27) | Formula errors or missing American assignment risk (0-19) |
| Skew trade & 10-point stress test (35) | Clean leg specs; separates spot-only vs combined +10pt skew loss; accurately explains vanna feedback (28-35) | Stress test attempted; basic vanna definition (20-27) | Missing skew shock or confuses skew with parallel IV shift (0-19) |
| VIX ETP contango & Feb 2018 (30) | Quantifies monthly roll yield & 1-year compounding; cites Whaley/contango and Feb 2018 XIV/SVXY/OCC #42683 accurately (24-30) | Explains sell-low/buy-high roll and Feb 2018 qualitatively (16-23) | Confuses VIX options/ETPs with spot VIX (0-15) |

See the [model answer](model-answer.html) for worked calculations.

---

**General information only.** This material is published by Options21 (Ivanhoe International Pty Ltd, ABN 69 076 144 557, AFSL 247412) for education. It is general information and general advice only and does not take into account your objectives, financial situation or needs. Because of that, before acting on it, consider whether it is appropriate for you, having regard to your objectives, financial situation and needs, and seek personal advice if needed. Options are complex and carry significant risk: you can lose the entire premium paid, and writers of uncovered options can lose substantially more than the premium received. Before trading US-listed options, read the Options Clearing Corporation's *Characteristics and Risks of Standardized Options* (the Options Disclosure Document), available at <https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document>. Examples are illustrative, use hypothetical or historical figures, and ignore commissions, fees and taxes unless stated. Past performance is not a reliable indicator of future performance. Financial Services Guide and website disclosure information: [Financial Services Guide / Website disclosure information](https://options21.com.au/about.html#legal).
