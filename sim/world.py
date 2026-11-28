"""Monthly world model: lever timelines -> gross margin in euros over 24 months. Owned by the engine lane.

Contract (sim/contract.py): baseline_levers(as_of) -> {lever: [24 values]}; simulate(levers, as_of) -> dict with
"gross_margin_by_month_eur", "gross_margin_2y_eur", "by_market_2y_eur" (+ "components_2y_eur", "brno_backlog_hours_end").

The objective is gross margin net of the spearhead spend and the Harbor Ridge growth rebate:
    sum over markets of (net revenue - cost of sales) - spearhead spend - growth rebate.
Month 0 is the first calendar month after the as-of date (Dec 2026 on the case date).

Every coefficient is computed from a CSV (cited in the comment) or is a named ASSUMPTION below, which the policy
lane may sweep (pass `params={...}` to simulate). Pure Python; the static part is cached per as-of date, so one
simulate() call costs well under 5 ms.
"""
from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim import data  # noqa: E402
from sim.contract import HORIZON_MONTHS, LEVERS  # noqa: E402
from sim.data import num, table  # noqa: E402
from sim.ledger import BRNO_US_HOURS_NEEDED, COMMISSION  # noqa: E402

# ---- ASSUMPTIONS (elicited, not in the data; sweep them) -------------------------------------------------------
ASSUMPTIONS: dict[str, float] = {
    # !!! UNGROUNDED ASSUMPTION (no data row) !!! Spearhead: annual incremental revenue (at constant list prices)
    # per euro of cumulative spend, once ramped. Searched for a grounding row: spearhead_budget.csv has only the uses,
    # spearhead_market_comparison.csv only market growth, headcount_monthly.csv the Singapore team (18 -> 27 people
    # Nov 2025 -> Nov 2026) but no cost per head, and no CSV records a past market entry's return. So it stays a
    # named guess, the same for both markets (the market difference then comes from the data: margin, duty,
    # commission, effort), and every ranking is printed with a REV_PER_EUR sweep 1..5 (check(), rev_sweep()).
    "SEA_REV_PER_EUR": 3.0,
    "US_REV_PER_EUR": 3.0,
    "RAMP_MONTHS": 9.0,      # months from a euro spent to its full revenue effect (linear ramp)
    "SPEND_MONTHS": 12.0,    # the spearhead budget is "2027" (company_profile.csv): spent evenly over 12 months
    "HR_EFFORT_ELASTICITY": 1.0,   # US volume scales with (hr_effort_index/100) ** this
    # Brno work in progress already done on open orders, by status (us_separator_orders_open.csv#status)
    "WIP_FINAL_ASSEMBLY": 0.9,
    "WIP_IN_ASSEMBLY": 0.5,
    # Southeast Asian buyers react to price like US buyers react to the surcharge (elasticity computed below from
    # the US pipeline). 1.0 = same elasticity; sweep it.
    "SEA_ELASTICITY_TRANSFER": 1.0,
}
REBATE_PCT = 3.0  # Harbor Ridge growth rebate (incentive_plan_2027.csv#Distributor rebate; harbor_ridge_monthly.csv
#                   2025-06: 32068 = 3% x quarter-on-prior-year growth at constant prices)
WEEKS_PER_MONTH = 52 / 12
EQUIP = ("Dosing pumps", "Process pumps", "Separators")
PUMPS = ("Dosing pumps", "Process pumps")


def _month_add(ym: str, k: int) -> str:
    y, m = int(ym[:4]), int(ym[5:7]) - 1 + k
    return f"{y + m // 12:04d}-{m % 12 + 1:02d}"


def _month_diff(a: str, b: str) -> int:
    return (int(a[:4]) - int(b[:4])) * 12 + int(a[5:7]) - int(b[5:7])


def _with_as_of(as_of, fn):
    prev = data.as_of()
    data.set_as_of(as_of)
    try:
        return fn()
    finally:
        data.set_as_of(prev)


def _surcharge_win_slope(today: str) -> dict:
    """OLS of deal won (0/1) on the US pump surcharge in force in the close month (us_pipeline_deals.csv joined with
    us_equipment_margin_monthly.csv#surcharge_pct). Customers pay list x (1 + surcharge) delivered duty paid, so the
    surcharge is the customer's price change: 0% -> 8% -> 12% over 2025 is a natural experiment. Pumps only
    (separators never carried a surcharge)."""
    sur = {r["month"]: num(r["surcharge_pct"]) for r in table("us_equipment_margin_monthly")
           if r["product_line"] == "Dosing pumps" and r["month"] <= today[:7]}
    xs, ys = [], []
    for r in table("us_pipeline_deals"):
        s = sur.get(r["closed_on"][:7])
        if r["product_line"] in PUMPS and s is not None and r["closed_on"] <= today:
            xs.append(s)
            ys.append(1.0 if r["outcome"] == "won" else 0.0)
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx if sxx else 0.0
    return {"slope_pp_per_pt": 100 * slope, "intercept_pct": 100 * (my - slope * mx), "n": n}


@lru_cache(maxsize=8)
def _static(as_of: str | None) -> dict:
    return _with_as_of(as_of, _build_static)


