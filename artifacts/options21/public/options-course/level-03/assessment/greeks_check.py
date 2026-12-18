"""Level 3 Greeks library (local). Black-Scholes-Merton with continuous dividend yield q.
Units: delta per $1; gamma per $1 per $1; theta, charm, colour, veta per calendar day (time passing);
vega per 1 vol point; rho and psi (dividend rho) per 1 percentage point; vanna = change in delta per 1 vol point;
volga = change in vega (per vol pt) per 1 vol pt; zomma = change in gamma per 1 vol pt; speed = change in gamma per $1;
ultima = change in volga per 1 vol pt. Every analytic formula is checked against finite differences in selftest()."""
import math
import numpy as np
from scipy.stats import norm

def d1d2(S, K, T, r, s, q=0.0):
    S = np.asarray(S, float); T = max(T, 1e-12)
    d1 = (np.log(S / K) + (r - q + 0.5 * s * s) * T) / (s * math.sqrt(T)); return d1, d1 - s * math.sqrt(T)

def price(S, K, T, r, s, kind="call", q=0.0):
    S = np.asarray(S, float)
    if T <= 0: return np.maximum(S - K, 0.0) if kind == "call" else np.maximum(K - S, 0.0)
    d1, d2 = d1d2(S, K, T, r, s, q); eq, er = math.exp(-q * T), math.exp(-r * T)
    if kind == "call": return S * eq * norm.cdf(d1) - K * er * norm.cdf(d2)
    return K * er * norm.cdf(-d2) - S * eq * norm.cdf(-d1)

def greeks(S, K, T, r, s, kind="call", q=0.0):
    S = np.asarray(S, float); T = max(T, 1e-12)
    d1, d2 = d1d2(S, K, T, r, s, q); sq = math.sqrt(T); eq, er = math.exp(-q * T), math.exp(-r * T); n1 = norm.pdf(d1)
    c = kind == "call"
    delta = eq * norm.cdf(d1) if c else -eq * norm.cdf(-d1)
    gamma = eq * n1 / (S * s * sq)
    vega_u = S * eq * n1 * sq                       # per 1.00 of vol
    theta_y = (-S * eq * n1 * s / (2 * sq) - r * K * er * norm.cdf(d2) + q * S * eq * norm.cdf(d1)) if c else (-S * eq * n1 * s / (2 * sq) + r * K * er * norm.cdf(-d2) - q * S * eq * norm.cdf(-d1))
    rho_u = K * T * er * norm.cdf(d2) if c else -K * T * er * norm.cdf(-d2)
    psi_u = -T * S * eq * norm.cdf(d1) if c else T * S * eq * norm.cdf(-d1)
    vanna_u = -eq * n1 * d2 / s
    volga_u = vega_u * d1 * d2 / s
    # charm: d(delta)/dt with t = calendar time passing (= -d/dT)
    core = eq * n1 * (2 * (r - q) * T - d2 * s * sq) / (2 * T * s * sq)
    charm_y = (q * eq * norm.cdf(d1) - core) if c else (-q * eq * norm.cdf(-d1) - core)

    speed = -gamma / S * (d1 / (s * sq) + 1)
    zomma_u = gamma * (d1 * d2 - 1) / s
    colour_y = eq * n1 / (2 * S * T * s * sq) * (2 * q * T + 1 + (2 * (r - q) * T - d2 * s * sq) / (s * sq) * d1)
    veta_y = S * eq * n1 * sq * (q + (r - q) * d1 / (s * sq) - (1 + d1 * d2) / (2 * T))
    ultima_u = -vega_u / (s * s) * (d1 * d2 * (1 - d1 * d2) + d1 * d1 + d2 * d2)
    return dict(price=price(S, K, T, r, s, kind, q), delta=delta, gamma=gamma, theta=theta_y / 365, vega=vega_u / 100, rho=rho_u / 100, psi=psi_u / 100,
                vanna=vanna_u / 100, volga=volga_u / 1e4, charm=charm_y / 365, veta=veta_y / 365 / 100, speed=speed, zomma=zomma_u / 100,
                colour=colour_y / 365, ultima=ultima_u / 1e6)

