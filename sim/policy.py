"""Policy search (RL): the contingent plan with the most expected 2-year margin, net of spearhead spend.

Decision tree (small on purpose):
  month 0  : allocation (sea_all_in / us_all_in / split / staged / wait) x US separator price (hold / surcharge / protect)
  month 3, 6: on observed signals (tariff-end probability, US duty, Brno hours, renewal rate, lost-on-price share,
             each bucketed at the instruments.csv thresholds): budget (keep / to_us / to_sea / split) x price
             (keep / hold / surcharge / protect)
World per rollout: sim.world.simulate (contract signature) on a lever timeline built from
  - the plan (spend levels, surcharge, protected accounts),
  - reaction rules sampled per rollout (sim/distil.py): elicited rules fire with their recurrence p, scaled by how much
    of the budget runs in the market that triggers them; calibrated rules use one bootstrap draw of the CRM fit,
  - exogenous risk: US tariffs on EU goods end with the prediction-market probability AS OF the case date
    (us_tariffs_end_probability_daily.csv), spread as a constant monthly hazard; when they end, duties go to the
    normal-duty rows of tariff_schedule.csv. The case README's scripted future is never read here.
Search: Monte Carlo tabular Q-learning over the discretised signals, against the ensemble (rules re-sampled per
rollout, not one fixed actor set). Evaluation on fresh seeds with common random numbers against the proposal's fixed
plan (SEA all-in, hold prices), the proposal with its own revisit trigger, do nothing, and the other fixed plans.

`python -I sim/policy.py [--world MODULE] [--episodes N] [--eval N] [--rules PATH] [--run-id pol-...] [--freeze]`
"""
from __future__ import annotations

import hashlib
import importlib
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim.contract import HORIZON_MONTHS, LEVERS  # noqa: E402
from sim.data import num, table, today  # noqa: E402

BUDGET_EUR_M = 6.0  # spearhead_budget.csv#Total
SURCHARGE_PCT = 10.0  # the "surcharge x%" option on US separators (separators carry 0% today: price_position_monthly)
PROTECT_ACCOUNTS = 4  # us_separator_orders_open.csv: 4 of 11 asked for price protection
CHECKPOINTS = (3, 6)
# share of the budget committed at month 0 (SEA, US). staged = the case's staged move: EUR 2.5M to SEA now, EUR 3.5M
# held to the month-3 checkpoint (sim/engine.py MOVE_LEVERS); wait = nothing committed until a checkpoint says so.
# split = the case's split move as the engine plays it: EUR 3.5M SEA + EUR 2.5M US (sim/engine.py MOVE_LEVERS)
# sea_all_in_defend = Lane 4's 6th move: the sea-all-in budget (EUR 6M SEA) plus a no-budget defence of the US base
# through Harbor Ridge (sim/moves.py); searched only when the play library has its plays.
ALLOC = {"sea_all_in": (1.0, 0.0), "us_all_in": (0.0, 1.0), "split": (3.5 / 6.0, 2.5 / 6.0), "staged": (2.5 / 6.0, 0.0),
         "wait": (0.0, 0.0), "sea_all_in_defend": (1.0, 0.0)}
ALLOC_LABEL = {"sea_all_in": "sea", "us_all_in": "us", "split": "split", "staged": "staged", "wait": "none",
               "sea_all_in_defend": "sea_d"}
PRICE = {"hold": (0.0, 0), "surcharge": (SURCHARGE_PCT, 0), "protect": (SURCHARGE_PCT, PROTECT_ACCOUNTS)}
# "wait" (nothing committed) is searched only when the rules include reactions to the hold move (engine move "hold":
# the EUR 6M not spent). Without them a waiting plan faces no reactions at all and wins on that gap (red-team finding
# on sim/world.py, Sat 16:05), not on euros the data supports. Context.openings holds the list a search may use.
LIBRARY_ONLY = ("sea_all_in_defend",)  # openings that exist only as engine plays (no elicited-rule trigger)
ALL_OPENINGS = [(a, p) for a in ALLOC if a not in LIBRARY_ONLY for p in PRICE]
INITIAL_ACTIONS = [(a, p) for a in ALLOC if a != "wait" and a not in LIBRARY_ONLY for p in PRICE]
BUDGET_ACTIONS = ("keep", "to_us", "to_sea", "split")
PRICE_ACTIONS = ("keep", "hold", "surcharge", "protect")
CHECK_ACTIONS = [(b, p) for b in BUDGET_ACTIONS for p in PRICE_ACTIONS]
# which budget share scales a move-triggered elicited rule: the SEA commitment, the US commitment, or (hold) the part of
# the budget not committed anywhere, so a plan that commits less faces the hold move's reactions on the rest
MOVE_MARKET = {"sea-all-in": 0, "us-all-in": 1, "hold": 2}
BOOTSTRAP_MIN_VISITS = 5
GREEDY_MIN_VISITS = 20
GREEDY_Z = 1.0
BACKWARD_MIN_VISITS = 8  # paired (common-random-number) differences are low-variance; the lower bound still guards
TRAIN_SEED0, VALIDATION_SEED0, EVAL_SEED0 = 0, 500_000, 1_000_000  # disjoint seed ranges
SCREEN_SEED_OFFSET = 400_000  # training worlds for the fixed-plan grid screen
CAL = ROOT / "runs/pol-calibration/calibration.json"
RULES = ROOT / "runs/pol-rules/rules.json"


# ---------- data read once (as of the case date) ----------
def tariff_end_prob_pct() -> tuple[str, float]:
    rows = [r for r in table("us_tariffs_end_probability_daily") if r["date"] <= today()]
    return rows[-1]["date"], num(rows[-1]["probability_pct"])


def normal_duty() -> dict[str, float]:
    """The US normal-duty rows (open effective_from) of tariff_schedule.csv: the level duties return to if tariffs end."""
    out = {}
    for r in table("tariff_schedule"):
        if r["country"] == "United States" and not r["effective_from"]:
            out["pumps" if "pumps" in r["product_group"] else "process"] = num(r["tariff_pct"])
    return out