def _build_static() -> dict:
    today = data.today()
    start = _month_add(today[:7], 1)
    months = [_month_add(start, m) for m in range(HORIZON_MONTHS)]
    rm = [r for r in table("revenue_margin_monthly") if r["month"] <= today[:7]]
    hist_months = sorted({r["month"] for r in rm})[-12:]  # run-rate: the last 12 months (revenue_margin_monthly.csv)
    by_cal: dict[tuple, dict] = {}  # (market, line, calendar month "MM") -> {rev, cost}
    for r in rm:
        if r["month"] in hist_months:
            by_cal[(r["market"], r["product_line"], r["month"][5:])] = {
                "rev": num(r["net_revenue_eur"]), "cost": num(r["cost_of_sales_eur"])}
    # US equipment from the mechanics (us_equipment_margin_monthly.csv): constant-price list value and cogs ex duty
    ue = {(r["product_line"], r["month"]): r for r in table("us_equipment_margin_monthly") if r["month"] in hist_months}
    us_pump = {}
    for line in PUMPS:
        for ym in hist_months:
            r = ue[(line, ym)]
            us_pump[(line, ym[5:])] = {"list": num(r["list_value_eur"]) / (1 + num(r["surcharge_pct"]) / 100),
                                       "cogs": num(r["cost_of_goods_ex_duty_eur"])}
    sep_rows = [ue[("Separators", ym)] for ym in hist_months]
    sep_list_m = sum(num(r["list_value_eur"]) for r in sep_rows) / 12  # lumpy: use the monthly average
    sep_cogs_ratio = sum(num(r["cost_of_goods_ex_duty_eur"]) for r in sep_rows) / max(1.0, 12 * sep_list_m)
    # Open separator orders (us_separator_orders_open.csv); the November flash shipped 0 separators, so orders
    # planned for November ship in month 0 at the earliest.
    wip = {"in final assembly": "WIP_FINAL_ASSEMBLY", "in assembly": "WIP_IN_ASSEMBLY"}
    orders = []
    for r in table("us_separator_orders_open"):
        if r["order_date"] > today:
            continue
        # a blank or missing ship date (the backtest's as_of mask blanks it) counts as due now (month 0): the order
        # exists as of the date, and Brno works FIFO, so an order with no known plan is worked first. Skipping it
        # would drop a real open order's margin.
        ship = (r.get("planned_ship_date") or "").strip()
        due = max(0, _month_diff(ship[:7], start)) if ship else 0
        orders.append({"id": r["order_id"], "due": due, "list": num(r["order_value_eur_list"]),
                       "cogs": num(r["cost_of_goods_ex_duty_eur"]), "hours": num(r["assembly_hours_planned"]),
                       "wip_key": wip.get(r["status"]), "requested": r["price_protection_requested"] == "yes"})
    for rank, o in enumerate(sorted(orders, key=lambda o: (not o["requested"], o["due"]))):
        o["prot_rank"] = rank  # price protection goes to the requesting accounts first
    orders.sort(key=lambda o: o["due"])  # Brno works FIFO by planned ship date
    last_open_due = max((o["due"] for o in orders), default=-1)
    # Run-rate separators need BRNO_US_HOURS_NEEDED h/week (assumptions.csv#brno-hours: "two US separator lines need
    # 400 assembly hours a week"), so the hours per list euro follow from the run-rate.
    sep_hours_per_eur = BRNO_US_HOURS_NEEDED * WEEKS_PER_MONTH / sep_list_m if sep_list_m else 0.0
    # US service: contracts due per month and the renewal rate the run-rate already contains
    # (us_service_renewals_quarterly.csv, last 4 complete quarters).
    q = [r for r in table("us_service_renewals_quarterly") if r["status"] == "complete"][-4:]
    due_value_m = sum(num(r["annual_value_due_eur"]) for r in q) / (3 * len(q))
    ref_rate = 100 * sum(num(r["renewed_at_list_price"]) for r in q) / sum(num(r["contracts_due"]) for r in q)
    svc = [by_cal[("United States", "Lifecycle service", ym[5:])] for ym in hist_months]
    svc_gm_pct = sum(s["rev"] - s["cost"] for s in svc) / sum(s["rev"] for s in svc)
    # Harbor Ridge constant-price volume history for the rebate's prior-year comparison (harbor_ridge_monthly.csv)
    hr_hist = {r["month"]: num(r["volume_at_constant_prices_eur"]) for r in table("harbor_ridge_monthly")
               if r["month"] <= today[:7]}
    # SEA equipment run-rate and its blended margin; US constant-price base for the spearhead's volume share
    sea_rev_m = sum(by_cal[("Southeast Asia", l, ym[5:])]["rev"] for l in EQUIP for ym in hist_months) / 12
    us_list_m = sum(v["list"] for v in us_pump.values()) / 12 + sep_list_m
    slope = _surcharge_win_slope(today)
    # per horizon month (same calendar month a year earlier), pre-summed so simulate() stays fast
    cal = [ym[5:] for ym in months]

    def gm(mk, lines, c):
        return sum(by_cal[(mk, l, c)]["rev"] - by_cal[(mk, l, c)]["cost"] for l in lines)
    pm = {"nordics": [gm("Nordics", EQUIP + ("Lifecycle service",), c) for c in cal],
          "roe": [gm("Rest of Europe", EQUIP + ("Lifecycle service",), c) for c in cal],
          "pump_list": [sum(us_pump[(l, c)]["list"] for l in PUMPS) for c in cal],
          "pump_cogs": [sum(us_pump[(l, c)]["cogs"] for l in PUMPS) for c in cal],
          "us_svc_gm": [gm("United States", ("Lifecycle service",), c) for c in cal],
          "sea_rev": [sum(by_cal[("Southeast Asia", l, c)]["rev"] for l in EQUIP) for c in cal],
          "sea_cost": [sum(by_cal[("Southeast Asia", l, c)]["cost"] for l in EQUIP) for c in cal],
          "sea_svc_gm": [gm("Southeast Asia", ("Lifecycle service",), c) for c in cal]}
    # rebate quarters: (horizon month index of the quarter end, [3 quarter months], [3 prior-year months]), as keys
    rebate_q = [(m, [_month_add(months[m], -k) for k in range(3)], [_month_add(months[m], -k - 12) for k in range(3)])
                for m in range(HORIZON_MONTHS) if int(months[m][5:]) % 3 == 0]
    return {"pm": pm, "rebate_q": rebate_q,"today": today, "start": start, "months": months, "cal": [ym[5:] for ym in months], "by_cal": by_cal,
            "us_pump": us_pump, "sep_list_m": sep_list_m, "sep_cogs_ratio": sep_cogs_ratio, "orders": orders,
            "last_open_due": last_open_due, "sep_hours_per_eur": sep_hours_per_eur, "due_value_m": due_value_m,
            "ref_renewal_rate": ref_rate, "svc_gm_pct": svc_gm_pct, "hr_hist": hr_hist, "sea_rev_m": sea_rev_m,
            "us_list_m": us_list_m, "slope": slope, "base": _base_values(today, slope)}


