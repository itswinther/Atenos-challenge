"""The data room: case rows and computed summaries as citable facts, plus BM25 retrieval for actor briefs.

A fact is {"id": "<file>.csv#<key>", "text": "..."}. Actors only ever see facts retrieved here, so every line
of an actor's brief, and every claim it makes, can be traced back to a row. The case README is NOT indexed
(it describes the demo's scripted future).
"""
from __future__ import annotations

import math
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim.data import as_of, num, table  # noqa: E402
from sim import visibility  # noqa: E402

# Small tables: one fact per row, all columns except these.
ROW_TABLES = {
    "events_log": ("date", ["source", "date_precision"]),
    "decisions": ("decision_id", ["source"]),
    "assumptions": ("assumption_id", ["source"]),
    "instruments": ("instrument_id", ["source", "data_file"]),
    "instrument_readings": ("instrument_id", ["source"]),
    "incentive_plan_2027": ("component", ["source"]),
    "spearhead_budget": ("use", ["source"]),
    "spearhead_market_comparison": ("attribute", ["source"]),
    "tariff_schedule": ("country", ["source"]),
    "company_profile": ("item", ["source"]),
    "sites": ("country", []),
    "meetings": ("meeting_id", ["source", "agenda", "materials"]),
    "follow_ups": ("follow_up_id", ["source"]),
    "people": ("person_id", ["source", "email"]),
    "dosing_pump_market_annual": ("year", ["source"]),
    "us_separator_orders_open": ("order_id", ["source", "customer_id"]),
}

STOP = set("the a an of to and or in on for at by with from is are was be as that this it its which who what when "
           "into than then over under per not no".split())


def _tokens(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9%]+", text.lower()) if t not in STOP and len(t) > 1]


def _row_text(row: dict, drop: list[str]) -> str:
    return "; ".join(f"{k}: {v}" for k, v in row.items() if k not in drop and v not in ("", None))


def _summaries() -> list[dict]:
    """Deterministic summaries of the big monthly and weekly tables (the ledger's view, citable)."""
    out = []
    brno = [r for r in table("brno_assembly_hours_weekly") if r["week_start"] >= "2026-09-01"]
    out.append({"id": "brno_assembly_hours_weekly.csv#since-2026-09",
                "text": "Brno assembly hours for US orders by week: " + ", ".join(
                    f"{r['week_start']} {r['assembly_hours_us_orders']} h ({r['fitters_on_us_orders']} fitters)" for r in brno)
                        + ". The Brno assumption needs 400 hours a week."})
    ren = table("us_service_renewals_quarterly")
    out.append({"id": "us_service_renewals_quarterly.csv#all",
                "text": "US lifecycle service renewals at list price by quarter: " + ", ".join(
                    f"{r['quarter']} {r['renewed_at_list_price']}/{r['contracts_due']} ({r['renewal_rate_pct'] or 'open'}%)"
                    for r in ren)})
    lapsed = [r for r in table("us_service_contract_renewals") if r["outcome"] == "lapsed"]
    for r in lapsed:
        out.append({"id": f"us_service_contract_renewals.csv#{r['contract_id']}-{r['quarter']}",
                    "text": f"US service contract {r['contract_id']} of {r['customer_name']} (EUR {r['annual_value_eur']} a year) "
                            f"lapsed in {r['quarter']}; discount requested: {r['discount_requested']}; reason: {r['lapse_reason']}"})
    lost = table("us_lost_deals_price_share_monthly")[-8:]
    out.append({"id": "us_lost_deals_price_share_monthly.csv#last8",
                "text": "Share of lost US deals lost on price, by month: " + ", ".join(
                    f"{r['month']} {r['price_share_pct']}% of {r['lost_deals']} ({r['period_status']})" for r in lost)
                        + f". Trailing 12 months to {lost[-2]['month']}: {lost[-2]['trailing_12m_price_share_pct']}%."})
    deals = table("us_pipeline_deals")
    by_comp = Counter(r["competitor"] for r in deals if r["outcome"] == "lost" and r["competitor"])
    by_reason = Counter(r["loss_reason"] for r in deals if r["outcome"] == "lost")
    won = sum(r["outcome"] == "won" for r in deals)
    out.append({"id": "us_pipeline_deals.csv#summary",
                "text": f"Joint US pipeline with Harbor Ridge, {deals[0]['closed_on']} to {deals[-1]['closed_on']}: "
                        f"{won} won, {len(deals) - won} lost. Losses by competitor: "
                        + ", ".join(f"{k} {v}" for k, v in by_comp.most_common())
                        + ". Losses by reason: " + ", ".join(f"{k} {v}" for k, v in by_reason.most_common())})
    hr = table("harbor_ridge_monthly")[-6:]
    out.append({"id": "harbor_ridge_monthly.csv#last6",
                "text": "Harbor Ridge US channel by month: " + ", ".join(
                    f"{r['month']} volume growth {r['volume_growth_yoy_pct']}% yoy, rebate EUR {r['quarterly_growth_rebate_eur'] or 0}, "
                    f"commission EUR {r['distributor_commission_eur']}" for r in hr)})
    hc = defaultdict(list)
    for r in table("headcount_monthly"):
        if r["month"] >= "2026-06":
            hc[(r["country"], r["site"])].append(r)
    for (country, site), rows in hc.items():
        notes = sorted({r["note"] for r in rows if r["note"]})
        out.append({"id": f"headcount_monthly.csv#{site}",
                    "text": f"Headcount {site} ({country}, {rows[-1]['site_role']}): "
                            + ", ".join(f"{r['month']} {r['headcount_end_of_month']} (hires {r['hires']}, leavers {r['leavers']})" for r in rows)
                            + (f". Notes: {'; '.join(notes)}" if notes else "")})
    pp = [r for r in table("price_position_monthly") if r["month"] == table("price_position_monthly")[-1]["month"]]
    out.append({"id": "price_position_monthly.csv#latest",
                "text": "Price position, latest month (100 = par with local competitors): " + ", ".join(
                    f"{r['market']} {r['product_line']} {r['price_vs_local_competitors']} (surcharge {r['us_surcharge_pct'] or 0}%)" for r in pp)})
    rev = defaultdict(float)
    for r in table("revenue_margin_monthly"):
        if r["month"] >= "2025-12":
            rev[r["market"]] += num(r["net_revenue_eur"]) or 0
    out.append({"id": "revenue_margin_monthly.csv#dec25-nov26",
                "text": "Net revenue Dec 2025 to Nov 2026 by market: " + ", ".join(
                    f"{k} EUR {v / 1e6:.1f}M" for k, v in sorted(rev.items(), key=lambda kv: -kv[1]))})
    tp = table("us_tariffs_end_probability_daily")
    monthly = {r["date"][:7]: r for r in tp}
    out.append({"id": "us_tariffs_end_probability_daily.csv#monthly",
                "text": "Prediction market, probability that US tariffs on EU goods end within 12 months (month-end): "
                        + ", ".join(f"{m} {r['probability_pct']}%" for m, r in list(monthly.items())[-8:])})
    return out


