"""Sensitivity of the policy's win to the rule probabilities and the CRM calibration. Lane 5.

Re-runs sim.policy.evaluate() for the frozen policy (runs/pol-frozen.json, or --policy PATH with a "plan" and a
"best_fixed") against the proposal and the best fixed plan, under:
  base            : rules and calibration as frozen
  p_x0.5, p_x1.5  : every elicited rule's recurrence p scaled (clipped to [0, 1])
  p_lo, p_hi      : every elicited rule's p at its 90% Wilson interval end
  win_lo, win_hi  : the CRM win model's price coefficient at its 90% bootstrap interval end (one fixed draw, no bootstrap)
  lapse_lo/hi     : the CRM lapse model's discount_requested coefficient at its 90% bootstrap interval end
  rev_per_eur_1..5: sim/world.py's spearhead return ASSUMPTION (SEA_REV_PER_EUR = US_REV_PER_EUR), when the world has it
  lib_fixed_at_opening: (play-library rules only) the engine play is picked from the opening's allocation, so a
                  checkpoint move cannot re-draw the reactions (tests whether contingency wins by escaping bad draws)
Every row also reports policy - hold and proposal - hold (hold = commit nothing, facing the hold move's reactions).
Reports per setting whether "policy beats proposal" and "policy beats best fixed" survive (90% CI of the paired
difference above zero). Same evaluation seeds in every setting (common random numbers). The policy is not re-trained.

`python -I eval/sensitivity.py [--policy PATH] [--n 1000] [--run-id pol-sensitivity]`
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import policy as P  # noqa: E402


def point_draw(model: dict, override: dict | None = None) -> list[float]:
    names = ["intercept"] + model["features"]
    return [(override or {}).get(nm, model["coefficients"][nm]["coef"]) for nm in names]


def settings(rules: dict, cal: dict) -> dict:
    out = {"base": (rules, cal)}

    def with_p(f):
        r = copy.deepcopy(rules)
        for x in r["rules"]:
            if x["source"] == "elicited":
                x["p"] = max(0.0, min(1.0, f(x)))
        return r
    out["p_x0.5"] = (with_p(lambda x: x["p"] * 0.5), cal)
    out["p_x1.5"] = (with_p(lambda x: x["p"] * 1.5), cal)
    out["p_lo"] = (with_p(lambda x: x["interval"][0]), cal)
    out["p_hi"] = (with_p(lambda x: x["interval"][1]), cal)
    for model, coef in (("win_price", "price_vs_local_idx"), ("lapse", "discount_requested")):
        lo, hi = cal[model]["coefficients"][coef]["ci90"]
        for tag, v in (("lo", lo), ("hi", hi)):
            c = copy.deepcopy(cal)
            for m in ("win_price", "lapse"):  # one fixed draw: point estimates, one coefficient at its interval end
                c[m]["bootstrap_draws"] = [point_draw(cal[m], {coef: v} if m == model else None)]
            out[f"{'win' if model == 'win_price' else 'lapse'}_{tag}"] = (rules, c)
    return out


REV_SWEEP = (1.0, 2.0, 3.0, 4.0, 5.0)  # world ASSUMPTION SEA_REV_PER_EUR = US_REV_PER_EUR (sim/world.py, no data row)


def main(argv: list[str]) -> int:
    o = {"--policy": str(ROOT / "runs/pol-frozen.json"), "--n": "1000", "--run-id": "pol-sensitivity"}
    it = iter(argv)
    for a in it:
        o[a] = next(it)
    if not o["--run-id"].startswith("pol-"):
        raise SystemExit("run ids of this lane start with pol-")
    pol = json.loads(Path(o["--policy"]).read_text(encoding="utf-8"))
    cfg = pol["config"]
    world = P.load_world(cfg["--world"])
    rules = json.loads(Path(cfg["--rules"]).read_text(encoding="utf-8"))
    cal = json.loads(Path(cfg["--calibration"]).read_text(encoding="utf-8"))
    n = int(o["--n"])
    rows = {}
    runs = [(name, r, c, None) for name, (r, c) in settings(rules, cal).items()]
    if hasattr(world, "ASSUMPTIONS") and "SEA_REV_PER_EUR" in world.ASSUMPTIONS:
        runs += [(f"rev_per_eur_{v:g}", rules, cal, {"SEA_REV_PER_EUR": v, "US_REV_PER_EUR": v}) for v in REV_SWEEP]
    if rules.get("library"):
        runs.append(("lib_fixed_at_opening", rules, cal, None))
    orig_play = P.library_play

    def play_fixed_at_opening(ctx, sc, pt, exclude=None):
        """Red-team variant: the play is chosen from the allocation the OPENING implies (later checkpoint moves cannot
        re-draw the reactions), so a contingent plan cannot win by escaping a bad draw."""
        pt0 = P.plan_timeline([(0, pt["opening"], "hold")], ctx.pace)
        return orig_play(ctx, sc, dict(pt, sea=pt0["sea"], us=pt0["us"]), exclude)
    for name, r, c, params in runs:
        P.library_play = play_fixed_at_opening if name == "lib_fixed_at_opening" else orig_play
        ctx = P.Context(world, r, c, params=params)
        ev = P.evaluate(ctx, {"policy": P.plan_chooser(pol["plan"]), "best_fixed": P.plan_chooser(pol["best_fixed"]),
                              "proposal": P.fixed(("sea_all_in", "hold")), "hold": P.fixed(("wait", "hold")),
                              "split": P.fixed(("split", "hold"))},
                        n, P.EVAL_SEED0)
        dsp = [a - b for a, b in zip(ev["policy"]["values_eur"], ev["split"]["values_eur"])] if "values_eur" in             ev["split"] else None
        e = ev["policy"]
        rows[name] = {"params": params, "policy_mean_eur": e["mean_eur"], "proposal_mean_eur": ev["proposal"]["mean_eur"],
                      "hold_mean_eur": ev["hold"]["mean_eur"],
                      "policy_minus_split_eur": round(e["mean_eur"] - ev["split"]["mean_eur"]),
                      "split_minus_hold_eur": ev["split"]["vs_hold_mean_eur"],
                      "policy_beats_split_share_of_worlds": round(sum(x > 0 for x in dsp) / len(dsp), 3) if dsp else None, "policy_minus_hold_eur": e["vs_hold_mean_eur"],
                      "proposal_minus_hold_eur": ev["proposal"]["vs_hold_mean_eur"],
                      "best_fixed_mean_eur": ev["best_fixed"]["mean_eur"],
                      "vs_proposal_mean_eur": e["vs_proposal_mean_eur"], "vs_proposal_ci90_eur": e["vs_proposal_ci90_eur"],
                      "beats_proposal": e["vs_proposal_ci90_eur"][0] > 0,
                      "vs_best_fixed_mean_eur": e["vs_best_fixed_mean_eur"],
                      "vs_best_fixed_ci90_eur": e["vs_best_fixed_ci90_eur"],
                      "beats_best_fixed": e["vs_best_fixed_ci90_eur"][0] > 0}
        print(f"{name:15s} policy-hold {e['vs_hold_mean_eur']/1e6:+.3f}M proposal-hold "
              f"{ev['proposal']['vs_hold_mean_eur']/1e6:+.3f}M split-hold {ev['split']['vs_hold_mean_eur']/1e6:+.3f}M "
              f"policy-split {(e['mean_eur'] - ev['split']['mean_eur'])/1e6:+.3f}M | policy {e['mean_eur']/1e6:8.3f}M  vs proposal {e['vs_proposal_mean_eur']/1e6:+.3f}M "
              f"[{e['vs_proposal_ci90_eur'][0]/1e6:+.3f},{e['vs_proposal_ci90_eur'][1]/1e6:+.3f}] "
              f"{'BEATS' if rows[name]['beats_proposal'] else 'no'}  vs best fixed {e['vs_best_fixed_mean_eur']/1e6:+.3f}M "
              f"[{e['vs_best_fixed_ci90_eur'][0]/1e6:+.3f},{e['vs_best_fixed_ci90_eur'][1]/1e6:+.3f}] "
              f"{'BEATS' if rows[name]['beats_best_fixed'] else 'no'}")
    rep = {"policy_file": o["--policy"], "policy_sha256": P.sha256_file(Path(o["--policy"])), "world": cfg["--world"],
           "world_is_stub": pol.get("world_is_stub"), "rules_fixture": pol.get("rules_fixture"), "n": n,
           "seeds": f"{P.EVAL_SEED0}..", "settings": rows,
           "survives": {"beats_proposal": all(v["beats_proposal"] for v in rows.values()),
                        "beats_best_fixed": all(v["beats_best_fixed"] for v in rows.values())}}
    out = ROOT / "runs" / o["--run-id"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps(rep["survives"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
