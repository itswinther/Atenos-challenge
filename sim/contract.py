"""The contract between lanes. Owned by MAIN (the orchestrator); lanes read it, never edit it. Ask MAIN to change it.

1. Levers: the typed variables an actor's reaction may move. The world model (sim/world.py) turns a timeline of
   lever values into euros. Baselines are read from the ledger at the as-of date; values here are only the units.
2. lever_effects: what an actor (or the company) emits alongside its free-text reaction.
3. Transcript fields each lane may rely on.
4. Visibility views and run-id prefixes.
"""
from __future__ import annotations

HORIZON_MONTHS = 24  # Dec 2026 .. Nov 2028 from the case date; months counted from the as-of date

# lever id -> (unit, who moves it, meaning)
LEVERS: dict[str, tuple[str, str, str]] = {
    "us_separator_surcharge_pct": ("pct of list", "company", "surcharge on US separator list prices"),
    "us_pump_surcharge_pct": ("pct of list", "company", "surcharge on the US pump price list (12 today)"),
    "us_price_protection_accounts": ("count", "company", "US accounts given price protection (list price kept)"),
    "us_duty_process_pct": ("pct", "trade_policy", "US duty on EU process equipment (separators)"),
    "us_duty_pumps_pct": ("pct", "trade_policy", "US duty on EU dosing/process pumps"),
    "us_win_rate_pct": ("pct", "customers/competitors", "share of closed US deals won"),
    "us_volume_change_pct": ("pct vs baseline", "customers/competitors/distributor", "US equipment volume vs the no-move baseline"),
    "us_service_renewal_rate_pct": ("pct", "customers", "US lifecycle service contracts renewed at list"),
    "hr_effort_index": ("index, 100 = today", "harbor_ridge", "Harbor Ridge's selling effort on Vireon products"),
    "brno_us_hours_week": ("hours/week", "operations", "Brno assembly hours for US orders"),
    "sea_spend_eur_m": ("EUR M over the horizon", "company", "spearhead budget spent in Southeast Asia"),
    "us_spend_eur_m": ("EUR M over the horizon", "company", "spearhead budget spent in the US"),
    "sea_volume_change_pct": ("pct vs baseline", "customers/competitors/sales_org", "SEA volume vs the no-move baseline"),
    "sea_price_vs_local": ("index, 100 = par", "sea_competitor", "Vireon price vs local competitors in SEA"),
    "sales_effort_sea_index": ("index, 100 = normal", "sales_org", "selling effort the sales org puts behind SEA"),
}

# One lever effect, as emitted in an actor's JSON (key "lever_effects": [ ... ]):
LEVER_EFFECT_EXAMPLE = {
    "lever": "hr_effort_index",   # must be a key of LEVERS; others are dropped and counted as invalid
    "change": -20.0,              # signed, in the lever's unit, relative to its value before this round
    "start_month": 3,             # months after the as-of date when it bites (0..HORIZON_MONTHS-1)
    "confidence": "medium",       # low | medium | high
    "cites": ["incentive_plan_2027.csv#Distributor rebate"],
}

# Transcript fields (written by sim/engine.py, owned by the engine lane):
#   t["run_id"], t["move_id"], t["move"], t["seed"], t["model"], t["control_model"], t["as_of"], t["view"]
#   t["rounds"][i]["reactions"][j]["lever_effects"]   validated list (invalid ones in "lever_effects_invalid")
#   t["rounds"][i]["world"] = {"levers": {lever: [24 monthly values]}, "gross_margin_2y_eur": float,
#                              "delta_vs_previous_round_eur": float, "drivers": [{"actor_id", "lever", "eur"}]}
#   t["waterfall"] = [{"round": int, "actor_id": str, "lever": str, "eur": float}]   (sum = total change vs no-move)
#   t["debrief"] = {"findings": [...], "decision_points": [...], "tripwires": [...], "strengthen": [...]}

# sim/world.py signature (stable; internals owned by the engine lane):
#   world.baseline_levers(as_of: str | None = None) -> dict[str, list[float]]   # 24 monthly values per lever
#   world.simulate(levers: dict[str, list[float]], as_of: str | None = None) -> dict with keys
#       "gross_margin_by_month_eur": [24 floats], "gross_margin_2y_eur": float, "by_market_2y_eur": {market: float}

# Visibility views for rag.search(..., view=...):
VIEWS = ("god", "silo", "leadership")  # god: every fact; silo: public + the actor's own silo; leadership: board pack

# run-id prefixes so parallel lanes never write the same runs/<run_id>/ folder:
RUN_PREFIX = {"backtest": "bt-", "asymmetry": "asym-", "engine": "eng-", "compare": "cmp-", "ensemble": "ens-",
              "policy": "pol-", "ritual": "rit-"}