def facts() -> tuple[dict, ...]:
    """Every fact known at the current as-of date (sim.data.set_as_of)."""
    return _facts(as_of())


@lru_cache(maxsize=None)
def _facts(_date: str | None) -> tuple[dict, ...]:
    out = []
    for name, (key, drop) in ROW_TABLES.items():
        for i, row in enumerate(table(name)):
            out.append({"id": f"{name}.csv#{row.get(key) or i}" + (f"-{i}" if name in ("events_log", "instrument_readings", "tariff_schedule", "dosing_pump_market_annual") else ""),
                        "text": _row_text(row, drop)})
    out.extend(_summaries())
    return tuple(out)


def _index():
    return _index_for(as_of())


@lru_cache(maxsize=None)
def _index_for(_date: str | None):
    docs = [_tokens(f["id"] + " " + f["text"]) for f in facts()]
    df = Counter(t for d in docs for t in set(d))
    avg = sum(map(len, docs)) / len(docs)
    return docs, df, avg


def search(query: str, k: int = 12, actor_id: str | None = None, view: str = "god") -> list[dict]:
    """BM25 (k1=1.2, b=0.75) over the facts `actor_id` may see in `view` (sim/visibility.py; "god" = all)."""
    docs, df, avg = _index()
    n = len(docs)
    q = _tokens(query)
    scores = []
    for i, d in enumerate(docs):
        tf = Counter(d)
        s = 0.0
        for t in q:
            if t in tf:
                idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                s += idf * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * len(d) / avg))
        scores.append((s, i))
    allowed = [(sc, i) for sc, i in scores if sc > 0 and visibility.visible(facts()[i], actor_id, view)]
    return [facts()[i] for sc, i in sorted(allowed, reverse=True)[:k]]


def by_id(fid: str) -> dict | None:
    return next((f for f in facts() if f["id"] == fid), None)


if __name__ == "__main__":
    print(len(facts()), "facts")
    for f in search(" ".join(sys.argv[1:]) or "Harbor Ridge rebate commission"):
        print(f["id"], "|", f["text"][:140])