def _base_values(today: str, slope: dict) -> dict[str, float]:
    """Today's value of every lever, from the ledger's sources."""
    from sim.ledger import brno_hours, service_renewals

    def tariff(group: str) -> float:
        rows = [r for r in table("tariff_schedule") if r["country"] == "United States" and r["product_group"].startswith(group)
                and (r["effective_from"] or "0000") <= today and (r["effective_to"] or "9999") >= today]
        return num(rows[-1]["tariff_pct"])

    pp = [r for r in table("price_position_monthly") if r["month"] <= today[:7]]
    last = pp[-1]["month"]
    us_pump_s = next(num(r["us_surcharge_pct"]) for r in pp if r["month"] == last and r["market"] == "United States"
                     and r["product_line"] == "Dosing pumps")
    us_sep_s = next(num(r["us_surcharge_pct"]) for r in pp if r["month"] == last and r["market"] == "United States"
                    and r["product_line"] == "Separators")
    sea_px = [num(r["price_vs_local_competitors"]) for r in pp if r["month"] == last and r["market"] == "Southeast Asia"]
    deals = [r for r in table("us_pipeline_deals") if r["closed_on"] <= today and r["closed_on"] >= _month_add(today[:7], -11)]
    win = 100 * sum(r["outcome"] == "won" for r in deals) / len(deals) if deals else slope["intercept_pct"]
    hours = brno_hours()["latest_hours_us"] or BRNO_US_HOURS_NEEDED  # no US hours recorded before Oct 2026
    return {
        "us_separator_surcharge_pct": us_sep_s,            # price_position_monthly.csv
        "us_pump_surcharge_pct": us_pump_s,                # price_position_monthly.csv (12 today)
        "us_price_protection_accounts": 0.0,               # none granted yet (4 requested: us_separator_orders_open.csv)
        "us_duty_process_pct": tariff("Process equipment"),  # tariff_schedule.csv
        "us_duty_pumps_pct": tariff("Dosing and process pumps"),  # tariff_schedule.csv
        "us_win_rate_pct": round(win, 1),                  # us_pipeline_deals.csv, deals closed in the last 12 months
        "us_volume_change_pct": 0.0,
        "us_service_renewal_rate_pct": service_renewals()["renewal_rate_pct"],  # us_service_renewals_quarterly.csv
        "hr_effort_index": 100.0,
        "brno_us_hours_week": hours,                       # brno_assembly_hours_weekly.csv (latest week)
        "sea_spend_eur_m": 0.0,
        "us_spend_eur_m": 0.0,
        "sea_volume_change_pct": 0.0,
        "sea_price_vs_local": round(sum(sea_px) / len(sea_px), 1) if sea_px else 100.0,  # price_position_monthly.csv
        "sales_effort_sea_index": 100.0,
    }