def lost_on_price_base() -> float:
    rows = [r for r in table("us_lost_deals_price_share_monthly") if r["period_status"] == "closed"]
    return num(rows[-1]["price_share_pct"])  # last closed month (the instrument reads October, not November MTD)


def win_rate_base_pct() -> float:
    d = [r for r in table("us_pipeline_deals") if r["outcome"] in ("won", "lost") and r["closed_on"][:4] == today()[:4]]
    return 100 * sum(r["outcome"] == "won" for r in d) / len(d)


def bucket(name: str, v: float) -> int:
    """Thresholds from instruments.csv (holding / weakened / not holding); lost-on-price at 40 (the
    spearhead_market_comparison.csv '40-45% of lost deals' reading)."""
    if name == "prob":
        return 0 if v < 40 else (1 if v < 70 else 2)
    if name == "duty":
        return 0 if v >= 12 else (1 if v >= 6 else 2)
    if name == "brno":
        return 0 if v >= 400 else (1 if v >= 300 else 2)
    if name == "renewal":
        return 0 if v >= 90 else (1 if v >= 80 else 2)
    if name == "lost":
        return 0 if v < 40 else 1
    raise KeyError(name)


def _sig(z: float) -> float:
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))


class Context:
    """Everything a rollout needs that does not depend on the seed."""

    def __init__(self, world, rules: dict, cal: dict, as_of: str | None = None, params: dict | None = None):
        self.world, self.as_of, self.params = world, as_of, params  # params: world ASSUMPTIONS overrides (sweeps)
        self.base = world.baseline_levers(as_of)
        self.rules = rules["rules"]
        self.rules_fixture = rules.get("fixture", False)
        self.cal = cal
        self.prob_date, self.p0 = tariff_end_prob_pct()
        self.hazard = 1 - (1 - self.p0 / 100) ** (1 / 12)
        self.duty_normal = normal_duty()
        self.lost0 = lost_on_price_base()
        self.win0 = win_rate_base_pct()
        self.n_win_draws = len(cal["win_price"]["bootstrap_draws"])
        self.n_lapse_draws = len(cal["lapse"]["bootstrap_draws"])
        self.is_stub = bool(getattr(world, "STUB", False))
        self.pace = float(getattr(world, "ASSUMPTIONS", {}).get("SPEND_MONTHS", 12.0))
        probe = world.simulate(self.base, as_of)
        self.world_nets_spend = bool(probe.get("net_of_spend")) or "sea_spend" in probe.get("components_2y_eur", {})
        # sim/world.py moves the win rate with the surcharge itself (its own OLS slope on the pipeline); applying the
        # calibrated win rule on top would count the price response twice, so it runs only on worlds without one
        self.world_prices_win_rate = not self.is_stub
        # play library (sim/distil.py --library): whole engine plays per announced move; replaces the elicited rules
        self.library = rules.get("library") or None
        self.has_hold_rules = any(r.get("trigger", {}).get("move") == "hold" for r in self.rules) or             bool(self.library and self.library.get("hold"))
        self.openings = ALL_OPENINGS if self.has_hold_rules else INITIAL_ACTIONS
        if self.library:  # every opening whose announced move has plays (incl. library-only moves), nothing else
            self.openings = [(a, p) for a in ALLOC if OPENING_MOVE[a] in self.library for p in PRICE]
        self._opening_path: dict[str, dict] = {}


# ---------- one sampled world (common random numbers: depends on the seed only, never on the plan) ----------
def sample_scenario(ctx: Context, seed: int, exogenous: dict | None = None) -> dict:
    rng = random.Random(seed)
    T = None
    for m in range(1, HORIZON_MONTHS):
        if rng.random() < ctx.hazard:
            T = m
            break
    false_alarm = rng.random() < 0.15
    fa_month = rng.randrange(1, HORIZON_MONTHS)
    prob = []
    p = ctx.p0
    for m in range(HORIZON_MONTHS):
        p = min(65.0, max(5.0, p + rng.gauss(0, 3)))
        v = p
        if T is not None and m < T:
            v = p + (92 - p) * max(0.0, 1 - (T - m) / 3)
        if T is not None and m >= T:
            v = 100.0
        if false_alarm and T is None and fa_month <= m < fa_month + 2:
            v = max(v, 72.0)
        prob.append(min(100.0, max(0.0, v + rng.gauss(0, 3))))
    fired = {r["id"]: (rng.random() < r["p"]) if isinstance(r["p"], (int, float)) else True for r in ctx.rules}
    sc = {"seed": seed, "tariff_end_month": T, "prob": prob, "fired": fired,
          "win_draw": rng.randrange(ctx.n_win_draws), "lapse_draw": rng.randrange(ctx.n_lapse_draws),
          "lapse_u": [rng.random() for _ in range(8)],
          "noise": {k: [rng.gauss(0, s) for _ in range(HORIZON_MONTHS)] for k, s in
                    (("brno", 15.0), ("renewal", 2.0), ("lost", 6.0))}}
    if ctx.library:  # drawn last, so every earlier draw (and every result without a library) is unchanged
        sc["play_u"] = {mv: rng.random() for mv in sorted(ctx.library)}
    if exogenous:  # held-out test only: a fixed exogenous path replaces the sampled one
        sc.update(exogenous)
    return sc


