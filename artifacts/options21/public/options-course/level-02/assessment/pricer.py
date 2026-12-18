"""Reference option pricer: Black-Scholes-Merton with dividend yield and a CRR binomial tree. Standard library only.
Usage: python pricer.py 100 100 365 5 0 20"""
import math, sys
def N(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def bsm(S, K, T, r, q, v):
    d1 = (math.log(S / K) + (r - q + v * v / 2) * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    c = S * math.exp(-q * T) * N(d1) - K * math.exp(-r * T) * N(d2); p = K * math.exp(-r * T) * N(-d2) - S * math.exp(-q * T) * N(-d1)
    return d1, d2, c, p
def crr(S, K, T, r, q, v, n=500, kind="put", american=True):
    dt = T / n; u = math.exp(v * math.sqrt(dt)); d = 1 / u; p = (math.exp((r - q) * dt) - d) / (u - d); df = math.exp(-r * dt)
    pay = (lambda s: max(s - K, 0)) if kind == "call" else (lambda s: max(K - s, 0))
    V = [pay(S * u ** (n - j) * d ** j) for j in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(i + 1):
            h = df * (p * V[j] + (1 - p) * V[j + 1]); V[j] = max(h, pay(S * u ** (i - j) * d ** j)) if american else h
    return V[0]
if __name__ == "__main__":
    S, K, D, r, q, v = map(float, sys.argv[1:7]) if len(sys.argv) > 6 else (100, 100, 365, 5, 0, 20)
    T, r, q, v = D / 365, r / 100, q / 100, v / 100
    d1, d2, c, p = bsm(S, K, T, r, q, v)
    print("d1 %.4f  d2 %.4f  call %.4f  put %.4f  American put (CRR 500) %.4f" % (d1, d2, c, p, crr(S, K, T, r, q, v)))
