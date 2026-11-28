"""Tests for lane 5 (calibration, distillation, policy search, held-out guard). Stdlib only.

`python -I tests/test_policy.py` prints one line per test and "PASS n/n" or "FAIL k/n" (exit 1 on failure).
Runs on tests/stub_world.py and the FIXTURE transcripts: plumbing checks, no result is computed here.
"""
from __future__ import annotations

import json
import math
import random
import re
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import fixtures  # noqa: E402
import stub_world  # noqa: E402
from sim import calibrate as C  # noqa: E402
from sim import distil as D  # noqa: E402
from sim import policy as P  # noqa: E402

CAL = json.loads((ROOT / "runs/pol-calibration/calibration.json").read_text(encoding="utf-8"))
TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def ctx_fixture() -> P.Context:
    return P.Context(stub_world, D.distil(fixtures.transcripts(), CAL), CAL)


@test
def logit_recovers_known_coefficients():
    rng = random.Random(1)
    true = [-0.5, 1.2, -0.8]
    x, y = [], []
    for _ in range(3000):
        f = [rng.gauss(0, 1), rng.gauss(0, 1)]
        p = 1 / (1 + math.exp(-(true[0] + true[1] * f[0] + true[2] * f[1])))
        x.append(f)
        y.append(int(rng.random() < p))
    xs, mu, sd = C._standardise(x)
    raw = C._to_raw(C.fit_logit(xs, y, ridge=0.0), mu, sd)
    assert all(abs(a - b) < 0.15 for a, b in zip(raw, true)), raw


@test
def calibration_rows_match_the_crm():
    wf, wy, _ = C.win_rows()
    lf, ly, _ = C.lapse_rows()
    assert (len(wy), sum(wy)) == (CAL["win"]["n"], CAL["win"]["positives"]) == (430, 195)
    assert (len(ly), sum(ly)) == (CAL["lapse"]["n"], CAL["lapse"]["positives"]) == (158, 11)
    assert C.us_duty("2026-11", "Separators") == 15.0 and C.us_duty("2026-07", "Separators") == 2.0


@test
def distil_recurrence_and_calibrated_replacement():
    out = D.distil(fixtures.transcripts(), CAL)
    by = {r["id"]: r for r in out["rules"]}
    assert by["el-sea-all-in-harbor_ridge-hr_effort_index"]["p"] == 1.0
    assert by["el-sea-all-in-harbor_ridge-us_volume_change_pct"]["p"] == round(2 / 3, 4)
    assert not any(r["source"] == "elicited" and r["lever"] in D.COMPANY_LEVERS for r in out["rules"])
    assert {"cal-us-win-vs-separator-surcharge", "cal-us-service-lapse-after-discount-request"} <= set(by)
    assert all(r.get("fixture") for r in out["rules"] if r["source"] == "elicited")


@test
def distil_reproduces_the_engine_levers():
    """Actor contributions rebuilt by sim/distil.py (latest-wins levels) + the move + company steps, clamped, equal the
    engine's final-round levers on every recorded typed run (world v2.2). Company levers are the policy's job."""
    from sim import world
    runs = sorted((ROOT / "runs").glob("eng-*/transcript.json"))
    checked = 0
    for f in runs:
        t = json.loads(f.read_text(encoding="utf-8"))
        if not any(isinstance((r.get("control") or {}).get("applied"), list) for r in t.get("rounds", [])):
            continue
        raw = {k: list(v) for k, v in world.baseline_levers(t.get("as_of")).items()}
        for e in t["world_start"]["move_lever_effects"] + [e for a, e, _ in D.applied_effects(t) if a == "company"]:
            for m in range(int(e.get("start_month", 0)), len(raw[e["lever"]])):
                raw[e["lever"]][m] += e["change"]
        for (a, lv), c in D.contributions(t).items():
            raw[lv] = [x + y for x, y in zip(raw[lv], c["profile"])]
        mine, _ = world.clamp_levers(raw, t.get("as_of"))
        eng = t["rounds"][-1]["world"]["levers"]
        for k in eng:
            if k in D.COMPANY_LEVERS:
                continue
            assert max(abs(x - y) for x, y in zip(mine[k], eng[k])) < 1e-6, (f.parent.name, k)
        checked += 1
    assert checked >= 1, "no typed eng- run to check"


