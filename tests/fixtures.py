"""FIXTURE transcripts with lever_effects, in the contract format (sim/contract.py), for building and testing
sim/distil.py and sim/policy.py before the engine lane's real transcripts exist.

These effects are hand-written test data, loosely shaped on the v1 war-game run (runs/sea-all-in-haiku-s1-r3):
they are NOT simulation output and no number derived from them is a result.
"""
from __future__ import annotations

import json
from pathlib import Path

# (actor_id, lever, change, start_month, cites) per play; plays of the same move differ on purpose (recurrence)
_SEA = [
    [("harbor_ridge", "hr_effort_index", -20, 2, ["incentive_plan_2027.csv#Distributor rebate"]),
     ("harbor_ridge", "us_volume_change_pct", -8, 4, ["harbor_ridge_monthly.csv#last6"]),
     ("us_customers", "us_win_rate_pct", -3, 3, ["us_pipeline_deals.csv"]),
     ("operations", "brno_us_hours_week", -40, 1, ["brno_assembly_hours_weekly.csv"]),
     ("sales_org", "sales_effort_sea_index", 15, 1, ["incentive_plan_2027.csv#Sales leadership bonus"]),
     ("sea_competitor", "sea_price_vs_local", -5, 6, ["spearhead_market_comparison.csv#Price position against local competitors"])],
    [("harbor_ridge", "hr_effort_index", -15, 3, ["incentive_plan_2027.csv#Distributor rebate"]),
     ("operations", "brno_us_hours_week", -30, 1, ["brno_assembly_hours_weekly.csv"]),
     ("sales_org", "sales_effort_sea_index", 10, 1, ["incentive_plan_2027.csv#Sales leadership bonus"]),
     ("sales_org", "sea_volume_change_pct", 6, 9, ["spearhead_market_comparison.csv#Market growth for dosing pumps"]),
     ("us_customers", "us_service_renewal_rate_pct", -5, 2, ["us_service_renewals_quarterly.csv"])],
    [("harbor_ridge", "hr_effort_index", -25, 2, ["incentive_plan_2027.csv#Distributor rebate"]),
     ("harbor_ridge", "us_volume_change_pct", -10, 5, ["harbor_ridge_monthly.csv#last6"]),
     ("operations", "brno_us_hours_week", -40, 2, ["brno_assembly_hours_weekly.csv"]),
     ("sales_org", "sales_effort_sea_index", 20, 1, ["incentive_plan_2027.csv#Sales leadership bonus"]),
     ("sales_org", "sea_volume_change_pct", 8, 8, ["spearhead_market_comparison.csv#Market growth for dosing pumps"]),
     ("sea_competitor", "sea_price_vs_local", -4, 7, ["spearhead_market_comparison.csv#Price position against local competitors"]),
     ("us_customers", "us_win_rate_pct", -4, 3, ["us_pipeline_deals.csv"])],
]
_US = [
    [("harbor_ridge", "hr_effort_index", 10, 1, ["company_profile.csv#Harbor Ridge commercial model"]),
     ("harbor_ridge", "us_volume_change_pct", 5, 6, ["harbor_ridge_monthly.csv#last6"]),
     ("sales_org", "sales_effort_sea_index", -20, 1, ["incentive_plan_2027.csv#Sales leadership bonus"]),
     ("tallgrass", "us_win_rate_pct", -2, 3, ["us_pipeline_deals.csv"])],
    [("harbor_ridge", "hr_effort_index", 15, 1, ["company_profile.csv#Harbor Ridge commercial model"]),
     ("harbor_ridge", "us_volume_change_pct", 4, 6, ["harbor_ridge_monthly.csv#last6"]),
     ("sales_org", "sales_effort_sea_index", -15, 1, ["incentive_plan_2027.csv#Sales leadership bonus"]),
     ("sales_org", "sea_volume_change_pct", -4, 6, ["spearhead_market_comparison.csv#Existing presence"]),
     ("operations", "brno_us_hours_week", -20, 1, ["brno_assembly_hours_weekly.csv"])],
]


def transcripts() -> list[dict]:
    out = []
    for move_id, plays in (("sea-all-in", _SEA), ("us-all-in", _US)):
        for seed, effects in enumerate(plays, 1):
            reactions = [{"actor_id": a, "reaction": "FIXTURE", "lever_effects": [
                {"lever": lv, "change": float(ch), "start_month": sm, "confidence": "medium", "cites": c}],
                "lever_effects_invalid": []} for a, lv, ch, sm, c in effects]
            out.append({"run_id": f"pol-fixture-{move_id}-s{seed}", "move_id": move_id, "seed": seed, "model": "FIXTURE",
                        "as_of": None, "view": "god", "fixture": True, "rounds": [{"round": 1, "reactions": reactions}]})
    return out


def write(dir_: Path) -> list[Path]:
    dir_.mkdir(parents=True, exist_ok=True)
    paths = []
    for t in transcripts():
        p = dir_ / f"{t['run_id']}.json"
        p.write_text(json.dumps(t, indent=1), encoding="utf-8")
        paths.append(p)
    return paths
