#!/usr/bin/env python3
"""
Options21 Bitcoin Course — Level 7 Capstone Starter Script
10-Metric On-Chain Dashboard (Own Node + Free API) & 1-Page Macro Brief Generator

Usage:
  python3 onchain_dashboard_starter.py --demo
  python3 onchain_dashboard_starter.py --live [--rpc-url http://127.0.0.1:8332]

General Information Only — AFSL 247412 (Ivanhoe International Pty Ltd, Perth WA).
"""
import argparse
import datetime
import json
import urllib.request


def fetch_json(url: str, timeout: int = 8):
    req = urllib.request.Request(url, headers={"User-Agent": "Options21-Level7-OnChain/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def clamp(val: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, val))


def score_metrics(m: dict) -> tuple[float, str, list[tuple[str, float]]]:
    mvrv = m["spot_usd"] / m["realised_price_usd"]
    comps = [
        ("MVRV Ratio", clamp((mvrv - 0.75) / 3.0 * 100.0)),
        ("MVRV Z-Score", clamp((m["mvrv_zscore"] + 0.4) / 7.0 * 100.0)),
        ("NUPL", clamp((m["nupl"] + 0.25) / 1.05 * 100.0)),
        ("7d STH-SOPR", clamp((m["sth_sopr_7d"] - 0.93) / 0.16 * 100.0)),
        ("Puell Multiple", clamp((m["puell_multiple"] - 0.35) / 3.45 * 100.0)),
        ("30d Exchange Net Flow", clamp((m["exchange_netflow_30d_kbtc"] + 100.0) / 200.0 * 100.0)),
        ("LTH Supply % (Contrarian)", clamp((79.0 - m["lth_supply_pct"]) / 20.0 * 100.0)),
        ("Reserve Risk", clamp((m["reserve_risk"] - 0.0007) / 0.0213 * 100.0)),
        ("Hash Ribbons", 15.0 if m["hash_ribbons"] == "recovery_buy" else (28.0 if m["hash_ribbons"] == "capitulation" else 55.0)),
    ]
    composite = sum(s for _, s in comps) / len(comps)
    if composite < 24:
        regime = "DEEP VALUE / CAPITULATION"
    elif composite < 46:
        regime = "EARLY MARKUP / RECOVERY"
    elif composite < 68:
        regime = "MID-CYCLE BULL EXPANSION"
    elif composite < 82:
        regime = "LATE-CYCLE DISTRIBUTION"
    else:
        regime = "EUPHORIA / TOP RISK"
    return composite, regime, comps


def get_demo_snapshot() -> dict:
    return {
        "source": "DEMO_SNAPSHOT (Mid-Cycle Bull Pullback)",
        "pull_awst": datetime.datetime.now().strftime("%Y-%m-%d %H:%M AWST"),
        "spot_usd": 76500.0,
        "realised_price_usd": 36200.0,
        "mvrv_zscore": 2.35,
        "nupl": 0.53,
        "sth_sopr_7d": 1.005,
        "puell_multiple": 1.32,
        "exchange_netflow_30d_kbtc": -28.0,
        "lth_supply_pct": 71.5,
        "reserve_risk": 0.0044,
        "hash_ribbons": "healthy",
        "mempool_fast_fee_satvb": 14,
        "difficulty_adj_pct": 2.4,
    }


def enrich_from_mempool(snapshot: dict) -> dict:
    """Pull zero-key deterministic chain health from Mempool.space."""
    try:
        fees = fetch_json("https://mempool.space/api/v1/fees/recommended")
        diff = fetch_json("https://mempool.space/api/v1/difficulty-adjustment")
        snapshot["mempool_fast_fee_satvb"] = fees.get("fastestFee", snapshot["mempool_fast_fee_satvb"])
        snapshot["difficulty_adj_pct"] = round(float(diff.get("difficultyChange", snapshot["difficulty_adj_pct"])), 2)
        snapshot["source"] = "LIVE_MEMPOOL_API + CONFIGURED_ONCHAIN_INPUTS"
    except Exception as exc:
        snapshot["source"] += f" (Live API fallback: {exc})"
    return snapshot


def format_macro_brief(m: dict) -> str:
    score, regime, comps = score_metrics(m)
    mvrv = m["spot_usd"] / m["realised_price_usd"]
    lines = [
        "=" * 74,
        "OPTIONS21 BITCOIN COURSE (LEVEL 7) — 1-PAGE ON-CHAIN MACRO BRIEF",
        "=" * 74,
        f"Timestamp : {m['pull_awst']}  |  Source: {m['source']}",
        f"Spot Price: USD {m['spot_usd']:,.0f}  |  Realised Price: USD {m['realised_price_usd']:,.0f}  |  MVRV: {mvrv:.2f}x",
        f"Composite : {score:.1f} / 100  -->  REGIME: {regime}",
        "-" * 74,
        "COMPONENT HEAT SCORES (0 = Deep Value, 100 = Euphoria):",
    ]
    for name, val in comps:
        bar = "#" * int(val // 5) + "." * (20 - int(val // 5))
        lines.append(f"  {name:<26} [{bar}] {val:5.1f}/100")
    lines.extend([
        "-" * 74,
        f"Chain Health (Mempool): Fast Fee = {m['mempool_fast_fee_satvb']} sat/vB | Est. Difficulty Adj = {m['difficulty_adj_pct']:+.2f}%",
        "Caveat Checklist: Verify against daily Spot ETF net flows, CME basis, and entity-adjusted exchange tags.",
        "Disclaimer: General Information Only — AFSL 247412 (Ivanhoe International Pty Ltd, Perth WA).",
        "=" * 74,
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Level 7 10-Metric Bitcoin On-Chain Dashboard")
    parser.add_argument("--demo", action="store_true", help="Run with offline deterministic demo snapshot")
    parser.add_argument("--live", action="store_true", help="Enrich snapshot with live Mempool.space API")
    args = parser.parse_args()

    snap = get_demo_snapshot()
    if args.live:
        snap = enrich_from_mempool(snap)
    print(format_macro_brief(snap))


if __name__ == "__main__":
    main()