@test
def every_plan_stays_inside_the_budget():
    for a0 in P.ALL_OPENINGS:
        for a3 in P.CHECK_ACTIONS:
            for a6 in P.CHECK_ACTIONS:
                pt = P.plan_timeline([(0, *a0), (3, *a3), (6, *a6)])
                assert pt["spend_eur_m"] <= P.BUDGET_EUR_M + 1e-9, (a0, a3, a6, pt["spend_eur_m"])
    assert P.plan_timeline([(0, "wait", "hold")])["spend_eur_m"] == 0.0
    assert abs(P.plan_timeline([(0, "staged", "hold")])["spend_eur_m"] - 2.5) < 1e-9
    # a shift at month 3 moves only the unspent budget: SEA keeps the EUR 1.5M it spent, the US gets EUR 4.5M
    pt = P.plan_timeline([(0, "sea_all_in", "hold"), (3, "to_us", "keep")])
    assert abs(pt["sea"][23] - 1.5) < 1e-9 and abs(pt["us"][23] - 4.5) < 1e-9 and abs(pt["spend_eur_m"] - 6.0) < 1e-9
    assert abs(P.plan_timeline([(0, "sea_all_in", "hold")])["spend_eur_m"] - P.BUDGET_EUR_M) < 1e-9


@test
def scenarios_are_common_random_numbers():
    ctx = ctx_fixture()
    a, b = P.sample_scenario(ctx, 42), P.sample_scenario(ctx, 42)
    assert a == b
    r1 = P.rollout(ctx, a, P.fixed(("sea_all_in", "hold")))
    r2 = P.rollout(ctx, b, P.fixed(("sea_all_in", "hold")))
    assert r1["value_eur"] == r2["value_eur"]


@test
def tariff_hazard_is_the_as_of_market_price():
    ctx = ctx_fixture()
    assert ctx.prob_date <= "2026-11-23" and ctx.p0 == 27.0, (ctx.prob_date, ctx.p0)
    assert abs((1 - ctx.hazard) ** 12 - (1 - ctx.p0 / 100)) < 1e-9
    assert ctx.duty_normal == {"pumps": 1.7, "process": 2.0}


@test
def simulator_code_never_reads_the_scripted_future_or_keys():
    bad = re.compile(r"README|2027-0[12]|answer_key|backtest_keys|tariff deal", re.I)
    for f in ("sim/policy.py", "sim/distil.py", "sim/calibrate.py"):
        src = (ROOT / f).read_text(encoding="utf-8")
        code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("#"))
        code = re.sub(r'"""[\s\S]*?"""', "", code)  # docstrings may name what is excluded
        assert not bad.search(code), (f, bad.search(code).group(0))


@test
def search_end_to_end_on_the_stub():
    ctx = ctx_fixture()
    learned = {"qlearn": P.greedy(P.q_learn(ctx, 400), min_visits=3)}
    learned["backward"], stats = P.backward_search(ctx, 24)
    bf, bstats = P.best_fixed_search(ctx, 2, 20, top=3)
    plan, sel = P.select(ctx, learned, 20, best_fixed=bf)
    ev = P.evaluate(ctx, P.comparison_plans(plan, {"best_fixed": bf}), 30)
    for k in ("policy", "proposal", "hold", "best_fixed", "greedy_m0_plus_revisit"):
        assert k in ev and math.isfinite(ev[k]["mean_eur"]), k
    assert "vs_best_fixed_mean_eur" in ev["policy"] and "vs_proposal_mean_eur" in ev["policy"]
    assert set(stats) == {"t0", "t3", "t6"} and bstats["grid_size"] == 768
    lines = P.render(plan)
    assert lines[0].startswith("Month 0:") and len(lines) >= 2
    # selection on validation never picks a candidate that scored below another one
    best = max(sel["candidates"].values(), key=lambda v: v["mean_eur"])["mean_eur"]
    assert sel["candidates"][sel["chosen"]]["mean_eur"] == best


@test
def heldout_guard_refuses_a_changed_policy():
    sys.path.insert(0, str(ROOT / "eval"))
    import heldout as H
    fake = {"policy_py_sha256": "0" * 64, "config": {"--rules": str(P.RULES), "--calibration": str(P.CAL)},
            "inputs_sha256": {"rules": H.sha(P.RULES), "calibration": H.sha(P.CAL)}}
    try:
        H.guard(fake)
    except SystemExit as e:
        assert e.code == 2
    else:
        raise AssertionError("guard accepted a policy hash that does not match sim/policy.py")
    exo = H.scripted_future(27.0)
    assert exo["tariff_end_month"] == 2 and exo["prob"][0] == 27.0 and exo["prob"][2] == 100.0


def main() -> int:
    fails = 0
    for fn in TESTS:
        try:
            fn()
            print(f"ok   {fn.__name__}")
        except Exception:  # noqa: BLE001
            fails += 1
            print(f"FAIL {fn.__name__}\n{traceback.format_exc()}")
    print(f"{'PASS' if not fails else 'FAIL'} {len(TESTS) - fails}/{len(TESTS)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