# ---------- plan -> lever timeline ----------
def plan_timeline(decisions: list[tuple[int, str, str]], pace_months: float = 12.0) -> dict:
    """decisions: [(month, budget_action_or_alloc, price_action)], month 0 first.
    Spend levers carry the COMMITTED total per market in EUR M (contract unit "EUR M over the horizon"; sim/world.py
    spends a committed total at total/pace per month until it is used up). Spending here mirrors that schedule, so a
    checkpoint shift moves only the unspent budget: the market losing it is capped at what it has spent, the market
    gaining it gets the rest. The whole plan never spends more than BUDGET_EUR_M."""
    sea, us, sur, prot = [0.0] * HORIZON_MONTHS, [0.0] * HORIZON_MONTHS, [0.0] * HORIZON_MONTHS, [0.0] * HORIZON_MONTHS
    c = {"sea": 0.0, "us": 0.0}  # committed totals, EUR M
    done = {"sea": 0.0, "us": 0.0}  # spent so far, EUR M
    cur_price = PRICE["hold"]
    alloc_label = "none"
    dec = {m: (b, p) for m, b, p in decisions}
    for m in range(HORIZON_MONTHS):
        if m in dec:
            b, p = dec[m]
            free = max(0.0, BUDGET_EUR_M - done["sea"] - done["us"])
            if m == 0:
                c["sea"], c["us"] = BUDGET_EUR_M * ALLOC[b][0], BUDGET_EUR_M * ALLOC[b][1]
                alloc_label = ALLOC_LABEL[b]
            elif b == "to_us":
                c["sea"], c["us"], alloc_label = done["sea"], done["us"] + free, "us"
            elif b == "to_sea":
                c["sea"], c["us"], alloc_label = done["sea"] + free, done["us"], "sea"
            elif b == "split":
                c["sea"], c["us"], alloc_label = done["sea"] + free / 2, done["us"] + free / 2, "split"
            if p != "keep":
                cur_price = PRICE[p]
        for k in ("sea", "us"):
            done[k] += max(0.0, min(c[k] / pace_months, c[k] - done[k]))
        sea[m], us[m] = c["sea"], c["us"]
        sur[m], prot[m] = cur_price[0], float(cur_price[1])
    return {"sea": sea, "us": us, "surcharge": sur, "protect": prot, "spend_eur_m": done["sea"] + done["us"],
            "alloc": alloc_label, "price": next((k for k, v in PRICE.items() if v == cur_price), "hold"),
            "opening": dec[0][0] if 0 in dec else "wait"}


OPENING_MOVE = {"sea_all_in": "sea-all-in", "us_all_in": "us-all-in", "split": "split", "staged": "staged",
                "wait": "hold", "sea_all_in_defend": "sea-all-in-defend"}
LIB_K = 3  # nearest plays (by allocation path) among which a rollout samples one


def library_play(ctx: Context, sc: dict, pt: dict, exclude: str | None = None) -> dict:
    """The engine play whose reactions this rollout uses. Conditioning: actors react to the ANNOUNCED move, so the play
    comes from that move's plays; among them, the LIB_K whose allocation actually in force (committed SEA and US totals
    by month, incl. the company's own reallocations during play) is closest to the allocation the OPENING commits
    (L1 distance over the 24 months); one of those is drawn with the scenario's own uniform (common random numbers).
    The draw is fixed at the opening: a later checkpoint move cannot re-draw the reactions. (Freeze 5 matched the
    plan's whole path instead; the sensitivity red-team showed a switching plan then won by escaping a bad draw.)"""
    mv = OPENING_MOVE[pt["opening"]]
    if pt["opening"] not in ctx._opening_path:
        ctx._opening_path[pt["opening"]] = plan_timeline([(0, pt["opening"], "hold")], ctx.pace)
    p0 = ctx._opening_path[pt["opening"]]
    plays = [p for p in ctx.library.get(mv, []) if p["run_id"] != exclude]
    near = sorted(plays, key=lambda p: (sum(abs(a - b) for a, b in zip(p["committed_sea"], p0["sea"])) +
                                        sum(abs(a - b) for a, b in zip(p["committed_us"], p0["us"])), p["seed"] or 0))
    near = near[:LIB_K]
    return near[min(len(near) - 1, int(sc["play_u"][mv] * len(near)))]


