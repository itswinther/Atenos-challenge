"""Loads the Vireon case CSVs. Every file name and column the simulation reads is named here, so a new case costs one edit."""
from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "data" / "vireon" / "csv"
CASE_DATE = "2026-11-23"  # "Today in the case" (data/vireon/csv/README.md)


_AS_OF: str | None = None  # None = the case date with every row (today's behaviour)


def set_as_of(date: str | None) -> None:
    """Hide everything not known on `date` (YYYY-MM-DD). None restores the full case. Backtests use this."""
    global _AS_OF
    _AS_OF = date


def as_of() -> str | None:
    return _AS_OF


def today() -> str:
    """The simulation's 'now': the as-of date, else the case date."""
    return _AS_OF or CASE_DATE


@lru_cache(maxsize=None)
def _raw(name: str) -> tuple[dict, ...]:
    path = CSV_DIR / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"{path} missing: the Vireon CSVs belong in data/vireon/csv/")
    with path.open(encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f))


# --- as-of masking (backtest lane) -------------------------------------------------------------------------------
# Known on `date` means: a dated row (event, reading, decision, deal, order, daily price) on or before `date`; a
# period (month, ISO week from week_start, quarter) that ended strictly before `date`. Columns that record a later
# status are blanked. Each date below is the row in the case data that first made the fact public.
_BRNO_DECIDED = "2026-09-01"         # decisions.csv#brno-assembly
_TARIFF_15_KNOWN = "2026-10-21"      # events_log.csv: US raises the tariff on EU process equipment 5% -> 15%
_PRICE_PROTECTION_KNOWN = "2026-10-22"  # events_log.csv: four of eleven open separator customers ask for protection
_FOLLOW_UPS_KNOWN = "2026-10-20"     # meetings.csv#leadership-weekly, where the follow-ups were assigned
_SPEARHEAD_KNOWN = "2026-11-16"      # events_log.csv: sales director proposes the spearhead (Nov 2026)
_INCENTIVE_KNOWN = "2026-12-01"      # incentive_plan_2027.csv: the 2027 plan is set in December 2026
# tariff_schedule.csv: effective_from -> the day it was announced (events_log.csv)
_TARIFF_ANNOUNCED = {"2025-05-01": "2025-04-09", "2025-09-01": "2025-08-20",
                     "2026-08-01": "2026-07-06", "2026-11-01": "2026-10-21"}
_MONTHLY = {"deals_closed_monthly", "harbor_ridge_monthly", "headcount_monthly", "price_position_monthly",
            "revenue_margin_monthly", "us_duty_rate_eu_dosing_pumps_monthly", "us_equipment_margin_monthly",
            "us_lost_deals_price_share_monthly"}
_BY_DAY = {"events_log": "date", "instrument_readings": "read_at", "us_tariffs_end_probability_daily": "date",
           "fx_usd_eur_ecb": "TIME_PERIOD"}
# people.csv owns_in_demo parts -> the decision that created them
_OWNS = {"Spearhead market proposal": "spearhead-southeast-asia",
         "Assumption that the US tariff stays below 10%": "hold-us-prices", "Hold US list prices": "hold-us-prices",
         "Assemble US separator orders in Brno": "brno-assembly", "assumption on Brno hours": "brno-assembly",
         "Renew US service contracts at list price": "renew-service-contracts"}


def _month_end(ym: str) -> str:
    import calendar
    y, m = int(ym[:4]), int(ym[5:7])
    return f"{ym[:7]}-{calendar.monthrange(y, m)[1]:02d}"


def _quarter_end(q: str) -> str:  # "2026-Q3" -> "2026-09-30"
    return _month_end(f"{q[:4]}-{int(q[-1]) * 3:02d}")


def _plus_days(d: str, n: int) -> str:
    from datetime import date as _d, timedelta
    return (_d.fromisoformat(d) + timedelta(days=n)).isoformat()


def _decision_known(decision_id: str, date: str) -> bool:
    for r in _raw("decisions"):
        if r["decision_id"] == decision_id:
            on = _SPEARHEAD_KNOWN if decision_id == "spearhead-southeast-asia" else r["decided_on"]
            return on <= date
    return False


def _blank(row: dict, cols: list[str]) -> dict:
    return {k: ("" if k in cols else v) for k, v in row.items()}


