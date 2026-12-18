# Narration script: Module 3, Volatility surface modelling

Voice-over for the animated explainer *Building a smile you can trust* (media/m03-animation.mp4). Total running time 64 seconds. Narration recorded with a neural Australian English voice (Microsoft Edge TTS, en-AU-WilliamNeural); re-record with a human presenter by reading the lines below against the timings.

| Time | Scene | Narration |
|---|---|---|
| 0:00 | 1 | An option chain gives you one implied volatility per strike and expiry. Plot them and you get a smile, or for equity indices, a skew. |
| 0:09 | 2 | Raw quotes are noisy, so we fit a smooth curve. SVI, the stochastic volatility inspired model, uses five parameters to describe total implied variance across strikes. |
| 0:21 | 3 | Where do smiles come from? Stochastic volatility models like Heston let volatility move and correlate negatively with price, which tilts the smile into a skew. |
| 0:32 | 4 | Jump models add sudden gaps, which steepen short-dated smiles. Local volatility finds the one volatility function that reproduces every quoted price exactly. |
| 0:43 | 5 | A usable surface must be free of arbitrage. Across strikes, the implied probability density must never be negative. Across expiries, total variance must never fall. |
| 0:55 | 6 | Here our SVI fit passes both tests: the density stays positive and longer expiries always carry more total variance. |

## Pronunciation notes

- Read tickers and acronyms letter by letter: S-P-X, S-P-Y, O-C-C, F-I-N-R-A is said "FIN-rah".
- Read dollar figures in full, e.g. "two thousand dollars".
