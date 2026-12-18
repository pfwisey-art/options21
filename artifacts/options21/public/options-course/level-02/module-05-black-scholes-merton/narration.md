# Narration script: Module 5, Black-Scholes-Merton

Voice-over for the animated explainer *Inside the Black-Scholes formula* (media/m05-animation.mp4). Total running time 71 seconds. Narration recorded with a neural Australian English voice (Microsoft Edge TTS, en-AU-WilliamNeural); re-record with a human presenter by reading the lines below against the timings.

| Time | Scene | Narration |
|---|---|---|
| 0:00 | 1 | In nineteen seventy-three Black, Scholes and Merton gave the market a formula for an option's value. Fifty years on, it's still the common language of options. |
| 0:10 | 2 | The call is a stock leg minus a strike leg. For our reference option, fifty-four sixty minus fifty twenty-three gives four dollars thirty-six. |
| 0:19 | 3 | N(d1) is the call's delta, the hedge ratio. N(d2) is the risk-neutral chance of finishing in the money. |
| 0:27 | 4 | The model assumes constant volatility, no jumps and normally distributed returns. Real markets disagree. SPY had twenty-two days beyond four standard deviations, where the model expects almost none. |
| 0:41 | 5 | That's why traders use the formula backwards. Feed in the market price and solve for volatility. The model's flaws show up as patterns in implied volatility. |
| 0:52 | 6 | For options on futures, Black seventy-six swaps the stock for the futures price. For American options, use a tree or a fast approximation. |
| 1:02 | 7 | Build a pricer yourself in Excel or Python. When your number matches the platform's, the model stops being a black box. |

## Pronunciation notes

- Read tickers letter by letter: S-P-Y, S-P-X, V-I-X, Q-Q-Q.
- Read Greek letters as words: delta, gamma, theta, vega, rho. Read "IV" as "I-V" or "implied volatility".
- Read option prices as dollars and cents per share, e.g. "three dollars twenty" for 3.20.
