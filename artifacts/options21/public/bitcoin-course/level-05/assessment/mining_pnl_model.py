#!/usr/bin/env python3
"""Options21 Bitcoin Course — Level 5 Assessment Project 1
Mining P&L & Break-Even Hashprice Model (General Information Only · AFSL 247412)
"""
def run_model(
    fleet_ph=5.0, j_per_th=13.5, pue=1.08, power_usd_kwh=0.055,
    btc_price=95000.0, net_eh_0=750.0, subsidy=3.125, avg_fees=0.125,
    pool_fee=0.015, uptime=0.97, monthly_diff_growth=0.02, capex_per_th=24.0
):
    wall_kw = fleet_ph * j_per_th * pue
    monthly_power = wall_kw * 24 * 30 * uptime * power_usd_kwh
    monthly_depr = (fleet_ph * 1000 * capex_per_th) / 36.0
    print(f"Fleet: {fleet_ph} PH/s @ {j_per_th} J/TH (PUE {pue}) -> {wall_kw:.2f} kW wall")
    cum_ebit = 0.0
    for m in range(1, 13):
        net_eh = net_eh_0 * ((1 + monthly_diff_growth) ** (m - 1))
        hp_usd = (1.0 / (net_eh * 1000.0)) * 144.0 * (subsidy + avg_fees) * btc_price
        be_kwh = (hp_usd * (1 - pool_fee)) / (j_per_th * pue * 24.0)
        gross_rev = hp_usd * fleet_ph * 30.0 * uptime
        ebit = gross_rev * (1 - pool_fee) - monthly_power - monthly_depr
        cum_ebit += ebit
        print(f"M{m:02d} | Net {net_eh:6.1f} EH/s | HP ${hp_usd:5.2f}/PH/d | BE ${be_kwh:.4f}/kWh | EBIT ${ebit:8.2f}")
    print(f"12-Month Cumulative Net EBIT: ${cum_ebit:,.2f}")

if __name__ == "__main__":
    run_model()
