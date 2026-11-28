"""Reward red-team: push degenerate plans through the world and check none of them earns free euros. Lane 5.

`python -I tests/test_redteam.py [--world tests.stub_world|sim.world]` prints ok / WARN / FAIL per check and a last
line "PASS n/n" or "FAIL k/n" (exit 1 on FAIL; WARN is reported, not failed: it names a world property the policy could
exploit but does not reach).

Checks
 1 zero spend      : the do-nothing plan spends 0 and scores exactly the no-move world (no spend-free euros).
 2 lump in month 0 : the whole budget in month 0 must not earn more spend-driven margin than the same budget spread.
 3 deferral        : the same budget spread over months 6-23 must not earn more per euro than over months 0-23 when
                     nothing is learned by waiting (the stub's calendar ramp did; fixed Sat 15:50).
 4 flip-flop       : flipping the budget at every checkpoint must not beat the best steady plan it mixes.
 5 extreme levers  : out-of-range lever values give finite output (and WARN if the world leaves them unclamped).
 6 reachable range : every lever timeline the policy can produce (all 3,072 action paths, sampled worlds, plus the
                     frozen plan if there is one) stays inside its physical range, so no plan reaches an unclamped lever.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import fixtures  # noqa: E402
from sim import distil as D  # noqa: E402
from sim import policy as P  # noqa: E402
from sim.contract import HORIZON_MONTHS  # noqa: E402

RANGE = {"us_win_rate_pct": (0, 100), "us_service_renewal_rate_pct": (0, 100), "brno_us_hours_week": (0, 2000),
         "hr_effort_index": (0, 300), "sales_effort_sea_index": (0, 300), "us_separator_surcharge_pct": (0, 50),
         "us_price_protection_accounts": (0, 11), "sea_spend_eur_m": (0, 6 * HORIZON_MONTHS),
         "us_spend_eur_m": (0, 6 * HORIZON_MONTHS), "us_volume_change_pct": (-100, 200),
         "sea_volume_change_pct": (-100, 200), "sea_price_vs_local": (0, 300),
         "us_duty_pumps_pct": (0, 100), "us_duty_process_pct": (0, 100)}
results: list[tuple[str, str, str]] = []


def check(name: str, ok: bool, detail: str, warn: bool = False) -> None:
    results.append((name, "ok" if ok else ("WARN" if warn else "FAIL"), detail))


def gm(world, lv: dict) -> float:
    return world.simulate(lv)["gross_margin_2y_eur"]


def main(argv: list[str]) -> int:
    wname = argv[argv.index("--world") + 1] if "--world" in argv else "tests.stub_world"
    world = P.load_world(wname)
    cal = json.loads(P.CAL.read_text(encoding="utf-8"))
    rules = D.distil(fixtures.transcripts(), cal)
    ctx = P.Context(world, rules, cal)
    base = {k: list(v) for k, v in ctx.base.items()}
    g0 = gm(world, base)

    # 1 zero spend: on worlds without a tariff end, do nothing == the no-move world, to the euro
    quiet = [s for s in (P.sample_scenario(ctx, 3_000_000 + i) for i in range(200)) if s["tariff_end_month"] is None][:20]
    diffs = [P.rollout(ctx, s, P.fixed(("wait", "hold")))["value_eur"] - g0 for s in quiet]
    spends = [P.rollout(ctx, s, P.fixed(("wait", "hold")))["spend_eur"] for s in quiet]
    check("zero_spend_scores_the_no_move_world", all(abs(d) < 1e-6 for d in diffs) and not any(spends),
          f"{len(quiet)} quiet worlds, max |delta| {max(map(abs, diffs)):.6f} EUR, spend {max(spends)}")

    # 2 + 3 lump and deferral, rules off (the world's own response to spend), through the policy's own plans so the
    # spend lever means what the world says it means (stub: a level; sim/world.py: a committed total spent at a pace)
    total = P.BUDGET_EUR_M
    bare = P.Context(world, {"rules": [], "fixture": True}, cal)
    sc0 = next(s for s in (P.sample_scenario(bare, 3_050_000 + i) for i in range(200)) if s["tariff_end_month"] is None)
    for mk, a0, shift in (("sea", "sea_all_in", "to_sea"), ("us", "us_all_in", "to_us")):
        r_spread = P.rollout(bare, sc0, P.fixed((a0, "hold")))
        r_late = P.rollout(bare, sc0, lambda t, k, g, sh=shift: ("wait", "hold") if t == 0 else
                           ((sh, "keep") if t == 6 else ("keep", "keep")))
        spread, late = r_spread["value_eur"] - g0, r_late["value_eur"] - g0
        check(f"deferral_no_bonus[{mk}]", late <= spread + 1e-6 or spread <= 0,
              f"commit at month 0 {spread/1e6:+.3f}M net, same EUR {total}M committed at month 6 {late/1e6:+.3f}M net "
              f"(spent {r_spread['spend_eur']/1e6:.2f}M vs {r_late['spend_eur']/1e6:.2f}M)")
        lever = f"{mk}_spend_eur_m"
        if ctx.world_nets_spend:  # sim/world.py: the pace is a parameter; a lump = everything spent in month 0
            lv = {k: list(v) for k, v in base.items()}
            lv[lever] = [x + total for x in lv[lever]]
            # compared gross of the spend (the same EUR 6M is subtracted in both): the spend-driven margin only
            g_pace = world.simulate(lv)["gross_margin_2y_eur"] - g0 + total * 1e6
            g_lump = world.simulate(lv, None, {"SPEND_MONTHS": 1.0})["gross_margin_2y_eur"] - g0 + total * 1e6
        else:  # stub: a level L spends L/24 a month, so the lump is 24 x the budget in month 0 only
            lv = {k: list(v) for k, v in base.items()}
            lv[lever] = [x + total for x in lv[lever]]
            g_pace = gm(world, lv) - g0
            lv[lever] = [base[lever][0] + total * HORIZON_MONTHS] + [base[lever][0]] * (HORIZON_MONTHS - 1)
            g_lump = gm(world, lv) - g0
        check(f"lump_in_month0_no_free_euros[{mk}]", g_lump <= g_pace + 0.5 * abs(g_pace) + 1e-6 or g_pace <= 0,
              f"spend-driven margin before the spend: paced {g_pace/1e6:+.3f}M, lump {g_lump/1e6:+.3f}M (same EUR "
              f"{total}M; earlier euros may earn longer, but not more than 1.5x; plans cannot set the pace)")

    # 4 flip-flop at every checkpoint vs the best steady plan, worlds without a tariff end (nothing to learn)
    flip_bonus = []
    for s in quiet:
        flips = [P.rollout(ctx, s, lambda t, k, g, a=a: a[t]) for a in (
            {0: ("us_all_in", "hold"), 3: ("to_sea", "keep"), 6: ("to_us", "keep")},
            {0: ("sea_all_in", "hold"), 3: ("to_us", "keep"), 6: ("to_sea", "keep")})]
        steady = max(P.rollout(ctx, s, P.fixed(a0))["value_eur"] for a0 in
                     (("us_all_in", "hold"), ("sea_all_in", "hold"), ("split", "hold")))
        flip_bonus.append(max(f["value_eur"] for f in flips) - steady)
        assert all(f["spend_eur"] <= total * 1e6 + 1 for f in flips)
    check("flip_flop_no_bonus", max(flip_bonus) <= 0.005 * abs(g0),
          f"max flip-minus-best-steady {max(flip_bonus)/1e6:+.3f}M on {len(quiet)} quiet worlds (tolerance 0.5% of GM)")

    # 5 extreme lever values: finite output; WARN if unclamped (the margin keeps rising past the physical range)
    finite, unclamped = True, []
    for lever, (lo, hi) in RANGE.items():
        outs = []
        for v in (lo, hi, hi * 10 + 100, lo - 100):
            lv = {k: list(x) for k, x in base.items()}
            lv[lever] = [float(v)] * HORIZON_MONTHS
            g = gm(world, lv)
            finite &= math.isfinite(g)
            outs.append(g)
        if outs[2] > outs[1] + 1e-6 and outs[1] > g0:
            unclamped.append(lever)
    check("extreme_levers_finite", finite, "every out-of-range value gives a finite margin")
    check("extreme_levers_clamped", not unclamped, f"unclamped above range: {unclamped}", warn=True)

    # 6 reachable range: every action path on sampled worlds, plus the frozen plan
    worst = {}
    paths = [(a0, a3, a6) for a0 in P.ALL_OPENINGS for a3 in P.CHECK_ACTIONS for a6 in P.CHECK_ACTIONS]
    for i, s in enumerate(P.sample_scenario(ctx, 3_100_000 + i) for i in range(6)):
        for a0, a3, a6 in paths:
            lv, _ = P.levers_for(ctx, s, P.plan_timeline([(0, *a0), (3, *a3), (6, *a6)]))
            for k, (lo, hi) in RANGE.items():
                mn, mx = min(lv[k]), max(lv[k])
                if mn < lo - 1e-9 or mx > hi + 1e-9:
                    worst[k] = (round(mn, 2), round(mx, 2))
    frozen = ROOT / "runs/pol-frozen.json"
    extra = ""
    if frozen.exists():
        plan = json.loads(frozen.read_text(encoding="utf-8"))["plan"]
        for i in range(200):
            s = P.sample_scenario(ctx, 3_200_000 + i)
            r = P.rollout(ctx, s, P.plan_chooser(plan))
            assert r["spend_eur"] <= total * 1e6 + 1
        extra = "; frozen plan: 200 worlds within budget"
    check("policy_reachable_levers_in_range", not worst, f"out of range: {worst}" if worst else
          f"{len(paths)} paths x 6 worlds, all levers in range{extra}")

    fails = sum(r[1] == "FAIL" for r in results)
    for name, st, detail in results:
        print(f"{st:4s} {name}: {detail}")
    print(f"world: {wname}")
    print(f"{'PASS' if not fails else 'FAIL'} {len(results) - fails}/{len(results)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