def fd(S, K, T, r, s, kind="call", q=0.0):
    """Finite-difference versions (central differences on price) in the same units."""
    P = lambda S_=S, T_=T, r_=r, s_=s, q_=q: float(price(S_, K, T_, r_, s_, kind, q_))
    h, dv, dt = 0.002 * S, 0.0001, 1 / 365
    G = lambda S_=S, T_=T, s_=s: float(greeks(S_, K, T_, r, s_, kind, q)["gamma"])
    V = lambda S_=S, T_=T, s_=s: float(greeks(S_, K, T_, r, s_, kind, q)["vega"])
    Dl = lambda S_=S, T_=T, s_=s: float(greeks(S_, K, T_, r, s_, kind, q)["delta"])
    Vo = lambda s_=s: float(greeks(S, K, T, r, s_, kind, q)["volga"])
    return dict(delta=(P(S_=S + h) - P(S_=S - h)) / (2 * h), gamma=(P(S_=S + h) - 2 * P() + P(S_=S - h)) / h ** 2,
                theta=(P(T_=T - dt / 2) - P(T_=T + dt / 2)), vega=(P(s_=s + dv) - P(s_=s - dv)) / (2 * dv) / 100,
                rho=(P(r_=r + 1e-4) - P(r_=r - 1e-4)) / 2e-4 / 100, psi=(P(q_=q + 1e-4) - P(q_=q - 1e-4)) / 2e-4 / 100,
                vanna=(Dl(s_=s + dv) - Dl(s_=s - dv)) / (2 * dv) / 100, volga=(V(s_=s + dv) - V(s_=s - dv)) / (2 * dv) / 100,
                charm=(Dl(T_=T - dt / 2) - Dl(T_=T + dt / 2)), veta=(V(T_=T - dt / 2) - V(T_=T + dt / 2)),
                speed=(G(S_=S + h / 10) - G(S_=S - h / 10)) / (h / 5), zomma=(G(s_=s + dv) - G(s_=s - dv)) / (2 * dv) / 100,
                colour=(G(T_=T - dt / 2) - G(T_=T + dt / 2)), ultima=(Vo(s_=s + dv) - Vo(s_=s - dv)) / (2 * dv) / 100)

def selftest():
    worst = 0
    for kind in ("call", "put"):
        for (S, K, T, r, s, q) in [(100, 100, 60/365, 0.04, 0.25, 0.0), (100, 110, 0.5, 0.04, 0.3, 0.015), (690, 650, 45/365, 0.042, 0.18, 0.012), (100, 90, 10/365, 0.04, 0.4, 0.0)]:
            a = greeks(S, K, T, r, s, kind, q); b = fd(S, K, T, r, s, kind, q)
            for k in b:
                av, bv = float(a[k]), b[k]; tol = 2e-3 * max(abs(av), abs(bv)) + 1e-7
                if k in ("theta", "charm", "veta", "colour"): tol = 0.02 * max(abs(av), abs(bv)) + 1e-6   # one-day central step
                assert abs(av - bv) <= tol, (kind, S, K, T, k, av, bv)
                worst = max(worst, abs(av - bv) / (abs(bv) + 1e-9))
    return worst

def position(legs, S, T_shift=0.0, dvol=0.0, r=0.04, q=0.0):
    """legs: list of dict(kind='call'|'put'|'stock', qty (contracts or shares), K, T (years), iv). Returns dollar Greeks and value, multiplier 100.
    Each leg's own iv is shifted by dvol (fixes the shared diagrams.position_pnl vol bug locally)."""
    out = dict(value=0.0, delta=0.0, gamma=0.0, theta=0.0, vega=0.0, rho=0.0, vanna=0.0, charm=0.0, volga=0.0)
    for L in legs:
        if L["kind"] == "stock":
            out["value"] += L["qty"] * S; out["delta"] += L["qty"]; continue
        T = max(L["T"] - T_shift, 0.0); m = 100 * L["qty"]
        if T <= 0:
            out["value"] += m * float(price(S, L["K"], 0, r, 0.2, L["kind"])); continue
        g = greeks(S, L["K"], T, r, L["iv"] + dvol, L["kind"], q)
        out["value"] += m * float(g["price"])
        for k in ("delta", "gamma", "theta", "vega", "rho", "vanna", "charm", "volga"): out[k] += m * float(g[k])
    return out

if __name__ == "__main__":
    print("worst relative FD error", selftest())
    for kind in ("call", "put"):
        g = greeks(100, 100, 60/365, 0.04, 0.25, kind); print(kind, {k: round(float(v), 5) for k, v in g.items()})