def levers_for(ctx: Context, sc: dict, pt: dict) -> tuple[dict, dict]:
    lv = {k: list(v) for k, v in ctx.base.items()}
    lv["sea_spend_eur_m"] = [a + b for a, b in zip(lv["sea_spend_eur_m"], pt["sea"])]
    lv["us_spend_eur_m"] = [a + b for a, b in zip(lv["us_spend_eur_m"], pt["us"])]
    lv["us_separator_surcharge_pct"] = [a + b for a, b in zip(lv["us_separator_surcharge_pct"], pt["surcharge"])]
    lv["us_price_protection_accounts"] = [a + b for a, b in zip(lv["us_price_protection_accounts"], pt["protect"])]
    T = sc["tariff_end_month"]
    if T is not None:
        for m in range(T, HORIZON_MONTHS):
            lv["us_duty_pumps_pct"][m] = ctx.duty_normal["pumps"]
            lv["us_duty_process_pct"][m] = ctx.duty_normal["process"]
    drivers = {}
    if ctx.library:
        for lever, prof in library_play(ctx, sc, pt)["contrib"].items():
            lv[lever] = [a + b for a, b in zip(lv[lever], prof)]
    for r in ctx.rules:
        if ctx.library and r["source"] == "elicited":
            continue  # the sampled play carries the reactions
        if not sc["fired"][r["id"]]:
            continue
        if r["source"] == "elicited":
            mv = r["trigger"].get("move")
            if mv not in MOVE_MARKET:
                continue
            share = (pt["sea"], pt["us"], [max(0.0, BUDGET_EUR_M - a - b) for a, b in zip(pt["sea"], pt["us"])])[MOVE_MARKET[mv]]
            first = next((m for m in range(HORIZON_MONTHS) if share[m] > 0), None)
            if first is None:
                continue
            prof = r.get("profile")
            if prof:  # world v2.2: the actor's 24-month contribution (a level, latest wins), shifted to the market's start
                for m in range(first, HORIZON_MONTHS):
                    lv[r["lever"]][m] += prof[m - first] * min(1.0, share[m] / BUDGET_EUR_M)
            else:
                for m in range(first + r["start_month"], HORIZON_MONTHS):
                    lv[r["lever"]][m] += r["change"] * min(1.0, share[m] / BUDGET_EUR_M)
            drivers[r["id"]] = True
        elif r["id"] == "cal-us-win-vs-separator-surcharge" and not ctx.world_prices_win_rate:
            b = ctx.cal["win_price"]["bootstrap_draws"][sc["win_draw"]]
            fa = r["model"]["features_at"]
            z0 = b[0] + b[1] * fa["price_vs_local_idx"] + b[2] * fa["seg_water_utility"] + b[3] * fa["pl_process_pumps"] \
                + b[4] * fa["pl_separators"]
            share = r["model"]["separator_value_share"]
            for m in range(HORIZON_MONTHS):
                d = pt["surcharge"][m]
                if d:  # a d% surcharge moves the price index by idx * d / 100 points (the index includes the surcharge)
                    lv["us_win_rate_pct"][m] += 100 * share * (_sig(z0 + b[1] * fa["price_vs_local_idx"] * d / 100)
                                                               - _sig(z0))
        elif r["id"] == "cal-us-service-lapse-after-discount-request":
            start = next((m for m in range(HORIZON_MONTHS) if pt["surcharge"][m] > 0 and pt["protect"][m] == 0), None)
            if start is None:
                continue
            b = ctx.cal["lapse"]["bootstrap_draws"][sc["lapse_draw"]]
            lapses = 0
            for i, v in enumerate(sorted(r["model"]["requester_annual_value_eur"].values())):
                p_req = _sig(b[0] + b[1] + b[2] * v / 1e5)
                lapses += sc["lapse_u"][i] < p_req
            if lapses:
                for m in range(start + r["start_month"], HORIZON_MONTHS):
                    lv["us_service_renewal_rate_pct"][m] -= 100 * lapses / r["model"]["n_contracts"]
            drivers[r["id"]] = lapses
    if hasattr(ctx.world, "clamp_levers"):  # world v2.2: every lever level held inside its data bounds
        lv, _ = ctx.world.clamp_levers(lv, ctx.as_of)
    return lv, drivers


def signals(ctx: Context, sc: dict, lv: dict, t: int) -> dict:
    m = t - 1
    dwin = lv["us_win_rate_pct"][m] - ctx.base["us_win_rate_pct"][m]
    l0 = 1 - ctx.win0 / 100
    dl = max(-l0 + 1e-6, -dwin / 100)
    lost = 100 * (ctx.lost0 / 100 * l0 + dl) / (l0 + dl) + sc["noise"]["lost"][m]
    return {"prob": sc["prob"][m], "duty": lv["us_duty_pumps_pct"][m],
            "brno": lv["brno_us_hours_week"][m] + sc["noise"]["brno"][m],
            "renewal": lv["us_service_renewal_rate_pct"][m] + sc["noise"]["renewal"][m], "lost": lost}


def state_key(t: int, pt: dict, sig: dict) -> str:
    b = {k: bucket(k, v) for k, v in sig.items()}
    return f"t{t}|{pt['alloc']}|{pt['price']}|p{b['prob']}|d{b['duty']}|b{b['brno']}|r{b['renewal']}|l{b['lost']}"


def rollout(ctx: Context, sc: dict, choose, record: bool = False) -> dict:
    """choose(t, key, sig) -> action; t = 0 returns an INITIAL_ACTIONS item, t in CHECKPOINTS a CHECK_ACTIONS item."""
    a0 = choose(0, "t0", {})
    decisions = [(0, a0[0], a0[1])]
    trace = [{"month": 0, "action": list(a0)}]
    for t in CHECKPOINTS:
        pt = plan_timeline(decisions, ctx.pace)
        lv, _ = levers_for(ctx, sc, pt)
        sig = signals(ctx, sc, lv, t)
        key = state_key(t, pt, sig)
        a = choose(t, key, sig)
        decisions.append((t, a[0], a[1]))
        trace.append({"month": t, "state": key, "action": list(a),
                      "signals": {k: round(v, 1) for k, v in sig.items()} if record else None})
    pt = plan_timeline(decisions, ctx.pace)
    lv, drivers = levers_for(ctx, sc, pt)
    res = ctx.world.simulate(lv, ctx.as_of, ctx.params) if ctx.params else ctx.world.simulate(lv, ctx.as_of)
    gm = res["gross_margin_2y_eur"]
    spend = pt["spend_eur_m"] * 1e6
    # sim/world.py already subtracts the spearhead spend (components "sea_spend"/"us_spend"); the stub does not
    value = gm if ctx.world_nets_spend else gm - spend
    out = {"value_eur": value, "gross_margin_2y_eur": gm, "spend_eur": spend, "trace": trace,
           "tariff_end_month": sc["tariff_end_month"], "stub": bool(res.get("stub"))}
    if record:
        out["drivers"] = drivers
    return out


# ---------- search ----------
def q_learn(ctx: Context, episodes: int, seed0: int = 0, eps_floor: float = 0.1) -> dict:
    q: dict[str, dict[str, list[float]]] = {}  # key -> action -> [mean value, visits]
    rng = random.Random(10_000 + seed0)
    eps_now = [1.0]

    def pick(key: str, acts: list) -> tuple:
        row = q.setdefault(key, {})
        if rng.random() < eps_now[0] or not row:
            return rng.choice(acts)
        return max(acts, key=lambda a: row.get("|".join(a), [-1e18, 0])[0])

    for ep in range(episodes):
        eps_now[0] = max(eps_floor, 1 - ep / (0.6 * episodes))
        sc = sample_scenario(ctx, seed0 + ep)
        r = rollout(ctx, sc, lambda t, key, sig: pick(key, ctx.openings if t == 0 else CHECK_ACTIONS))
        g = r["value_eur"] / 1e6
        # backward Q-learning update: the last decision learns from the realised margin; an earlier decision learns
        # from the best known action value at the state it led to (once that state has enough visits), else from g
        target = g
        for step in reversed(r["trace"]):
            key = step.get("state", "t0")
            a = "|".join(step["action"])
            cell = q.setdefault(key, {}).setdefault(a, [0.0, 0, 0.0])  # [mean, visits, sum sq. dev] (Welford)
            cell[1] += 1
            d0 = target - cell[0]
            cell[0] += d0 / cell[1]
            cell[2] += d0 * (target - cell[0])
            row = q[key]
            ok = [v[0] for v in row.values() if v[1] >= BOOTSTRAP_MIN_VISITS]
            target = max(ok) if ok else g
    return q