# Physical range of each lever's level (a value outside it is impossible, not just unlikely): rejected by the engine.
PHYSICAL: dict[str, tuple[float, float]] = {
    "us_separator_surcharge_pct": (0, 100), "us_pump_surcharge_pct": (0, 100), "us_price_protection_accounts": (0, 1e9),
    "us_duty_process_pct": (0, 100), "us_duty_pumps_pct": (0, 100), "us_win_rate_pct": (0, 100),
    "us_volume_change_pct": (-100, 1e9), "us_service_renewal_rate_pct": (0, 100), "hr_effort_index": (0, 1e9),
    "brno_us_hours_week": (0, 168e3), "sea_spend_eur_m": (0, 1e9), "us_spend_eur_m": (0, 1e9),
    "sea_volume_change_pct": (-100, 1e9), "sea_price_vs_local": (0, 1e9), "sales_effort_sea_index": (0, 1e9),
}
# !!! UNGROUNDED ASSUMPTION (no data row) !!! Largest move of the SEA sales-effort index (100 = normal) the engine
# accepts in total from all actors' reactions; nothing in the CSVs measures selling effort in SEA.
SALES_EFFORT_BOUND = 30.0


def _max_4q_change(series: list[float]) -> float:
    return max((abs(series[i] - series[i - 4]) for i in range(4, len(series))), default=0.0)


@lru_cache(maxsize=8)
def _bounds(as_of: str | None) -> dict:
    """_build_bounds, with every bound the data as of that date cannot support (too little history, a masked
    row in a backtest, a range that excludes today's value) replaced by the lever's physical range, and said so."""
    try:
        b = _with_as_of(as_of, lambda: _build_bounds(as_of))
    except (StopIteration, TypeError, ValueError, ZeroDivisionError):
        b = {}
    base = _static(as_of)["base"]
    out = {}
    for k in LEVERS:
        lo, hi, src = b.get(k, (None, None, ""))
        if lo is None or hi is None or not lo <= base[k] <= hi or hi <= lo:
            out[k] = (*PHYSICAL[k], "physical range (the data as of this date gives no bound)")
        else:
            out[k] = (lo, hi, src)
    return out


def _cq(ym: str) -> str:
    return f"{ym[:4]}Q{(int(ym[5:7]) - 1) // 3 + 1}"


def _build_bounds(as_of: str | None) -> dict:
    """{lever: (lo, hi, source)}: the level each lever may reach in total from all reactions in a play. Each bound is
    today's value plus or minus the largest move of that metric over four quarters in the case data (complete
    quarters only), intersected with the physical range. Company levers keep only their physical/budget range."""
    from collections import defaultdict
    today = data.today()
    base = _static(as_of)["base"]
    first_q, cur_q = _cq(min(r["closed_on"] for r in table("us_pipeline_deals"))[:7]), _cq(today[:7])
    w = defaultdict(lambda: [0, 0])
    for r in table("us_pipeline_deals"):
        k = _cq(r["closed_on"][:7])
        if r["closed_on"] <= today and first_q < k < cur_q:  # the first and the current quarter are partial
            w[k][0] += r["outcome"] == "won"
            w[k][1] += 1
    win_b = _max_4q_change([100 * a / b for _, (a, b) in sorted(w.items())])
    hr_q = [abs(num(r["quarter_volume_growth_yoy_pct"])) for r in table("harbor_ridge_monthly")
            if r["month"] <= today[:7] and r["quarter_volume_growth_yoy_pct"] not in ("", None)]
    vol_b = max(hr_q, default=0.0)
    ren = [100 * num(r["renewed_at_list_price"]) / num(r["contracts_due"]) for r in table("us_service_renewals_quarterly")
           if r["status"] == "complete"]
    ren_b = _max_4q_change(ren)
    sea = defaultdict(float)
    for r in table("revenue_margin_monthly"):
        k = _cq(r["month"])
        if r["market"] == "Southeast Asia" and r["product_line"] in EQUIP and r["month"] <= today[:7] and k < cur_q:
            sea[k] += num(r["net_revenue_eur"])
    ks = sorted(sea)[1:]  # the first quarter of the file is partial (December only)
    sea_b = max((abs(100 * (sea[ks[i]] / sea[ks[i - 4]] - 1)) for i in range(4, len(ks))), default=0.0)
    pv = defaultdict(dict)
    for r in table("price_position_monthly"):
        if r["month"] <= today[:7]:
            pv[(r["market"], r["product_line"])][r["month"]] = num(r["price_vs_local_competitors"])
    px_b = max((abs(v[m] - v[_month_add(m, -12)]) for v in pv.values() for m in v if _month_add(m, -12) in v), default=0.0)
    hours_hi = max((num(r["total_assembly_hours"]) for r in table("brno_assembly_hours_weekly") if r["week_start"] <= today),
                   default=BRNO_US_HOURS_NEEDED)
    duty_hi = max((num(r["tariff_pct"]) for r in table("tariff_schedule") if r["country"] == "United States"
                   and (r["effective_from"] or "0000") <= today), default=0.0)
    n_accounts = len({r["customer_id"] for r in table("us_separator_orders_open") if r["order_date"] <= today})
    budget = num(next((r["eur_m"] for r in table("spearhead_budget") if r["use"] == "Total"), "")) or 0.0

    def around(k, b, src):
        lo, hi = PHYSICAL[k]
        return (max(lo, base[k] - b), min(hi, base[k] + b), src)
    return {
        "us_win_rate_pct": around("us_win_rate_pct", win_b, f"us_pipeline_deals.csv: largest 4-quarter change of the "
                                                            f"quarterly win rate, {win_b:.1f} pp"),
        "us_volume_change_pct": around("us_volume_change_pct", vol_b, f"harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: "
                                                                      f"largest |quarter yoy|, {vol_b:.1f}%"),
        "hr_effort_index": around("hr_effort_index", vol_b, f"as US volume (hr_effort_index scales US volume 1:1): "
                                                            f"harbor_ridge_monthly.csv, {vol_b:.1f} points"),
        "us_service_renewal_rate_pct": around("us_service_renewal_rate_pct", ren_b, f"us_service_renewals_quarterly.csv: "
                                                                                    f"largest 4-quarter change, {ren_b:.1f} pp"),
        "sea_volume_change_pct": around("sea_volume_change_pct", sea_b, f"revenue_margin_monthly.csv: largest |yoy| of SEA "
                                                                        f"equipment revenue (complete quarters), {sea_b:.1f}%"),
        "sea_price_vs_local": around("sea_price_vs_local", px_b, f"price_position_monthly.csv: largest 12-month move of "
                                                                 f"price vs local in any market, {px_b:.1f} points"),
        "sales_effort_sea_index": around("sales_effort_sea_index", SALES_EFFORT_BOUND,
                                         "ASSUMPTION SALES_EFFORT_BOUND (no data row)"),
        "brno_us_hours_week": (0.0, hours_hi, f"brno_assembly_hours_weekly.csv: most total assembly hours in a week, {hours_hi:g}"),
        "us_duty_process_pct": (0.0, duty_hi, f"tariff_schedule.csv: highest US tariff so far, {duty_hi:g}%"),
        "us_duty_pumps_pct": (0.0, duty_hi, f"tariff_schedule.csv: highest US tariff so far, {duty_hi:g}%"),
        "us_price_protection_accounts": (0.0, float(n_accounts), f"us_separator_orders_open.csv: {n_accounts} accounts with open orders"),
        "sea_spend_eur_m": (0.0, budget, f"spearhead_budget.csv#Total, EUR {budget:g}M"),
        "us_spend_eur_m": (0.0, budget, f"spearhead_budget.csv#Total, EUR {budget:g}M"),
        "us_separator_surcharge_pct": (*PHYSICAL["us_separator_surcharge_pct"], "physical range"),
        "us_pump_surcharge_pct": (*PHYSICAL["us_pump_surcharge_pct"], "physical range"),
    }


