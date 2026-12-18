# Narration script: Module 9, Limits of the Greeks

Voice-over for the animated explainer *Where the Greeks break down* (media/m09-animation.mp4). Total running time 87 seconds. Narration recorded with a neural Australian English voice (Microsoft Edge TTS, en-AU-WilliamNeural); re-record with a human presenter by reading the lines below against the timings.

| Time | Scene | Narration |
|---|---|---|
| 0:00 | 1 | The Greeks are the best language options traders have, but they are local approximations from a simplified model. Knowing where they break is what keeps you out of trouble. |
| 0:09 | 2 | First, model dependence and skew dynamics. Black-Scholes assumes implied volatility stays flat when the stock moves. In equity markets, volatility usually rises when stocks fall. |
| 0:22 | 3 | Because of that negative correlation, a call's true minimum-variance hedge ratio is lower than its Black-Scholes delta. Traders call this the skew-adjusted or minimum-variance delta. |
| 0:33 | 4 | Second, jumps. Overnight earnings or macro shocks leap straight over strikes without trading in between. You cannot re-hedge a gap while the market is closed. |
| 0:44 | 5 | Third, discrete hedging error. Even without jumps, hedging once a day instead of continuously leaves random profit and loss. Re-hedging more often shrinks the error with the square root of the number of hedges, but raises transaction costs. |
| 0:59 | 6 | Finally, large moves break the Taylor approximation. On ten short XYZ puts hit by a fifteen percent drop and a fifteen point volatility spike, delta alone misses the loss by over five thousand dollars, and even delta, gamma and vega together miss by sixteen hundred. |
| 1:17 | 7 | Use the Greeks for daily risk intuition and small moves. For earnings, gaps and stress tests, always run full revaluation. |

## Pronunciation notes

- Read tickers letter by letter: S-P-Y, S-P-X, V-I-X, Q-Q-Q.
- Read Greek letters as words: delta, gamma, theta, vega, rho. Read "IV" as "I-V" or "implied volatility".
- Read option prices as dollars and cents per share, e.g. "three dollars twenty" for 3.20.