def backward_search(ctx: Context, n: int, seed0: int = TRAIN_SEED0, z: float = GREEDY_Z,
                    min_visits: int = BACKWARD_MIN_VISITS) -> tuple[dict, dict]:
    """Tabular Q by backward induction with common random numbers (fitted Monte Carlo policy iteration).
    Stage t6, then t3: on n sampled worlds, reach the checkpoint by random earlier actions, then play EVERY action there
    on the same world (later checkpoints follow the policy already fitted). Q(s, a) - Q(s, keep) is estimated from
    paired differences, so the world's own spread cancels; a state switches away from keep only when the advantage's
    lower bound (mean - z s.e.) is above zero. Stage t0: every opening, followed by the fitted checkpoint policy, on the
    same n worlds; the best mean wins. Returns (plan, per-stage stats)."""
    plan: dict = {}
    stats = {}
    keep = ("keep", "keep")
    for stage in reversed(CHECKPOINTS):
        adv: dict[str, dict[str, list[float]]] = {}
        for i in range(n):
            sc = sample_scenario(ctx, seed0 + (CHECKPOINTS.index(stage) + 1) * n + i)
            rng = random.Random(sc["seed"] * 7 + stage)
            pre = {0: rng.choice(ctx.openings)}
            for t in CHECKPOINTS:
                if t < stage:
                    pre[t] = rng.choice(CHECK_ACTIONS)
            seen_key = {}

            def make(forced):
                def choose(t, key, sig):
                    if t < stage or t == 0:
                        return pre[t]
                    if t == stage:
                        seen_key["k"] = key
                        return forced
                    return tuple(plan[key]["action"]) if key in plan else keep
                return choose
            base = rollout(ctx, sc, make(keep))["value_eur"] / 1e6
            key = seen_key["k"]
            row = adv.setdefault(key, {})
            for a in CHECK_ACTIONS:
                if a == keep:
                    continue
                d = rollout(ctx, sc, make(a))["value_eur"] / 1e6 - base
                cell = row.setdefault("|".join(a), [0.0, 0, 0.0])
                cell[1] += 1
                d0 = d - cell[0]
                cell[0] += d0 / cell[1]
                cell[2] += d0 * (d - cell[0])
        switched = 0
        for key, row in adv.items():
            ok = {a: v for a, v in row.items() if v[1] >= min_visits}
            if not ok:
                continue
            best = max(ok, key=lambda a: _lcb(ok[a], z))
            if _lcb(ok[best], z) > 0:
                plan[key] = {"action": best.split("|"), "q_eur_m": round(ok[best][0], 3),
                             "lcb_eur_m": round(_lcb(ok[best], z), 3), "visits": ok[best][1], "vs": "keep"}
                switched += 1
        stats[f"t{stage}"] = {"worlds": n, "states": len(adv), "states_switching_from_keep": switched}
    # stage t0
    sums = {a: 0.0 for a in ctx.openings}
    for i in range(n):
        sc = sample_scenario(ctx, seed0 + i)
        for a0 in ctx.openings:
            def choose(t, key, sig, a0=a0):
                if t == 0:
                    return a0
                return tuple(plan[key]["action"]) if key in plan else keep
            sums[a0] += rollout(ctx, sc, choose)["value_eur"] / 1e6
    best0 = max(sums, key=lambda a: sums[a])
    plan["t0"] = {"action": list(best0), "q_eur_m": round(sums[best0] / n, 3), "visits": n}
    stats["t0"] = {"worlds": n, "q_eur_m": {"/".join(a): round(v / n, 3) for a, v in sums.items()}}
    return plan, stats


def _lcb(v: list, z: float) -> float:
    n = v[1]
    sd = math.sqrt(v[2] / (n - 1)) if n > 1 else 1e9
    return v[0] - z * sd / math.sqrt(n)


def greedy(q: dict, min_visits: int = GREEDY_MIN_VISITS, z: float = GREEDY_Z) -> dict:
    """The contingent plan: one action per state, chosen by a pessimistic value (mean - z standard errors) among
    actions tried at least min_visits times, so a lucky action seen a few times does not win on noise. A checkpoint
    state where no action qualifies is left out of the plan (the chooser then keeps the current course)."""
    plan = {}
    for key, row in q.items():
        ok = {a: v for a, v in row.items() if v[1] >= min_visits}
        if ok:
            best = max(ok, key=lambda a: _lcb(ok[a], z))
            plan[key] = {"action": best.split("|"), "q_eur_m": round(ok[best][0], 3),
                         "lcb_eur_m": round(_lcb(ok[best], z), 3), "visits": sum(v[1] for v in row.values())}
    return plan


def select(ctx: Context, learned: dict, n: int, seed0: int = VALIDATION_SEED0, best_fixed: dict | None = None) -> tuple[dict, dict]:
    """Model selection on validation seeds (disjoint from training and evaluation): the learned contingent plans
    against every fixed opening held to the end. The search keeps whichever earns most, so the frozen policy is never
    worse in-model than a plan it could have written down without the checkpoints."""
    cands = {"contingent:" + k: p for k, p in learned.items()}
    for a0 in ctx.openings:
        cands["fixed:" + "/".join(a0)] = {"t0": {"action": list(a0), "q_eur_m": None, "visits": 0}, "_fixed": True}
    if best_fixed is not None:
        cands["fixed:best_grid"] = best_fixed
    ev = evaluate(ctx, {k: plan_chooser(p) for k, p in cands.items()}, n, seed0)
    best = max(ev, key=lambda k: ev[k]["mean_eur"])
    table_ = {k: {"mean_eur": v["mean_eur"], "p10_eur": v["p10_eur"]} for k, v in ev.items()}
    return cands[best], {"chosen": best, "n": n, "seeds": f"{seed0}..", "candidates": table_}