def lever_bounds(as_of: str | None = None) -> dict[str, tuple[float, float, str]]:
    """{lever: (lo, hi, source)}: the defensible range of each lever's level (see _build_bounds). New in v2.2."""
    return _bounds(as_of)


def clamp_levers(levers: dict[str, list[float]], as_of: str | None = None) -> tuple[dict[str, list[float]], list[dict]]:
    """Levers clamped to lever_bounds(); returns (clamped, log) with one entry per lever that hit a bound."""
    b = lever_bounds(as_of)
    out, log = {}, []
    for k, v in levers.items():
        lo, hi, src = b.get(k, (-1e18, 1e18, ""))
        c = [min(hi, max(lo, x)) for x in v]
        if c != list(v):
            log.append({"lever": k, "raw_min": round(min(v), 4), "raw_max": round(max(v), 4), "bound": [round(lo, 4), round(hi, 4)],
                        "source": src, "months_capped": sum(1 for x, y in zip(v, c) if x != y)})
        out[k] = c
    return out, log


def rev_sweep(levers_by_name: dict[str, dict[str, list[float]]], as_of: str | None = None,
              values=(1, 2, 3, 4, 5)) -> dict[str, dict[float, float]]:
    """2-year gross margin of each lever set with SEA_REV_PER_EUR = US_REV_PER_EUR = v, for each v (the ungrounded
    spearhead constant): {name: {v: eur}}. A ranking that flips inside 1..5 rests on that guess."""
    return {n: {v: simulate(lv, as_of, params={"SEA_REV_PER_EUR": v, "US_REV_PER_EUR": v})["gross_margin_2y_eur"]
                for v in values} for n, lv in levers_by_name.items()}


def baseline_levers(as_of: str | None = None) -> dict[str, list[float]]:
    """Today's value of every lever, held flat for 24 months (the no-move world)."""
    base = _static(as_of)["base"]
    return {k: [float(base[k])] * HORIZON_MONTHS for k in LEVERS}


def apply_effects(levers: dict[str, list[float]], effects: list[dict]) -> dict[str, list[float]]:
    """New timelines with each effect's `change` added from its `start_month` on (contract lever_effects format)."""
    out = {k: list(v) for k, v in levers.items()}
    for e in effects:
        s = max(0, min(HORIZON_MONTHS - 1, int(e.get("start_month", 0))))
        v = out[e["lever"]]
        for m in range(s, HORIZON_MONTHS):
            v[m] += float(e["change"])
    return out


def _spend_schedule(total_m: list[float], pace_months: float) -> list[float]:
    """Monthly spend in EUR: the committed total (EUR M, may change over time) is spent at total/pace per month
    until it is used up."""
    out, cum = [], 0.0
    for v in total_m:
        tot = max(0.0, v) * 1e6
        s = max(0.0, min(tot / pace_months, tot - cum))
        out.append(s)
        cum += s
    return out


