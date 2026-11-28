"""Held-out test: the frozen policy and the proposal on the case's scripted future. Lane 5.

The scripted future (data/vireon/csv/README.md, "How the numbers fit together", last line): a tariff deal in January
2027 and US tariffs on EU goods ending in February 2027, so US duties return to the normal-duty rows of
tariff_schedule.csv. ONLY this file reads it; sim/policy.py never does (tests/test_policy.py checks that).

Guards (refuses to run, exit 2):
  - runs/pol-frozen.json must exist, and its policy_py_sha256 must equal the current sim/policy.py; its rules,
    calibration and world-model hashes must equal the current files. A policy changed after the freeze cannot be scored here.
  - it runs once per freeze: if runs/pol-heldout/report.json already holds a result for this frozen file's sha256 it
    refuses, unless --replay (prints the stored result, computes nothing).

What is fixed and what is sampled: the exogenous path (tariff-end month, the prediction-market signal) is the scripted
one; everything the script does not say (which reaction rules fire, the CRM bootstrap draw, signal noise) is still
sampled, on seeds disjoint from training, validation and evaluation, with common random numbers across plans.

`python -I eval/heldout.py [--n 2000] [--label TEXT] [--replay]`
History: held-out v1 ran on world v2.1 (freeze 3747ea34, Sat 16:23; kept as runs/pol-heldout/report-v1-world-v2.1.json).
The world model then changed (v2.2, critic fixes), so the policy was re-searched and re-frozen and the test ran again as
held-out v2. Nothing was tuned on the v1 result.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import policy as P  # noqa: E402
from sim.contract import HORIZON_MONTHS  # noqa: E402

FROZEN = ROOT / "runs/pol-frozen.json"
OUT = ROOT / "runs/pol-heldout/report.json"
README = ROOT / "data/vireon/csv/README.md"
HELDOUT_SEED0 = 2_000_000
SCRIPT_PHRASE = "a tariff deal in January 2027, tariffs ending in February 2027"
# months are counted from the case date (2026-11-23): month 0 = Dec 2026, 1 = Jan 2027, 2 = Feb 2027
DEAL_MONTH, END_MONTH = 1, 2
PROB_AFTER_DEAL = 95.0  # assumption: a signed deal puts "tariffs end within 12 months" near certain; the checkpoints
#                         (months 3 and 6) read months 2 and 5, which are 100 (ended), so this value is never read


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def scripted_future(p0: float) -> dict:
    text = README.read_text(encoding="utf-8")
    if SCRIPT_PHRASE not in text:
        raise SystemExit(f"scripted future not found in {README}: expected '{SCRIPT_PHRASE}'")
    prob = [p0] * HORIZON_MONTHS
    for m in range(DEAL_MONTH, HORIZON_MONTHS):
        prob[m] = PROB_AFTER_DEAL if m < END_MONTH else 100.0
    return {"tariff_end_month": END_MONTH, "prob": prob}


def guard(frozen: dict) -> None:
    cfg = frozen["config"]
    problems = []
    if frozen["policy_py_sha256"] != sha(ROOT / "sim/policy.py"):
        problems.append("sim/policy.py changed since the freeze")
    for k, flag in (("rules", "--rules"), ("calibration", "--calibration")):
        if frozen["inputs_sha256"][k] != sha(Path(cfg[flag])):
            problems.append(f"{k} file {cfg[flag]} changed since the freeze")
    wf = (frozen.get("world_file") or "").replace("\\", "/")
    if wf and frozen.get("world_file_sha256") != sha(ROOT / wf):
        problems.append(f"world model {wf} changed since the freeze")
    if problems:
        print("REFUSED: " + "; ".join(problems))
        raise SystemExit(2)


def disclose(ctx: P.Context, ev: dict, n: int, exo: dict) -> dict:
    """The held-out worlds where the policy loses to the proposal, and what those worlds have in common."""
    pol, pro = ev["policy"]["values_eur"], ev["proposal"]["values_eur"]
    lose = [i for i in range(n) if pol[i] < pro[i]]
    fired_lose, fired_win = {}, {}
    for i in range(n):
        sc = P.sample_scenario(ctx, HELDOUT_SEED0 + i, exo)
        bucket = fired_lose if i in set(lose) else fired_win
        for rid, f in sc["fired"].items():
            bucket[rid] = bucket.get(rid, 0) + bool(f)
    nl, nw = max(1, len(lose)), max(1, n - len(lose))
    lift = sorted(((rid, round(fired_lose.get(rid, 0) / nl, 3), round(fired_win.get(rid, 0) / nw, 3))
                   for rid in set(fired_lose) | set(fired_win)), key=lambda r: -(r[1] - r[2]))
    worst = sorted(lose, key=lambda i: pol[i] - pro[i])[:5]
    return {"n_worlds": n, "n_policy_loses": len(lose), "share_policy_loses": round(len(lose) / n, 4),
            "worst_losses": [{"world_seed": HELDOUT_SEED0 + i, "policy_minus_proposal_eur": pol[i] - pro[i]} for i in worst],
            "rule_fire_rate_losing_vs_winning": [{"rule": r, "losing": a, "winning": b} for r, a, b in lift[:6]]}


def main(argv: list[str]) -> int:
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 2000
    if not FROZEN.exists():
        print("REFUSED: no runs/pol-frozen.json (freeze the policy first: sim/policy.py --freeze)")
        return 2
    frozen = json.loads(FROZEN.read_text(encoding="utf-8"))
    fsha = sha(FROZEN)
    if OUT.exists():
        prev = json.loads(OUT.read_text(encoding="utf-8"))
        if prev.get("frozen_sha256") == fsha:
            if "--replay" in argv:
                print(json.dumps({k: prev[k] for k in ("frozen_sha256", "summary")}, indent=1))
                return 0
            print("REFUSED: the held-out test already ran for this freeze (use --replay to print it)")
            return 2
    if "--replay" in argv:
        print("REFUSED: nothing to replay for this freeze")
        return 2
    guard(frozen)
    cfg = frozen["config"]
    world = P.load_world(cfg["--world"])
    ctx = P.Context(world, json.loads(Path(cfg["--rules"]).read_text(encoding="utf-8")),
                    json.loads(Path(cfg["--calibration"]).read_text(encoding="utf-8")))
    exo = scripted_future(ctx.p0)
    plans = {"policy": P.plan_chooser(frozen["plan"]), "best_fixed": P.plan_chooser(frozen["best_fixed"]),
             "greedy_m0_plus_revisit": P.greedy_m0_revisit(frozen["plan"]),
             "proposal": P.fixed(("sea_all_in", "hold")),
             "proposal_with_revisit": P.fixed(("sea_all_in", "hold"), revisit=True),
             "hold": P.fixed(("wait", "hold"))}
    ev = P.evaluate(ctx, plans, n, HELDOUT_SEED0, exo)
    summary = {k: {kk: vv for kk, vv in v.items() if kk != "values_eur"} for k, v in ev.items()}
    label = argv[argv.index("--label") + 1] if "--label" in argv else None
    rep = {"label": label, "frozen_sha256": fsha, "world": cfg["--world"], "world_file_sha256": frozen.get("world_file_sha256"), "world_is_stub": frozen.get("world_is_stub"),
           "rules_fixture": frozen.get("rules_fixture"), "scripted_future": {"source": str(README.relative_to(ROOT)),
           "phrase": SCRIPT_PHRASE, "tariff_end_month": END_MONTH, "deal_month": DEAL_MONTH,
           "duty_after_end": ctx.duty_normal, "prob_after_deal_assumed": PROB_AFTER_DEAL},
           "seeds": f"{HELDOUT_SEED0}..{HELDOUT_SEED0 + n - 1}", "readable_policy": P.render(frozen["plan"]),
           "summary": summary, "disclosure": disclose(ctx, ev, n, exo)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps({k: rep[k] for k in ("frozen_sha256", "world", "world_is_stub", "rules_fixture",
                                          "readable_policy", "disclosure")}, indent=1))
    P.print_table(ev)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
