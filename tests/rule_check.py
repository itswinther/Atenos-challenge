"""Does the distilled rule model reproduce the engine's move - hold? Lane 5. Stdlib only, no LLM.

For each announced move and each seed s of the typed compare (runs/cmp-<move>-s<s>-typed, paired with
runs/cmp-hold-s<s>-typed), four numbers, all on sim/world.py:
  engine     : the play's final lever state re-simulated, minus the hold play's (sim/engine.vs_hold's number).
  in-sample  : baseline + the play's own Vireon decisions (move + company turns) + its own actor contributions as
               distilled (sim/distil.py play library), clamped. Must equal the engine (checks the distillation).
  leave-out  : the same Vireon decisions, but the reactions come from the rule model WITHOUT this play: the LIB_K plays
               of the announced move nearest in allocation (sim/policy.library_play), averaged over those K. The hold
               side is built the same way from the other hold plays. This is the out-of-sample test.
  policy     : the policy's own fixed plan for the move (sim.policy.fixed, no company turns, no tariff end), minus its
               hold plan, averaged over the K-nearest plays: what the search sees for that opening.
Per move: mean over the 8 seeds, and whether it falls inside the engine's bootstrap 90% interval of the mean
(2,000 resamples of the 8 seeds, seed 11).

`python -I tests/rule_check.py [--rules runs/pol-rules-n8/rules.json] [--json OUT]` prints a table; exit 1 if the
in-sample rebuild differs from the engine by more than EUR 1 on any play (the leave-out and policy columns are
reported, not gated).
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import policy as P  # noqa: E402
from sim import world  # noqa: E402
from sim.contract import HORIZON_MONTHS  # noqa: E402

MOVES = ("sea-all-in", "us-all-in", "split", "staged")
OPEN = {v: k for k, v in P.OPENING_MOVE.items()}


def gm(lv: dict) -> float:
    return world.simulate(lv)["gross_margin_2y_eur"]


def build(base: dict, decisions: list[dict], contrib: dict) -> dict:
    raw = {k: list(v) for k, v in base.items()}
    for e in decisions:
        for m in range(max(0, int(e.get("start_month", 0))), HORIZON_MONTHS):
            raw[e["lever"]][m] += float(e["change"])
    for lv, prof in contrib.items():
        raw[lv] = [a + b for a, b in zip(raw[lv], prof)]
    return world.clamp_levers(raw)[0]


def nearest(ctx: P.Context, mv: str, sea: list[float], us: list[float], exclude: str | None) -> list[dict]:
    plays = [p for p in ctx.library[mv] if p["run_id"] != exclude]
    return sorted(plays, key=lambda p: (sum(abs(a - b) for a, b in zip(p["committed_sea"], sea)) +
                                        sum(abs(a - b) for a, b in zip(p["committed_us"], us)), p["seed"] or 0))[:P.LIB_K]


def boot90(xs: list[float], n: int = 2000, seed: int = 11) -> list[float]:
    rng = random.Random(seed)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return [ms[int(0.05 * n)], ms[int(0.95 * n) - 1]]


def main(argv: list[str]) -> int:
    rules_p = Path(argv[argv.index("--rules") + 1]) if "--rules" in argv else ROOT / "runs/pol-rules-n8/rules.json"
    rules = json.loads(rules_p.read_text(encoding="utf-8"))
    cal = json.loads(P.CAL.read_text(encoding="utf-8"))
    ctx = P.Context(world, rules, cal)
    base = world.baseline_levers()
    lib = ctx.library
    hold = {p["seed"]: p for p in lib["hold"]}
    out = {}

    def side(p: dict, mv: str, loo: bool) -> float:
        if not loo:
            return gm(build(base, p["company_effects"], p["contrib"]))
        nb = nearest(ctx, mv, p["committed_sea"], p["committed_us"], p["run_id"])
        return sum(gm(build(base, p["company_effects"], q["contrib"])) for q in nb) / len(nb)

    def plan_value(mv: str) -> float:
        pt = P.plan_timeline([(0, OPEN[mv], "hold"), (3, "keep", "keep"), (6, "keep", "keep")], ctx.pace)
        nb = nearest(ctx, mv, pt["sea"], pt["us"], None)
        vals = []
        for q in nb:
            sc = {"tariff_end_month": None, "fired": {r["id"]: False for r in ctx.rules}, "lapse_u": [1.0] * 8,
                  "win_draw": 0, "lapse_draw": 0}
            lv = {k: list(v) for k, v in ctx.base.items()}
            lv["sea_spend_eur_m"] = [a + b for a, b in zip(lv["sea_spend_eur_m"], pt["sea"])]
            lv["us_spend_eur_m"] = [a + b for a, b in zip(lv["us_spend_eur_m"], pt["us"])]
            for k, prof in q["contrib"].items():
                lv[k] = [a + b for a, b in zip(lv[k], prof)]
            vals.append(gm(world.clamp_levers(lv)[0]))
            del sc
        return sum(vals) / len(vals)

    pol_hold = plan_value("hold")
    print(f"{'move':11s} {'engine mean':>12s} {'engine 90%':>22s} {'in-sample':>10s} {'leave-out':>10s} {'in CI':>6s} "
          f"{'policy plan':>11s} {'in CI':>6s}")
    for mv in MOVES + tuple(m for m in ("sea-all-in-defend",) if m in lib):
        eng, ins, loo = [], [], []
        for p in lib[mv]:
            h = hold[p["seed"]]
            t = json.loads((ROOT / "runs" / p["run_id"] / "transcript.json").read_text(encoding="utf-8"))
            th = json.loads((ROOT / "runs" / h["run_id"] / "transcript.json").read_text(encoding="utf-8"))
            eng.append(gm(t["rounds"][-1]["world"]["levers"]) - gm(th["rounds"][-1]["world"]["levers"]))
            ins.append(side(p, mv, False) - side(h, "hold", False))
            loo.append(side(p, mv, True) - side(h, "hold", True))
        ci = boot90(eng)
        m = lambda xs: sum(xs) / len(xs)  # noqa: E731
        pol = plan_value(mv) - pol_hold
        row = {"engine_per_seed_eur": [round(x) for x in eng], "engine_mean_eur": round(m(eng)),
               "engine_boot90_eur": [round(x) for x in ci], "in_sample_mean_eur": round(m(ins)),
               "in_sample_max_abs_err_eur": round(max(abs(a - b) for a, b in zip(ins, eng)), 2),
               "leave_out_mean_eur": round(m(loo)), "leave_out_per_seed_eur": [round(x) for x in loo],
               "leave_out_in_ci": ci[0] <= m(loo) <= ci[1], "policy_plan_minus_hold_eur": round(pol),
               "policy_plan_in_ci": ci[0] <= pol <= ci[1]}
        out[mv] = row
        print(f"{mv:11s} {m(eng)/1e6:+11.3f}M [{ci[0]/1e6:+.3f}, {ci[1]/1e6:+.3f}]M {m(ins)/1e6:+9.3f}M "
              f"{m(loo)/1e6:+9.3f}M {str(row['leave_out_in_ci']):>6s} {pol/1e6:+10.3f}M {str(row['policy_plan_in_ci']):>6s}")
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(out, indent=1), encoding="utf-8")
    bad = [mv for mv, r in out.items() if r["in_sample_max_abs_err_eur"] > 1.0]
    print("FAIL: distillation does not reproduce the engine for " + ", ".join(bad) if bad else
          "ok (in-sample = engine on every play)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