def plan_chooser(plan: dict):
    fixed_plan = plan.get("_fixed", False)
    open_loop = plan.get("_open_loop")  # {"3": action, "6": action}: a fixed plan with scheduled (blind) changes

    def choose(t, key, sig):
        if t == 0:
            return tuple(plan["t0"]["action"]) if "t0" in plan else ("sea_all_in", "hold")
        if open_loop:
            return tuple(open_loop[str(t)])
        if not fixed_plan and key in plan:
            return tuple(plan[key]["action"])
        return ("keep", "keep")
    return choose


def fixed(a0: tuple, revisit: bool = False):
    """A fixed plan. revisit=True adds the proposal's own trigger: 'revisit if US duty on pumps falls below 5%'
    (decisions.csv#spearhead-southeast-asia), read here as moving the remaining budget to the US at a checkpoint."""
    def choose(t, key, sig):
        if t == 0:
            return a0
        if revisit and sig.get("duty", 99) < 5:
            return ("to_us", "keep")
        return ("keep", "keep")
    return choose


def open_loop_plan(a0, a3, a6) -> dict:
    return {"t0": {"action": list(a0), "q_eur_m": None, "visits": 0}, "_open_loop": {"3": list(a3), "6": list(a6)}}


def best_fixed_search(ctx: Context, n_screen: int, n_val: int, top: int = 8, seed0: int = TRAIN_SEED0) -> tuple[dict, dict]:
    """The best fixed (non-contingent) plan: a grid over the same actions, played blind to the signals. Grid: every
    opening x every month-3 action x every month-6 budget action (12 or 15 openings x 16 x 4 = 768 or 960 plans), screened on n_screen
    training worlds, the top ones re-scored on the validation worlds (common random numbers throughout)."""
    grid = [(a0, a3, (b6, "keep")) for a0 in ctx.openings for a3 in CHECK_ACTIONS for b6 in BUDGET_ACTIONS]
    scores = [0.0] * len(grid)
    for i in range(n_screen):
        sc = sample_scenario(ctx, seed0 + SCREEN_SEED_OFFSET + i)
        for j, g in enumerate(grid):
            scores[j] += rollout(ctx, sc, plan_chooser(open_loop_plan(*g)))["value_eur"] / 1e6
    order = sorted(range(len(grid)), key=lambda j: -scores[j])[:top]
    cands = {" > ".join("/".join(a) for a in grid[j]): open_loop_plan(*grid[j]) for j in order}
    ev = evaluate(ctx, {k: plan_chooser(p) for k, p in cands.items()}, n_val, VALIDATION_SEED0)
    best = max(ev, key=lambda k: ev[k]["mean_eur"])
    return cands[best], {"grid_size": len(grid), "screen_worlds": n_screen, "validation_worlds": n_val, "chosen": best,
                         "top_on_validation": {k: v["mean_eur"] for k, v in ev.items()}}


def reached_states(ctx: Context, plan: dict, n: int = 300, seed0: int = VALIDATION_SEED0) -> dict[str, int]:
    """How often the plan itself reaches each checkpoint state (validation worlds), so the rendering shows the rules
    the plan actually uses, not rules for states only random exploration reached."""
    seen: dict[str, int] = {}
    ch = plan_chooser(plan)
    for i in range(n):
        for st in rollout(ctx, sample_scenario(ctx, seed0 + i), ch)["trace"][1:]:
            seen[st["state"]] = seen.get(st["state"], 0) + 1
    return seen


def render(plan: dict, top: int = 3, reached: dict | None = None) -> list[str]:
    """A few plain lines for the pitch: the opening, then the checkpoint states where the plan changes course (the
    ones the plan reaches most often, when `reached` is given), each signal bucket written out as its threshold range."""
    names = {"p": ("tariff-end probability", ["< 40%", "40-70%", ">= 70%"]), "d": ("US pump duty", [">= 12%", "6-12%", "< 6%"]),
             "b": ("Brno US hours", [">= 400 h/wk", "300-400 h/wk", "< 300 h/wk"]),
             "r": ("US renewal rate", [">= 90%", "80-90%", "< 80%"]), "l": ("lost-on-price share", ["< 40%", ">= 40%"])}
    t0 = plan.get("t0", {}).get("action")
    lines = [f"Month 0: {t0[0].replace('_', ' ')}, US separator price {t0[1]}." if t0 else "Month 0: (none)"]
    if plan.get("_open_loop"):
        for t, a in sorted(plan["_open_loop"].items()):
            lines.append(f"Month {t}: {a[0]} budget, {a[1]} price, whatever the signals say (fixed plan).")
        return lines
    moves = sorted(((k, v) for k, v in plan.items() if k.startswith("t") and k != "t0" and v["action"] != ["keep", "keep"]
                    and (reached is None or reached.get(k))),
                   key=lambda kv: -(reached[kv[0]] if reached else kv[1]["visits"]))
    for key, v in moves[:top]:
        parts = key.split("|")
        conds = [f"{names[x[0]][0]} {names[x[0]][1][int(x[1:])]}" for x in parts[3:]]
        lines.append(f"Month {parts[0][1:]} (budget in {parts[1]}, price {parts[2]}): if " + ", ".join(conds)
                     + f", then budget {v['action'][0]}, price {v['action'][1]} (Q {v['q_eur_m']:+.2f}M"
                     + (" vs keep" if v.get("vs") == "keep" else "") + f", {v['visits']} training visits"
                     + (f", reached in {reached[key]} of the plan's worlds" if reached else "") + ").")
    if not moves:
        lines.append("Months 3 and 6: keep course in every state the plan reaches (no switch cleared its lower bound"
                     + (f"; {sum(1 for k, v in plan.items() if k.startswith('t') and k != 't0' and v['action'] != ['keep', 'keep'])}"
                        " switch rules exist only for states off this plan's path)." if reached is not None else ")."))
    return lines


