"""Paired frozen policy vs the split move (fixed: EUR 3.5M SEA + 2.5M US, hold price), on the evaluation seeds and on the
held-out scripted future. Lane 5, run from the repo root: python -I tests/vs_split.py FROZEN OUT"""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from sim import policy as P
import heldout as H
f = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); cfg = f["config"]
ctx = P.Context(P.load_world(cfg["--world"]), json.loads(Path(cfg["--rules"]).read_text(encoding="utf-8")),
                json.loads(Path(cfg["--calibration"]).read_text(encoding="utf-8")))
out = {}
for name, n, seed0, exo in (("eval", 1000, P.EVAL_SEED0, None), ("heldout", 2000, H.HELDOUT_SEED0, H.scripted_future(ctx.p0))):
    d, wins = [], 0
    for i in range(n):
        sc = P.sample_scenario(ctx, seed0 + i, exo)
        a = P.rollout(ctx, sc, P.plan_chooser(f["plan"]))["value_eur"]; b = P.rollout(ctx, sc, P.fixed(("split", "hold")))["value_eur"]
        d.append(a - b)
    m = sum(d) / n; sd = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1))
    out[name] = {"n": n, "policy_minus_split_mean_eur": round(m), "ci90_eur": [round(m - 1.645 * sd / math.sqrt(n)), round(m + 1.645 * sd / math.sqrt(n))],
                 "share_worlds_policy_beats_split": round(sum(x > 0 for x in d) / n, 4)}
Path(sys.argv[2]).write_text(json.dumps(out, indent=1), encoding="utf-8"); print(json.dumps(out))