def _incremental(spend: list[float], rev_per_eur: float, ramp: float) -> list[float]:
    """Monthly incremental revenue from past spend, ramping linearly to full effect over `ramp` months."""
    out = []
    for t in range(len(spend)):
        out.append(sum(spend[m] * rev_per_eur / 12 * min(1.0, (t - m + 1) / ramp) for m in range(t + 1) if spend[m]))
    return out


def simulate(levers: dict[str, list[float]], as_of: str | None = None, params: dict | None = None) -> dict:
    st = _static(as_of)
    P = {**ASSUMPTIONS, **(params or {})}
    base = st["base"]
    L = {k: (levers.get(k) or [base[k]] * HORIZON_MONTHS) for k in LEVERS}
    H = HORIZON_MONTHS
    slope, wr0 = st["slope"]["slope_pp_per_pt"], max(1e-6, base["us_win_rate_pct"])
    sea_spend = _spend_schedule(L["sea_spend_eur_m"], P["SPEND_MONTHS"])
    us_spend = _spend_schedule(L["us_spend_eur_m"], P["SPEND_MONTHS"])
    sea_inc = _incremental(sea_spend, P["SEA_REV_PER_EUR"], P["RAMP_MONTHS"])
    us_inc = _incremental(us_spend, P["US_REV_PER_EUR"], P["RAMP_MONTHS"])
    # SEA price elasticity: the US surcharge slope as a relative volume change per 1% of price, at today's win rate
    sea_elast = P["SEA_ELASTICITY_TRANSFER"] * slope / wr0

    def us_mult(m: int, surcharge: float, base_surcharge: float) -> float:
        wr = max(0.0, L["us_win_rate_pct"][m] + slope * (surcharge - base_surcharge))
        hr = max(0.0, L["hr_effort_index"][m]) / 100
        # volume reactions scale the spearhead's extra volume too (same structure as SEA below)
        grow = (1 + L["us_volume_change_pct"][m] / 100) * (1 + us_inc[m] / st["us_list_m"])
        return max(0.0, grow) * (wr / wr0) * hr ** P["HR_EFFORT_ELASTICITY"]

    comp = {k: [0.0] * H for k in ("other_markets", "us_pumps", "us_separators", "us_service", "hr_rebate", "us_spend",
                                     "sea_equipment", "sea_service", "sea_spend")}
    by_market_m = {"Nordics": [0.0] * H, "Rest of Europe": [0.0] * H}
    us_const_vol = [0.0] * H  # constant-price list volume shipped (rebate base)
    # Brno queue: buckets of separator work, each {due, hours, list, cogs, requested}, shipped FIFO when hours allow
    queue = []
    for o in st["orders"]:
        done = P[o["wip_key"]] if o["wip_key"] else 0.0
        queue.append({"due": o["due"], "hours": o["hours"] * (1 - done), "list": o["list"], "cogs": o["cogs"],
                      "prot_rank": o["prot_rank"], "open": True})
    lapsed_annual = 0.0
    pm = st["pm"]
    head = 0  # first queue job not yet fully shipped
    for m in range(H):
        by_market_m["Nordics"][m], by_market_m["Rest of Europe"][m] = pm["nordics"][m], pm["roe"][m]
        comp["other_markets"][m] = pm["nordics"][m] + pm["roe"][m]
        # US pumps: Vireon invoices DDP at list x (1 + surcharge); commission and duty both on the invoiced value
        s_p, d_p = max(0.0, L["us_pump_surcharge_pct"][m]), max(0.0, L["us_duty_pumps_pct"][m])
        mult_p = us_mult(m, s_p, base["us_pump_surcharge_pct"])
        lst = pm["pump_list"][m] * mult_p
        inv = lst * (1 + s_p / 100)
        comp["us_pumps"][m] = inv * (1 - COMMISSION) - pm["pump_cogs"][m] * mult_p - inv * d_p / 100
        us_const_vol[m] += lst
        # US separators: new run-rate work after the open orders, then Brno ships FIFO within its hours
        s_s, d_s = max(0.0, L["us_separator_surcharge_pct"][m]), max(0.0, L["us_duty_process_pct"][m])
        if m > st["last_open_due"]:
            mult_s = us_mult(m, s_s, base["us_separator_surcharge_pct"])
            lst = st["sep_list_m"] * mult_s
            queue.append({"due": m, "hours": lst * st["sep_hours_per_eur"], "list": lst,
                          "cogs": lst * st["sep_cogs_ratio"], "prot_rank": None, "open": False})
        vol_s = max(0.0, 1 + L["us_volume_change_pct"][m] / 100)  # cancellations / pull-ins on open orders
        cap = max(0.0, L["brno_us_hours_week"][m]) * WEEKS_PER_MONTH
        protect = int(max(0.0, L["us_price_protection_accounts"][m]))
        for jb in queue[head:]:  # FIFO by due month; a job ships when its remaining hours are worked
            if jb["due"] > m:
                break
            if jb["list"] <= 0:
                head += 1
                continue
            frac = 1.0 if jb["hours"] <= cap else cap / jb["hours"]
            if frac <= 0:
                break
            lst, cogs = jb["list"] * frac, jb["cogs"] * frac
            if jb["open"]:
                lst, cogs = lst * vol_s, cogs * vol_s
            prot = jb["prot_rank"] is not None and jb["prot_rank"] < protect
            inv = lst * (1 + (0.0 if prot else s_s) / 100)
            comp["us_separators"][m] += inv * (1 - COMMISSION) - cogs - inv * d_s / 100
            us_const_vol[m] += lst
            cap -= jb["hours"] * frac
            jb["hours"] *= 1 - frac
            jb["list"] *= 1 - frac
            jb["cogs"] *= 1 - frac
            if frac < 1.0:
                break
        # US service: contracts due this month lapse or renew against the rate the run-rate already contains
        lapsed_annual += st["due_value_m"] * (st["ref_renewal_rate"] - L["us_service_renewal_rate_pct"][m]) / 100
        comp["us_service"][m] = pm["us_svc_gm"][m] - lapsed_annual / 12 * st["svc_gm_pct"]
        comp["us_spend"][m] = -us_spend[m]
        comp["sea_spend"][m] = -sea_spend[m]
        # SEA equipment: volume change, price vs local (elastic), spearhead volume scaled by sales effort
        p = max(0.0, L["sea_price_vs_local"][m]) / base["sea_price_vs_local"]
        effort = max(0.0, L["sales_effort_sea_index"][m]) / 100
        v = (1 + L["sea_volume_change_pct"][m] / 100) * (1 + sea_inc[m] * effort / st["sea_rev_m"])
        v = max(0.0, v * (1 + sea_elast * 100 * (p - 1)))
        comp["sea_equipment"][m] = pm["sea_rev"][m] * v * p - pm["sea_cost"][m] * v
        comp["sea_service"][m] = pm["sea_svc_gm"][m]
    # Harbor Ridge rebate: 3% of quarter-on-prior-year growth of constant-price volume, at quarter-end months
    vol = dict(st["hr_hist"])
    vol.update(zip(st["months"], us_const_vol))
    for m, qm, prior in st["rebate_q"]:
        if all(x in vol for x in qm) and all(x in vol for x in prior):
            g = sum(vol[x] for x in qm) - sum(vol[x] for x in prior)
            comp["hr_rebate"][m] = -REBATE_PCT / 100 * max(0.0, g)
    by_month = [sum(comp[k][m] for k in comp) for m in range(H)]
    us = [comp["us_pumps"][m] + comp["us_separators"][m] + comp["us_service"][m] + comp["hr_rebate"][m] + comp["us_spend"][m]
          for m in range(H)]
    sea = [comp["sea_equipment"][m] + comp["sea_service"][m] + comp["sea_spend"][m] for m in range(H)]
    return {"gross_margin_by_month_eur": by_month, "gross_margin_2y_eur": sum(by_month), "components_by_month_eur": comp,
            "by_market_2y_eur": {"Nordics": sum(by_market_m["Nordics"]), "Rest of Europe": sum(by_market_m["Rest of Europe"]),
                                 "United States": sum(us), "Southeast Asia": sum(sea)},
            "components_2y_eur": {k: sum(v) for k, v in comp.items()},
            "brno_backlog_hours_end": sum(jb["hours"] for jb in queue),
            # the monthly gross margin in the last horizon month, by market: what a plan is still earning when the
            # 24-month sum stops (post-horizon value without a terminal-value constant)
            "run_rate_month_23_eur": {"Nordics": by_market_m["Nordics"][H - 1], "Rest of Europe": by_market_m["Rest of Europe"][H - 1],
                                      "United States": us[H - 1], "Southeast Asia": sea[H - 1]},
            "run_rate_month_23_total_eur": by_month[H - 1]}