def _pct(vals: list[float], q: float) -> float:
    s = sorted(vals)
    i = q * (len(s) - 1)
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return s[lo] + (s[hi] - s[lo]) * (i - lo)


def evaluate(ctx: Context, plans: dict, n: int, seed0: int = EVAL_SEED0, exogenous: dict | None = None) -> dict:
    vals = {k: [] for k in plans}
    first_actions = {k: {} for k in plans}
    for i in range(n):
        sc = sample_scenario(ctx, seed0 + i, exogenous)  # common random numbers: same scenario for every plan
        for k, ch in plans.items():
            r = rollout(ctx, sc, ch)
            vals[k].append(r["value_eur"])
            tr = " > ".join("/".join(s["action"]) for s in r["trace"])
            first_actions[k][tr] = first_actions[k].get(tr, 0) + 1
    out = {}
    for k, v in vals.items():
        row = {"mean_eur": round(sum(v) / n), "p10_eur": round(_pct(v, 0.1)), "p90_eur": round(_pct(v, 0.9)), "n": n,
               "top_paths": sorted(first_actions[k].items(), key=lambda kv: -kv[1])[:5]}
        for refname in ("proposal", "best_fixed", "hold", "split"):
            ref = vals.get(refname)
            if ref is None or k == refname:
                continue
            d = [a - b for a, b in zip(v, ref)]
            md = sum(d) / n
            sd = math.sqrt(sum((x - md) ** 2 for x in d) / max(1, n - 1))
            row[f"vs_{refname}_mean_eur"] = round(md)
            row[f"vs_{refname}_ci90_eur"] = [round(md - 1.645 * sd / math.sqrt(n)), round(md + 1.645 * sd / math.sqrt(n))]
            row[f"p_beats_{refname}"] = round(sum(x > 0 for x in d) / n, 3)
        if k in ("policy", "proposal", "hold", "best_fixed", "split"):
            row["values_eur"] = [round(x) for x in v]  # per-world values (held-out disclosure, sensitivity)
        out[k] = row
    return out


def greedy_m0_revisit(plan: dict):
    """Ladder row: the policy's month-0 action only, then the proposal's fixed revisit trigger (no learned checkpoints)."""
    return fixed(tuple(plan["t0"]["action"]), revisit=True)


def comparison_plans(plan: dict | None, extra: dict | None = None) -> dict:
    plans = {}
    if plan is not None:
        plans["policy"] = plan_chooser(plan)
        plans["greedy_m0_plus_revisit"] = greedy_m0_revisit(plan)
    for k, p in (extra or {}).items():
        plans[k] = plan_chooser(p)
    plans.update({"proposal": fixed(("sea_all_in", "hold")),
                  "proposal_with_revisit": fixed(("sea_all_in", "hold"), revisit=True),
                  "hold": fixed(("wait", "hold")),
                  "staged": fixed(("staged", "hold")),
                  "us_all_in": fixed(("us_all_in", "hold")),
                  "split": fixed(("split", "hold")),
                  "sea_all_in_surcharge": fixed(("sea_all_in", "surcharge")),
                  "sea_all_in_protect": fixed(("sea_all_in", "protect")),
                  "sea_all_in_defend": fixed(("sea_all_in_defend", "hold"))})
    return plans


def describe(plan: dict, top: int = 12) -> dict:
    t0 = plan.get("t0", {})
    checks = sorted(((k, v) for k, v in plan.items() if k.startswith("t") and k != "t0"), key=lambda kv: -kv[1]["visits"])
    return {"fixed": bool(plan.get("_fixed")), "month_0": t0.get("action"), "month_0_q_eur_m": t0.get("q_eur_m"),
            "checkpoint_rules_most_visited": [{"state": k, "do": v["action"], "q_eur_m": v["q_eur_m"],
                                               "visits": v["visits"]} for k, v in checks[:top]],
            "n_states": len(plan)}


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_world(name: str):
    return importlib.import_module(name)