def _known_on(name: str, rows: tuple[dict, ...], date: str) -> tuple[dict, ...]:
    """Rows (and column values) known on `date`. On or after the case date the full case is returned unchanged.

    Every one of the 31 case files has a rule here; an unknown file raises, so a new file cannot leak silently."""
    if date >= CASE_DATE:
        return rows
    if name in _MONTHLY:
        return tuple(r for r in rows if _month_end(r["month"]) < date)
    if name in _BY_DAY:
        col = _BY_DAY[name]
        return tuple(r for r in rows if r[col][:10] <= date)
    if name == "brno_assembly_hours_weekly":
        return tuple(r for r in rows if _plus_days(r["week_start"], 6) < date)
    if name == "us_service_renewals_quarterly":
        return tuple(r for r in rows if _quarter_end(r["quarter"]) < date and (r["reading_date"] or "") <= date)
    if name == "decisions":
        return tuple({k: v for k, v in r.items() if k != "tripwire_status_2026_11_23"}
                     for r in rows if _decision_known(r["decision_id"], date))
    if name == "assumptions":
        return tuple(_blank(r, ["latest_status"])
                     for r in rows if _decision_known(r["decision_id"], date))
    if name == "instruments":
        dec = {a["assumption_id"]: a["decision_id"] for a in _raw("assumptions")}
        return tuple(r for r in rows if _decision_known(dec.get(r["assumption_id"], ""), date))
    if name == "meetings":
        return tuple(r for r in rows if r["starts_at"][:10] <= date)
    if name == "follow_ups":
        return tuple(_blank(r, ["status"]) for r in rows if _FOLLOW_UPS_KNOWN <= date)
    if name == "us_pipeline_deals":
        return tuple(r for r in rows if r["closed_on"] and r["closed_on"] <= date)
    if name == "us_service_contract_renewals":
        return tuple(r if r["anniversary_date"] <= date else
                     {**_blank(r, ["discount_requested", "lapse_reason"]), "outcome": "not yet due"}
                     for r in rows)
    if name == "us_separator_orders_open":
        cols = ["status", "planned_ship_date"]
        if date < _PRICE_PROTECTION_KNOWN:
            cols.append("price_protection_requested")
        if date < _TARIFF_15_KNOWN:
            cols += ["duty_at_15pct_eur", "margin_pct_at_15pct"]
        if date < _BRNO_DECIDED:
            cols.append("assembly_site")
        return tuple(_blank(r, cols) for r in rows if r["order_date"] <= date)
    if name == "incentive_plan_2027":
        return rows if _INCENTIVE_KNOWN <= date else ()
    if name in ("spearhead_budget", "spearhead_market_comparison"):
        return rows if _SPEARHEAD_KNOWN <= date else ()
    if name == "dosing_pump_market_annual":
        return tuple(r for r in rows if (_SPEARHEAD_KNOWN <= date if r["year"].endswith("E")
                                         else f"{r['year']}-12-31" < date))
    if name == "company_profile":
        known_from = {"Net revenue calendar 2025 (this dataset)": "2026-01-01",
                      "Net revenue Dec 2025-Nov 2026 (this dataset)": "2026-12-01",
                      "Employees end of Oct 2026 (this dataset)": "2026-11-01",
                      "Spearhead market budget 2027": _SPEARHEAD_KNOWN}
        out = []
        for r in rows:
            if known_from.get(r["item"], "") > date:
                continue
            if r["item"] == "Plants" and date < _BRNO_DECIDED:
                r = {**r, "value": "Engineering and final assembly in Tampere, Finland; a separator assembly plant in Brno, Czechia"}
            out.append(r)
        return tuple(out)
    if name == "sites":
        return tuple({**r, "role": "Assembly plant (separators)"} if r["site"] == "Brno" and date < _BRNO_DECIDED else r
                     for r in rows)
    if name == "people":
        out = []
        for r in rows:
            owns = [p for p in r["owns_in_demo"].split("; ") if p and _decision_known(_OWNS.get(p, ""), date)]
            role = r["role"].split(" (")[0] if date < _SPEARHEAD_KNOWN and "spearhead" in r["role"] else r["role"]
            out.append({**r, "owns_in_demo": "; ".join(owns), "role": role})
        return tuple(out)
    if name == "customers":
        return tuple(r for r in rows if not r["customer_since"] or r["customer_since"] <= date[:4])
    if name == "tariff_schedule":
        out = []
        for r in rows:
            if _TARIFF_ANNOUNCED.get(r["effective_from"], "") > date:
                continue
            nxt = _plus_days(r["effective_to"], 1) if r["effective_to"] else ""
            if nxt and _TARIFF_ANNOUNCED.get(nxt, "") > date:
                r = {**r, "effective_to": ""}
            out.append(r)
        return tuple(out)
    raise KeyError(f"_known_on has no as-of rule for {name}.csv: add one before backtesting with it")


@lru_cache(maxsize=None)
def _table_as_of(name: str, date: str | None) -> tuple[dict, ...]:
    rows = _raw(name)
    return rows if date is None else _known_on(name, rows, date)


def table(name: str) -> tuple[dict, ...]:
    """Rows of data/vireon/csv/<name>.csv as dicts, filtered to the as-of date when one is set."""
    return _table_as_of(name, _AS_OF)


def num(value: str) -> float | None:
    value = (value or "").strip()
    return float(value) if value else None


def cite(name: str, key: str = "") -> str:
    """A citation string an actor or report can carry: file and row key."""
    return f"{name}.csv" + (f"#{key}" if key else "")
