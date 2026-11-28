"""Reproducibility check for lane 5. Prints "ok" or "FAIL: ..." (exit 1 on FAIL).

1. A fixed-seed evaluate() on tests/stub_world.py with the FIXTURE rules matches the committed numbers below.
2. Doing nothing scores a 0 delta: on every evaluated world without a tariff end, the do-nothing plan's value equals
   the no-move world's margin to the euro.
If a deliberate change to sim/policy.py, sim/distil.py, the calibration file or the stub moves these numbers, update
EXPECTED in the same step and say why (stub numbers are plumbing, not results).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import fixtures  # noqa: E402
import stub_world  # noqa: E402
from sim import distil as D  # noqa: E402
from sim import policy as P  # noqa: E402

N, SEED0 = 60, P.EVAL_SEED0
EXPECTED = {"proposal": 73025043, "do_nothing": 75621542, "us_all_in": 77831781}  # mean EUR, stub; set Sat 16:47
# from two identical runs. History: 15:55 first set; 16:02 moved by the committed-total spend semantics (plan_timeline
# now mirrors sim/world.py's pace) and round-split rules (sim/distil.py); 16:47 by world v2.2 level semantics in
# sim/distil.py (latest wins; the fixtures' single-round effects become 24-month profiles). do_nothing never moved.


def compute() -> tuple[dict, int, float]:
    cal = json.loads(P.CAL.read_text(encoding="utf-8"))
    ctx = P.Context(stub_world, D.distil(fixtures.transcripts(), cal), cal)
    plans = {"proposal": P.fixed(("sea_all_in", "hold")), "do_nothing": P.fixed(("wait", "hold")),
             "us_all_in": P.fixed(("us_all_in", "hold"))}
    ev = P.evaluate(ctx, plans, N, SEED0)
    g0 = stub_world.simulate(ctx.base)["gross_margin_2y_eur"]
    quiet = 0
    worst = 0.0
    for i in range(N):
        sc = P.sample_scenario(ctx, SEED0 + i)
        if sc["tariff_end_month"] is None:
            quiet += 1
            worst = max(worst, abs(P.rollout(ctx, sc, plans["do_nothing"])["value_eur"] - g0))
    return {k: v["mean_eur"] for k, v in ev.items()}, quiet, worst


def main() -> int:
    got, quiet, worst = compute()
    problems = [f"{k}: expected {EXPECTED[k]}, got {got[k]}" for k in EXPECTED if got[k] != EXPECTED[k]]
    if quiet == 0:
        problems.append("no world without a tariff end among the evaluated seeds")
    if worst > 1e-6:
        problems.append(f"do nothing differs from the no-move world by {worst} EUR")
    if problems:
        print("FAIL: " + "; ".join(problems))
        return 1
    print(f"ok (evaluate() on the stub reproduces {got}; do nothing = no-move world on {quiet}/{N} quiet worlds)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
