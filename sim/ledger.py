"""The world ledger: every number in the simulation is computed here from the case data, never by the LLM.

Actors propose moves; the ledger turns lever settings (duty, surcharge, Brno hours, ...) into metrics with a citation.
`python -I sim/ledger.py --check` recomputes the tariff brief's published numbers and exits 1 if they drift.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim.data import CASE_DATE, num, table  # noqa: E402

COMMISSION = 0.23  # Harbor Ridge commission on list value (company_profile.csv, "Harbor Ridge commercial model")
BRNO_US_HOURS_NEEDED = 400  # assumptions.csv#brno-hours


def separator_orders(duty_pct: float, surcharge_pct: float = 0.0, protected_get_no_surcharge: bool = True) -> dict:
    """Margin on the 11 open US separator orders (us_separator_orders_open.csv).

    Vireon invoices delivered duty paid at list price, so duty and the 23% commission both apply to the invoiced
    value. A surcharge raises the invoiced value; customers who asked for price protection keep list price when
    `protected_get_no_surcharge` is set.
    """
    rows = table("us_separator_orders_open")
    net = cogs = duty = listed = 0.0
    protected = 0
    for r in rows:
        lst = num(r["order_value_eur_list"])
        is_protected = r["price_protection_requested"] == "yes"
        protected += is_protected
        s = 0.0 if (is_protected and protected_get_no_surcharge) else surcharge_pct
        invoiced = lst * (1 + s / 100)
        listed += lst
        net += invoiced * (1 - COMMISSION)
        cogs += num(r["cost_of_goods_ex_duty_eur"])
        duty += invoiced * duty_pct / 100
    margin = net - cogs - duty
    return {
        "orders": len(rows),
        "list_value_eur": round(listed),
        "net_revenue_eur": round(net),
        "margin_eur": round(margin),
        "margin_pct": round(100 * margin / net, 1),
        "price_protection_requests": protected,
        "source": "us_separator_orders_open.csv",
    }


def brno_hours() -> dict:
    """Latest weekly Brno assembly hours for US orders against the 400-hour assumption."""
    rows = [r for r in table("brno_assembly_hours_weekly") if r["week_start"] <= CASE_DATE]
    last = rows[-4:]
    below = [r["week_start"] for r in last if num(r["assembly_hours_us_orders"]) < BRNO_US_HOURS_NEEDED]
    return {
        "latest_week": last[-1]["week_start"],
        "latest_hours_us": num(last[-1]["assembly_hours_us_orders"]),
        "last4_hours_us": [num(r["assembly_hours_us_orders"]) for r in last],
        "weeks_below_400_of_last4": len(below),
        "first_week_below_400": below[0] if below else None,
        "fitters_on_us_orders": num(last[-1]["fitters_on_us_orders"]),
        "source": "brno_assembly_hours_weekly.csv",
    }


def latest(name: str, col: str, date_col: str = "date") -> tuple[str, float]:
    rows = [r for r in table(name) if r[col].strip() and r[date_col] <= CASE_DATE]
    return rows[-1][date_col], num(rows[-1][col])


def service_renewals() -> dict:
    done = [r for r in table("us_service_renewals_quarterly") if r["status"] == "complete"]
    q = done[-1]
    return {"quarter": q["quarter"], "renewal_rate_pct": num(q["renewal_rate_pct"]),
            "lapsed_after_discount_request": int(q["lapsed_after_discount_request"]),
            "source": "us_service_renewals_quarterly.csv"}


def instrument_drift() -> list[dict]:
    """Instruments whose last recorded reading says one thing while the data file says another.

    Recomputes each indicator from its data file at the case date and compares it with the last entry in
    instrument_readings.csv. A tripwire that has fired in the data but not in the readings is a blind spot.
    """
    readings = {}
    for r in table("instrument_readings"):
        readings[r["instrument_id"]] = r  # file is in date order: last one wins
    b = brno_hours()
    out = []
    checks = {
        "brno-assembly-hours": (b["latest_hours_us"], b["latest_week"], b["latest_hours_us"] < BRNO_US_HOURS_NEEDED),
        "tariffs-end-probability": (*reversed(latest("us_tariffs_end_probability_daily", "probability_pct")), None),
    }
    for inst, (value, as_of, fired) in checks.items():
        rd = readings.get(inst)
        out.append({"instrument_id": inst, "recorded_value": num(rd["value"]) if rd else None,
                    "recorded_at": rd["read_at"] if rd else None, "recorded_outcome": rd["outcome"] if rd else None,
                    "data_value": value, "data_as_of": as_of, "tripwire_fired_in_data": fired})
    return out


def baseline_state() -> dict:
    """The world on the case date, every value with its source file."""
    pdate, prob = latest("us_tariffs_end_probability_daily", "probability_pct")
    _, lost = latest("us_lost_deals_price_share_monthly", "price_share_pct", "month")
    return {
        "case_date": CASE_DATE,
        "us_separators_at_5pct": separator_orders(5),
        "us_separators_at_15pct": separator_orders(15),
        "brno": brno_hours(),
        "service_renewals": service_renewals(),
        "tariffs_end_probability_pct": {"value": prob, "as_of": pdate, "source": "us_tariffs_end_probability_daily.csv"},
        "lost_on_price_share_pct_monthly": {"value": lost, "source": "us_lost_deals_price_share_monthly.csv"},
        "instrument_drift": instrument_drift(),
    }


def check() -> int:
    """Recompute the tariff brief's published numbers (Vireon-case-background, 'US tariff brief')."""
    at5, at15 = separator_orders(5), separator_orders(15)
    expect = [
        ("11 open US separator orders", at5["orders"], 11),
        ("worth EUR 6.2M", round(at5["list_value_eur"] / 1e6, 1), 6.2),
        ("margin 31% at 5% duty", round(at5["margin_pct"]), 31),
        ("margin 18% at 15% duty", round(at15["margin_pct"]), 18),
        ("4 of 11 ask for price protection", at5["price_protection_requests"], 4),
    ]
    bad = [(n, got, want) for n, got, want in expect if got != want]
    for n, got, want in expect:
        print(("ok   " if got == want else "FAIL ") + f"{n}: got {got}, expected {want}")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    print(json.dumps(baseline_state(), indent=2))
