"""STUB WORLD for the policy lane's tests. NOT the engine lane's model (sim/world.py) and NOT a result.

Same signature as sim.world (sim/contract.py). Margins start from the case's October 2026 closed month
(revenue_margin_monthly.csv), but every response coefficient marked STUB below is a made-up placeholder chosen only so
the policy search has something non-trivial to optimise. Any euro figure computed with this module is plumbing, not a
claim about Vireon.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim.contract import HORIZON_MONTHS, LEVERS  # noqa: E402
from sim.data import num, table  # noqa: E402

STUB = True
COMMISSION = 0.23
BASE = {"us_separator_surcharge_pct": 0.0, "us_pump_surcharge_pct": 12.0, "us_price_protection_accounts": 0.0,
        "us_duty_process_pct": 15.0, "us_duty_pumps_pct": 15.0, "us_win_rate_pct": 45.3, "us_volume_change_pct": 0.0,
        "us_service_renewal_rate_pct": 84.2, "hr_effort_index": 100.0, "brno_us_hours_week": 376.0,
        "sea_spend_eur_m": 0.0, "us_spend_eur_m": 0.0, "sea_volume_change_pct": 0.0, "sea_price_vs_local": 100.0,
        "sales_effort_sea_index": 100.0}
# STUB response coefficients (placeholders, not data):
STUB_US_SPEND_VOL_PER_EURM = 4.0   # % US equipment volume per EUR M (horizon level), after a 12-month ramp
STUB_SEA_SPEND_VOL_PER_EURM = 6.0  # % SEA volume per EUR M (horizon level), after a 12-month ramp
STUB_SEA_PRICE_ELASTICITY = 1.5    # % SEA volume per point of price index below par


def _october() -> dict:
    rows = [r for r in table("revenue_margin_monthly") if r["month"] == "2026-10"]
    out = {}
    for r in rows:
        out[(r["market"], r["product_line"])] = {"nr": num(r["net_revenue_eur"]), "cos": num(r["cost_of_sales_eur"]),
                                                  "duty": num(r["of_which_import_duty_eur"]), "gm": num(r["gross_margin_eur"])}
    return out


_OCT = _october()
_ORD = table("us_separator_orders_open")
# share of open separator order value held by the accounts that asked for price protection (they keep list price)
PROTECTED_VALUE_SHARE_PER_ACCOUNT = sum(num(r["order_value_eur_list"]) for r in _ORD if r["price_protection_requested"] == "yes")     / sum(num(r["order_value_eur_list"]) for r in _ORD) / max(1, sum(r["price_protection_requested"] == "yes" for r in _ORD))


def baseline_levers(as_of: str | None = None) -> dict[str, list[float]]:
    return {k: [BASE[k]] * HORIZON_MONTHS for k in LEVERS}


def simulate(levers: dict[str, list[float]], as_of: str | None = None) -> dict:
    us_m, sea_m, svc_m = [], [], []
    # Spend ramps up over 12 months from the month a market's spend starts. (Red-team fix, Sat 15:50: a calendar ramp
    # paid deferred spend more per euro than early spend, and the policy search exploited it.)
    start = {k: next((m for m in range(HORIZON_MONTHS) if levers[k][m] > 0), HORIZON_MONTHS)
             for k in ("us_spend_eur_m", "sea_spend_eur_m")}
    for m in range(HORIZON_MONTHS):
        v = {k: levers[k][m] for k in LEVERS}
        ramp_us = min(1.0, max(0, m - start["us_spend_eur_m"] + 1) / 12)
        ramp_sea = min(1.0, max(0, m - start["sea_spend_eur_m"] + 1) / 12)
        vol_us = (1 + v["us_volume_change_pct"] / 100) * (v["us_win_rate_pct"] / BASE["us_win_rate_pct"]) * \
            (v["hr_effort_index"] / 100) * (1 + STUB_US_SPEND_VOL_PER_EURM * v["us_spend_eur_m"] * ramp_us / 100)
        us = 0.0
        for pl in ("Dosing pumps", "Process pumps", "Separators"):
            o = _OCT[("United States", pl)]
            sep = pl == "Separators"
            s, s0 = (v["us_separator_surcharge_pct"], 0.0) if sep else (v["us_pump_surcharge_pct"], 12.0)
            if sep and m < 6:  # the open orders ship in the first months; protected accounts pay list on them
                s *= 1 - min(1.0, PROTECTED_VALUE_SHARE_PER_ACCOUNT * v["us_price_protection_accounts"])
            duty, duty0 = (v["us_duty_process_pct"], 5.0) if sep else (v["us_duty_pumps_pct"], 15.0)  # Oct duty rates
            vol = vol_us * (min(1.0, v["brno_us_hours_week"] / 400) if sep else 1.0)
            nr = o["nr"] * vol * (1 + s / 100) / (1 + s0 / 100)
            cogs = (o["cos"] - o["duty"]) * vol
            d = o["duty"] * vol * (duty / duty0) * ((1 + s / 100) / (1 + s0 / 100))
            us += nr - cogs - d
        us_m.append(us)
        sea_vol = (1 + v["sea_volume_change_pct"] / 100) * (v["sales_effort_sea_index"] / 100) * \
            (1 + STUB_SEA_SPEND_VOL_PER_EURM * v["sea_spend_eur_m"] * ramp_sea / 100) * \
            (1 + STUB_SEA_PRICE_ELASTICITY * (100 - v["sea_price_vs_local"]) / 100)
        sea_m.append(sum(_OCT[("Southeast Asia", pl)]["gm"] for pl in ("Dosing pumps", "Process pumps", "Separators",
                                                                         "Lifecycle service")) * sea_vol)
        svc_m.append(_OCT[("United States", "Lifecycle service")]["gm"] * v["us_service_renewal_rate_pct"] /
                     BASE["us_service_renewal_rate_pct"])
    by_month = [a + b + c for a, b, c in zip(us_m, sea_m, svc_m)]
    return {"gross_margin_by_month_eur": by_month, "gross_margin_2y_eur": sum(by_month),
            "by_market_2y_eur": {"United States": sum(us_m) + sum(svc_m), "Southeast Asia": sum(sea_m)}, "stub": True}