def check() -> int:
    """Unit checks of the world model: speed, the no-move baseline, and the sign of every lever."""
    import time
    base = baseline_levers()
    r0 = simulate(base)
    t0 = time.perf_counter()
    for _ in range(200):
        simulate(base)
    ms = (time.perf_counter() - t0) / 200 * 1000
    g0 = r0["gross_margin_2y_eur"]
    st = _static(None)
    print(f"baseline levers: {st['base']}")
    print(f"surcharge -> win rate: {st['slope']}")
    print(f"no-move 2y gross margin EUR {g0:,.0f}; by market { {k: round(v) for k, v in r0['by_market_2y_eur'].items()} }")
    print(f"components { {k: round(v) for k, v in r0['components_2y_eur'].items()} }; Brno backlog at end "
          f"{r0['brno_backlog_hours_end']:.0f} h; {ms:.2f} ms per simulate()")
    bad = []
    if ms >= 5:
        bad.append(f"simulate() takes {ms:.2f} ms >= 5")
    if abs(sum(r0["by_market_2y_eur"].values()) - g0) > 1:
        bad.append("by_market does not sum to the total")
    # ledger consistency: with ample Brno hours, the open orders' margin at 15% duty is the ledger's (18% case)
    from sim.ledger import separator_orders
    roomy = apply_effects(base, [{"lever": "brno_us_hours_week", "change": 1e5, "start_month": 0}])
    sep = sum(simulate(roomy)["components_by_month_eur"]["us_separators"][: st["last_open_due"] + 1])
    duty = st["base"]["us_duty_process_pct"]
    led = separator_orders(duty)["margin_eur"]
    print(f"open orders' margin, world vs ledger at {duty}% duty: EUR {sep:,.0f} vs {led:,.0f}")
    if abs(sep - led) > 1:
        bad.append("world and ledger disagree on the open separator orders")
    signs = {  # lever: (change, expected sign of the 2y effect)
        "us_duty_process_pct": (-10, +1), "us_duty_pumps_pct": (-10, +1), "us_win_rate_pct": (5, +1),
        "us_volume_change_pct": (-10, -1), "us_service_renewal_rate_pct": (-10, -1), "hr_effort_index": (-20, -1),
        "brno_us_hours_week": (100, +1), "sea_spend_eur_m": (6, 0), "us_spend_eur_m": (6, 0),
        "sea_volume_change_pct": (10, +1), "sea_price_vs_local": (-5, 0), "us_pump_surcharge_pct": (-12, 0),
        "sales_effort_sea_index": (-30, 0), "us_price_protection_accounts": (4, 0), "us_separator_surcharge_pct": (8, 0),
    }
    for lever, (chg, sign) in signs.items():
        d = simulate(apply_effects(base, [{"lever": lever, "change": chg, "start_month": 0}]))["gross_margin_2y_eur"] - g0
        print(f"  {lever} {chg:+}: EUR {d:+,.0f}")
        if sign and d * sign <= 0:
            bad.append(f"{lever} {chg:+} moved the margin the wrong way ({d:+,.0f})")
    # compounding: SEA effort only matters once there is spearhead spend; protection only once there is a surcharge
    sea = apply_effects(base, [{"lever": "sea_spend_eur_m", "change": 6, "start_month": 0}])
    r_sea = simulate(sea)
    g_sea = r_sea["gross_margin_2y_eur"]
    if abs(r_sea["components_2y_eur"]["sea_spend"] + 6e6) > 1:
        bad.append(f"a EUR 6M SEA budget should cost EUR 6M, got {r_sea['components_2y_eur']['sea_spend']:,.0f}")
    d_eff = simulate(apply_effects(sea, [{"lever": "sales_effort_sea_index", "change": -30, "start_month": 0}]))[
        "gross_margin_2y_eur"] - g_sea
    sur = apply_effects(base, [{"lever": "us_separator_surcharge_pct", "change": 8, "start_month": 0}])
    g_sur = simulate(sur)["gross_margin_2y_eur"]
    d_prot = simulate(apply_effects(sur, [{"lever": "us_price_protection_accounts", "change": 4, "start_month": 0}]))[
        "gross_margin_2y_eur"] - g_sur
    print(f"  with SEA spend, sales_effort_sea_index -30: EUR {d_eff:+,.0f}; with an 8% separator surcharge, "
          f"4 protected accounts: EUR {d_prot:+,.0f}")
    if d_eff >= 0:
        bad.append("lower SEA sales effort should cut the spearhead's return")
    if d_prot >= 0:
        bad.append("price protection under a surcharge should cost margin")
    # symmetry: a volume reaction scales the spearhead's extra volume in both markets (critic finding 4)
    for mk, sp, vl in (("SEA", "sea_spend_eur_m", "sea_volume_change_pct"), ("US", "us_spend_eur_m", "us_volume_change_pct")):
        with_sp = apply_effects(base, [{"lever": sp, "change": 6, "start_month": 0}])
        d_with = simulate(apply_effects(with_sp, [{"lever": vl, "change": -10, "start_month": 0}]))["gross_margin_2y_eur"] -             simulate(with_sp)["gross_margin_2y_eur"]
        d_without = simulate(apply_effects(base, [{"lever": vl, "change": -10, "start_month": 0}]))["gross_margin_2y_eur"] - g0
        print(f"  {mk} volume -10%: EUR {d_without:+,.0f} without spearhead, {d_with:+,.0f} with EUR 6M spent there")
        if not d_with < d_without:
            bad.append(f"{mk} volume reaction does not scale the spearhead's extra volume")
    # the ungrounded spearhead constant: the move's own 2-year effect for REV_PER_EUR 1..5, and SEA's break-even
    sw = rev_sweep({"sea-6M": sea, "us-6M": apply_effects(base, [{"lever": "us_spend_eur_m", "change": 6, "start_month": 0}])},
                   values=(0, 1, 2, 3, 4, 5))
    g_nm = {v: simulate(base, params={"SEA_REV_PER_EUR": v, "US_REV_PER_EUR": v})["gross_margin_2y_eur"] for v in (0, 1, 2, 3, 4, 5)}
    print("  REV_PER_EUR sweep (ASSUMPTION), the move's own 2y effect vs no move, EUR M:")
    for v in (0, 1, 2, 3, 4, 5):
        print(f"    {v}: SEA 6M {(sw['sea-6M'][v] - g_nm[v]) / 1e6:+.2f}   US 6M {(sw['us-6M'][v] - g_nm[v]) / 1e6:+.2f}")
    s0, s1 = sw["sea-6M"][2] - g_nm[2], sw["sea-6M"][3] - g_nm[3]
    print(f"    SEA break-even REV_PER_EUR ~ {2 + -s0 / (s1 - s0):.2f} (linear between 2 and 3)")
    for b in bad:
        print("FAIL " + b)
    print("ok" if not bad else "FAIL")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(check())