def main(argv: list[str]) -> int:
    o = {"--world": "sim.world", "--episodes": "20000", "--eval": "2000", "--rules": str(RULES),
         "--calibration": str(CAL), "--run-id": "pol-dev", "--seed": "0", "--val": "500",
         "--search": "both", "--worlds": "1500", "--screen": "40"}
    flags = {a for a in argv if a == "--freeze"}
    it = iter([a for a in argv if a not in flags])
    for a in it:
        o[a] = next(it)
    if not o["--run-id"].startswith("pol-"):
        raise SystemExit("run ids of this lane start with pol- (sim.contract.RUN_PREFIX)")
    if o["--world"].startswith("tests."):
        sys.path.insert(0, str(ROOT))
    world = load_world(o["--world"])
    world_sha_at_start = sha256_file(Path(world.__file__))  # the code that was imported (other lanes edit in parallel)
    rules = json.loads(Path(o["--rules"]).read_text(encoding="utf-8"))
    cal = json.loads(Path(o["--calibration"]).read_text(encoding="utf-8"))
    ctx = Context(world, rules, cal)
    if int(o["--episodes"]) > VALIDATION_SEED0:
        raise SystemExit("episodes must stay below the validation seed range")
    learned, search_stats = {}, {}
    if o["--search"] in ("qlearn", "both"):
        learned["qlearn"] = greedy(q_learn(ctx, int(o["--episodes"]), TRAIN_SEED0 + int(o["--seed"])))
    if o["--search"] in ("backward", "both"):
        if 3 * int(o["--worlds"]) > VALIDATION_SEED0:
            raise SystemExit("worlds must stay below a third of the validation seed range")
        learned["backward"], search_stats["backward"] = backward_search(ctx, int(o["--worlds"]),
                                                                         TRAIN_SEED0 + int(o["--seed"]))
    best_fixed, search_stats["best_fixed"] = best_fixed_search(ctx, int(o["--screen"]), int(o["--val"]))
    plan, selection = select(ctx, learned, int(o["--val"]), best_fixed=best_fixed)
    extra = {f"q_plan_{k}": v for k, v in learned.items()}
    extra["best_fixed"] = best_fixed
    rows = {k: v for k, v in comparison_plans(plan, extra).items()
            if k != "sea_all_in_defend" or ("sea_all_in_defend", "hold") in ctx.openings}
    ev = evaluate(ctx, rows, int(o["--eval"]), EVAL_SEED0)
    for k, v in learned.items():
        print(f"q_plan_{k}: checkpoint states {sum(1 for s_ in v if s_ != 't0')}, visits per state "
              f"{sorted((x['visits'] for s_, x in v.items() if s_ != 't0'), reverse=True)[:10]} ...")
    probe = rollout(ctx, sample_scenario(ctx, 0), plan_chooser(plan))
    rep = {"run_id": o["--run-id"], "world": o["--world"], "world_is_stub": probe["stub"] or "stub" in o["--world"],
           "rules_fixture": ctx.rules_fixture, "episodes": int(o["--episodes"]), "eval_rollouts": int(o["--eval"]),
           "seeds": {"train": f"{TRAIN_SEED0}..{TRAIN_SEED0 + max(int(o['--episodes']), 3 * int(o['--worlds'])) - 1}",
                     "validation": f"{VALIDATION_SEED0}..", "eval": f"{EVAL_SEED0}.."},
           "search": o["--search"], "worlds_per_stage": int(o["--worlds"]), "search_stats": search_stats,
           "selection": selection,
           "tariff_end_prob_pct_as_of": [ctx.prob_date, ctx.p0], "monthly_hazard": round(ctx.hazard, 5),
           "duty_if_tariffs_end": ctx.duty_normal, "objective": "2-year gross margin minus spearhead spend (EUR)",
           "inputs_sha256": {"rules": sha256_file(Path(o["--rules"])), "calibration": sha256_file(Path(o["--calibration"]))},
           "plan": describe(plan), "readable": render(plan, reached=reached_states(ctx, plan)),
           "policy_is_contingent": selection["chosen"].startswith("contingent"),
           "verdict": verdict(ev), "learned_plans": {k: describe(v) for k, v in learned.items()},
           "comparison": {k: {kk: vv for kk, vv in v.items() if kk != "values_eur"} for k, v in ev.items()}}
    out = ROOT / "runs" / o["--run-id"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "policy.json").write_text(json.dumps({"plan": plan, "learned_contingent_plan": learned, "selection": selection,
                                                 "config": {k: o[k] for k in o}}, indent=1), encoding="utf-8")
    (out / "report.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
    if flags and sha256_file(Path(world.__file__)) != world_sha_at_start:
        print(f"NOT FROZEN: {world.__file__} changed while the search ran; rerun on a stable world model")
        flags = set()
    if flags:
        frozen = {"plan": plan, "best_fixed": best_fixed, "selection": selection, "config": {k: o[k] for k in o}, "source_run": o["--run-id"],
                  "world_is_stub": rep["world_is_stub"], "rules_fixture": rep["rules_fixture"],
                  "policy_py_sha256": sha256_file(Path(__file__)), "inputs_sha256": rep["inputs_sha256"],
                  "world_file": str(Path(world.__file__).resolve().relative_to(ROOT)),
                  "world_file_sha256": world_sha_at_start}
        (ROOT / "runs/pol-frozen.json").write_text(json.dumps(frozen, indent=1), encoding="utf-8")
    print(json.dumps({k: rep[k] for k in ("run_id", "world", "world_is_stub", "rules_fixture", "policy_is_contingent",
                                          "verdict", "readable")}, indent=1))
    print("selection:", selection["chosen"], "| best fixed:", search_stats["best_fixed"]["chosen"])
    print_table(ev)
    return 0


def verdict(ev: dict) -> dict:
    """Plain answers: does the policy beat the proposal, and the best fixed plan (where contingency shows)?"""
    out = {}
    for k in [x for x in ev if x == "policy" or x.startswith("q_plan_")]:
        r = ev[k]
        out[k] = {"beats_proposal": r.get("vs_proposal_ci90_eur", [0])[0] > 0,
                  "beats_split": r.get("vs_split_ci90_eur", [0])[0] > 0,
                  "vs_split_mean_eur": r.get("vs_split_mean_eur"), "vs_split_ci90_eur": r.get("vs_split_ci90_eur"),
                  "beats_best_fixed": r.get("vs_best_fixed_ci90_eur", [0])[0] > 0,
                  "vs_best_fixed_mean_eur": r.get("vs_best_fixed_mean_eur"),
                  "vs_best_fixed_ci90_eur": r.get("vs_best_fixed_ci90_eur")}
    return out


def print_table(ev: dict) -> None:
    for k, v in ev.items():
        line = f"{k:24s} E={v['mean_eur']/1e6:8.3f}M  P10={v['p10_eur']/1e6:8.3f}M  P90={v['p90_eur']/1e6:8.3f}M"
        for ref in ("hold", "proposal", "best_fixed", "split"):
            if f"vs_{ref}_mean_eur" in v:
                ci = v[f"vs_{ref}_ci90_eur"]
                line += f"  vs {ref} {v[f'vs_{ref}_mean_eur']/1e6:+.3f}M [{ci[0]/1e6:+.3f},{ci[1]/1e6:+.3f}]"
        print(line)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
