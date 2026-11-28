"""Compare the alternatives under common random numbers: same seeds, same actors, same rounds, only the move changes.

Per move: the debrief findings, which items of the frozen answer key its plays face (eval/score.py, judge only; the
key is never shown to the simulator), the recurring responses per actor (eval/ensemble.py clustering), and, when
the transcripts carry `world` / `waterfall` (sim/contract.py), the two-year gross margin per round. Then one LLM call
writes "how to strengthen each" from the debriefs, citing finding and strengthen ids; uncited or unknown ids are
dropped and counted.

Run ids: cmp-<move>-s<seed>. Usage:
  python -I eval/compare.py --moves sea-all-in,us-all-in,split,staged --n 3 --rounds 3 [--workers 4] [--no-score] [--rerun]
  --typed runs typed plays (actors emit lever effects, the engine prices each round; run ids end in -typed).
  --seeds 1,3,4 picks explicit seeds instead of 1..n (e.g. to keep a full common-random-numbers set when one play failed).
Writes runs/cmp-summary/summary-n<n>-r<rounds>.json (or summary-s<seeds>-r<rounds>.json) and .md (the comparison table).
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm  # noqa: E402
from sim.contract import RUN_PREFIX  # noqa: E402
from sim.moves import ALL_MOVES, MOVES  # noqa: E402
from eval import ensemble  # noqa: E402

PRE = RUN_PREFIX["compare"]


def score_plays(plays: list[dict]) -> dict:
    from eval.score import KEY, score
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(lambda t: score(t["debrief"].get("findings", []), t["run_id"]), plays))
    per_item = {k["id"]: 0 for k in KEY["items"]}
    matched = []
    for t, r in zip(plays, res):
        ids = {f.get("id") or f"F{i + 1}" for i, f in enumerate(t["debrief"].get("findings", []))}
        m = sorted({i["key_id"] for i in r["items"] if i.get("finding_id") in ids and i.get("key_id") in per_item})
        matched.append(m)
        for k in m:
            per_item[k] += 1
    return {"per_play": [{"run_id": t["run_id"], "recall": r["recall"], "n_key": r["n_key"], "matched": m}
                         for t, r, m in zip(plays, res, matched)],
            "per_item_plays": per_item, "n_key": len(KEY["items"]), "judge": res[0].get("judge") if res else None}


def strengthen(summaries: dict[str, dict], plays: dict[str, list[dict]]) -> dict:
    """One LLM call: how to strengthen each move, citing debrief ids (<run_id>:F<n> or <run_id>:S<n>)."""
    ctx, valid = {}, set()
    for mid, ts in plays.items():
        rows = []
        for t in ts:
            d = t["debrief"]
            for i, f in enumerate(d.get("findings", [])):
                fid = f"{t['run_id']}:{f.get('id') or f'F{i + 1}'}"
                valid.add(fid)
                rows.append({"id": fid, "finding": f.get("finding", ""), "euro_impact": f.get("euro_impact", "")})
            for i, s in enumerate(d.get("strengthen", [])):
                sid = f"{t['run_id']}:S{i + 1}"
                valid.add(sid)
                rows.append({"id": sid, "strengthen": s})
        top = [{"actor": a["actor_name"], "response": x["label"], "plays": f"{x['count']} of {x['n_plays']}"}
               for a in summaries[mid]["actors"] for x in a["types"][:2]]
        ctx[mid] = {"title": ALL_MOVES[mid]["title"], "move": ALL_MOVES[mid]["text"], "debriefs": rows, "recurring_responses": top}
    msgs = [
        {"role": "system", "content": "You advise a leadership team comparing strategic alternatives that were each "
                                      "rehearsed several times in a war-game. Use only the debriefs given; cite the ids "
                                      "you rely on, exactly as written. Do not invent numbers. Answer with one JSON object only."},
        {"role": "user", "content": f"ALTERNATIVES AND THEIR DEBRIEFS:\n{json.dumps(ctx, ensure_ascii=False)}\n\n"
                                    "For each alternative: its biggest weakness across the plays, then 2 to 4 concrete ways "
                                    "to strengthen it (what to change in the move, at most 30 words each), each citing the "
                                    "debrief ids it rests on. Then one sentence: which alternative holds up best across the "
                                    "plays and why, citing ids.\n"
                                    'JSON: {"moves": {"<move id>": {"biggest_weakness": str, "weakness_cites": [ids], '
                                    '"strengthen": [{"change": str, "cites": [ids]}]}}, "overall": str, "overall_cites": [ids]}'},
    ]
    out = llm.chat_json(msgs, model=llm.CHEAP, seed=0, temperature=0.0, tag="cmp-strengthen", max_tokens=6000)
    invalid = []

    def keep(cs):
        good = [c for c in cs or [] if c in valid]
        invalid.extend(c for c in cs or [] if c not in valid)
        return good
    res = {}
    for mid in plays:
        m = (out.get("moves") or {}).get(mid, {})
        items = [{"change": s.get("change", ""), "cites": keep(s.get("cites"))} for s in m.get("strengthen", [])]
        res[mid] = {"biggest_weakness": m.get("biggest_weakness", ""), "weakness_cites": keep(m.get("weakness_cites")),
                    "strengthen": [s for s in items if s["cites"]],
                    "dropped_uncited": sum(1 for s in items if not s["cites"])}
    return {"moves": res, "overall": out.get("overall", ""), "overall_cites": keep(out.get("overall_cites")),
            "invalid_cites": invalid}


def _last_world(ts: list[dict], key: str) -> list[float]:
    """Last-round world value per play, only when the engine wrote it (sim/contract.py)."""
    out = []
    for t in ts:
        w = t["rounds"][-1].get("world") if t.get("rounds") else None
        if isinstance(w, dict) and isinstance(w.get(key), (int, float)):
            out.append(float(w[key]))
    return out


def _range(v: list[float]) -> str:
    return f"EUR {statistics.median(v) / 1e6:.2f}M [{min(v) / 1e6:.2f}, {max(v) / 1e6:.2f}]" if v else "n/a"


def to_markdown(r: dict) -> str:
    seeds = ", ".join(str(s) for s in r["seeds"])
    L = [f"# Alternatives compared under common random numbers", "",
         f"Each move played on seeds {seeds}, {r['rounds']} rounds, same 8 actors, actor and control model `{r['model']}`. "
         "Only the move changes. Euros come from the deterministic world model when the engine writes it; recall is on the "
         f"frozen answer key (written for the SEA proposal; judge `{r.get('judge')}`). World model at summary time: "
         + ("**STUB (sim/world.py returns zeros); any euro below is not a result**" if r.get("world_model_stub") else "real")
         + ".", "",
         "| Move | Plays | Findings per play | Key items faced (recall per seed) | Key items, plays that face each | "
         "Top recurring responses | 2-year gross margin, last round (median [min, max]) | vs no move, last round |",
         "|---|---|---|---|---|---|---|---|"]
    for mid, m in r["moves"].items():
        sc = m.get("score")
        rec = ", ".join(str(p["recall"]) for p in sc["per_play"]) + f" of {sc['n_key']}" if sc else "not scored"
        items = ", ".join(f"{k} {v}/{len(m['plays'])}" for k, v in sc["per_item_plays"].items() if v) if sc else ""
        top = sorted(((x["count"], a["actor_name"].split(" (")[0], x["label"]) for a in m["summary"]["actors"]
                      for x in a["types"]), key=lambda z: -z[0])[:3]
        tops = "<br>".join(f"{n} of {len(m['plays'])}: {who}: {lab}" for n, who, lab in top)
        eur = _range(m["euro_last_round"]) if m["euro_last_round"] else "n/a (no world field in transcripts)"
        vsn = _range(m.get("euro_vs_no_move_last_round") or []) if m.get("euro_vs_no_move_last_round") else "n/a"
        nf = sum(1 for f in r.get("failed") or [] if f["move_id"] == mid)
        L.append(f"| {mid} | {len(m['plays'])}{f' (+{nf} failed)' if nf else ''} | {m['findings_per_play']:.1f} | {rec} | {items or '-'} | {tops} | {eur} | {vsn} |")
    for f in r.get("failed") or []:
        L += ["", f"**Failed play, left out of the table:** {f['move_id']} seed {f['seed']}: {f['error'][:200]}"]
    st = r.get("strengthen")
    if st:
        L += ["", "## How to strengthen each (one LLM call over the debriefs; every line cites them)", ""]
        for mid, s in st["moves"].items():
            L.append(f"### {mid}: {ALL_MOVES[mid]['title']}")
            L.append(f"- **Biggest weakness:** {s['biggest_weakness']} ({', '.join(s['weakness_cites']) or 'no valid cite'})")
            L += [f"- {x['change']} ({', '.join(x['cites'])})" for x in s["strengthen"]]
            if s["dropped_uncited"]:
                L.append(f"- ({s['dropped_uncited']} suggestion(s) dropped: no valid citation)")
            L.append("")
        L.append(f"**Across the plays:** {st['overall']} ({', '.join(st['overall_cites']) or 'no valid cite'})")
        L.append(f"\nInvalid citations dropped: {len(st['invalid_cites'])}.")
    L += ["", "## Per move: euros per round and recurring findings", ""]
    for mid, m in r["moves"].items():
        L.append(f"### {mid}")
        e = m["summary"]["euros"]
        if e:
            L += [f"- Round {x['round']}: median EUR {x['median'] / 1e6:.2f}M [{x['min'] / 1e6:.2f}, {x['max'] / 1e6:.2f}] over {x['n']} plays"
                  for x in e["per_round"]]
            L += [f"- Driver {d['actor_id']} / {d['lever']}: EUR {d['median_eur'] / 1e6:.2f}M ({d['plays']} plays)" for d in e["top_drivers"][:5]]
        else:
            L.append("- Euros per round: n/a (transcripts carry no `world` field yet)")
        for x in m["summary"]["findings"]["themes"][:6]:
            L.append(f"- Finding in {x['count']} of {x['n_plays']} plays: {x['label']}")
        L.append("")
    return "\n".join(L) + "\n"


# ---------- typed plays: euros paired by seed against the hold reference move ----------

HOLD = "hold"
REF = "sea-all-in"  # the proposal every alternative is compared with, pairwise


def _boot90(v: list[float], n: int = 10000) -> list[float] | None:
    """Bootstrap 90% interval of the mean over seeds (fixed RNG seed, so the summary rebuilds identically)."""
    if len(v) < 2:
        return None
    rng = random.Random(0)
    ms = sorted(statistics.mean(rng.choice(v) for _ in v) for _ in range(n))
    return [round(ms[int(0.05 * n)], 2), round(ms[int(0.95 * n) - 1], 2)]


def _stats(v: list[float]) -> dict:
    return {"n": len(v), "mean": round(statistics.mean(v), 2) if v else None, "min": min(v) if v else None,
            "max": max(v) if v else None, "boot90": _boot90(v), "n_positive": sum(1 for x in v if x > 0)}


def run_checks(t: dict) -> dict:
    """Per run: sim/engine.check_transcript (euro consistency) and eval/trace.py (numbers traced, missing citations)."""
    from sim import engine
    from eval.trace import trace
    tr = trace(t)
    probs = engine.check_transcript(t) if t.get("typed") else []
    return {"run_id": t["run_id"], "traced_pct": tr["traced_pct"], "numbers": tr["numbers"],
            "citations_missing": len(tr["citations_missing"]), "under_90": tr["traced_pct"] < 90,
            "engine_check_problems": probs}


def _drivers(t: dict) -> dict[tuple, float]:
    agg: dict[tuple, float] = {}
    for w in t.get("waterfall") or []:
        k = (w.get("actor_id", "?"), w.get("lever", "?"))
        agg[k] = agg.get(k, 0.0) + float(w.get("eur", 0.0) or 0.0)
    return {k: v for k, v in agg.items() if abs(v) >= 1.0}


def typed_summary(plays: dict[str, list[dict]], seeds: list[int], min_share: float = 0.75) -> dict:
    """move - hold per seed (sim/engine.vs_hold on the recorded final lever states, re-simulated with the current world),
    its spread, the month-23 run-rate, the REV_PER_EUR sweep ranking, each move vs the SEA proposal per seed, and the
    waterfall drivers (actor x lever) that recur in at least min_share of the seeds."""
    from sim import engine
    hold = {t["seed"]: t for t in plays.get(HOLD, [])}
    pairs: dict[str, dict[int, dict]] = {}
    for m, ts in plays.items():
        if m == HOLD:
            continue
        pairs[m] = {t["seed"]: engine.vs_hold(t, hold[t["seed"]]) for t in ts if t["seed"] in hold}
    out = {"hold_runs": {str(s): hold[s]["run_id"] for s in sorted(hold)}, "moves": {}}
    for m, ps in pairs.items():
        sd = sorted(ps)
        if not sd:
            continue
        gm = [ps[s]["move_minus_hold_2y_eur"] for s in sd]
        rr = [ps[s]["run_rate_month_23_total_eur"] for s in sd]
        sweep = {v: [ps[s]["rev_per_eur_sweep"][v] for s in sd] for v in ps[sd[0]]["rev_per_eur_sweep"]}
        out["moves"][m] = {"seeds": sd, "move_minus_hold_2y_eur": dict(zip(map(str, sd), gm)), "gm_stats": _stats(gm),
                           "run_rate_m23_minus_hold_eur": dict(zip(map(str, sd), rr)), "run_rate_stats": _stats(rr),
                           "by_market_2y_mean_eur": {k: round(statistics.mean(ps[s]["by_market_2y_eur"][k] for s in sd), 2)
                                                     for k in ps[sd[0]]["by_market_2y_eur"]},
                           "sweep_mean_eur": {v: round(statistics.mean(x), 2) for v, x in sweep.items()},
                           "sweep_n_positive": {v: sum(1 for y in x if y > 0) for v, x in sweep.items()}}
    # ranking under the sweep (hold = 0 at every value)
    vals = sorted({v for m in out["moves"].values() for v in m["sweep_mean_eur"]}, key=float)
    rank = {v: sorted([HOLD] + list(out["moves"]), key=lambda m: -(out["moves"][m]["sweep_mean_eur"][v] if m != HOLD else 0.0))
            for v in vals}
    out["sweep_ranking"] = rank
    out["sweep_ranking_same_at_every_value"] = len({tuple(r) for r in rank.values()}) == 1
    out["sweep_top_same_at_every_value"] = len({r[0] for r in rank.values()}) == 1
    # among the moves only (hold left out): does their order survive the sweep?
    mo = {v: [m for m in r if m != HOLD] for v, r in rank.items()}
    out["sweep_ranking_moves_only_same_at_every_value"] = len({tuple(r) for r in mo.values()}) == 1
    # where each move crosses hold: the sweep values at which its mean is above hold
    out["sweep_values_above_hold"] = {m: [v for v in vals if x["sweep_mean_eur"][v] > 0] for m, x in out["moves"].items()}
    # pairwise vs the SEA proposal, same seed
    if REF in pairs:
        for m, ps in pairs.items():
            if m == REF or m not in out["moves"]:
                continue
            common = sorted(set(ps) & set(pairs[REF]))
            d = [round(ps[s]["move_minus_hold_2y_eur"] - pairs[REF][s]["move_minus_hold_2y_eur"], 2) for s in common]
            out["moves"][m]["vs_" + REF] = {"seeds": common, "diff_eur": dict(zip(map(str, common), d)), "stats": _stats(d),
                                            "seeds_won": [s for s, x in zip(common, d) if x > 0]}
    # recurring waterfall drivers (vs no reaction) per move, hold included
    rec = {}
    for m, ts in plays.items():
        n = len(ts)
        per: dict[tuple, list[float]] = {}
        for t in ts:
            for k, v in _drivers(t).items():
                per.setdefault(k, []).append(v)
        need = max(1, -(-round(min_share * 100) * n // 100))  # ceil(min_share * n)
        rows = [{"actor_id": k[0], "lever": k[1], "seeds": len(v), "n": n, "median_eur": round(statistics.median(v), 2),
                 "n_negative": sum(1 for x in v if x < 0), "n_positive": sum(1 for x in v if x > 0)}
                for k, v in per.items() if len(v) >= need]
        rec[m] = sorted(rows, key=lambda r: -abs(r["median_eur"]))
    hold_keys = {(r["actor_id"], r["lever"]) for r in rec.get(HOLD, [])}
    for m, rows in rec.items():
        for r in rows:
            r["also_recurs_under_hold"] = m != HOLD and (r["actor_id"], r["lever"]) in hold_keys
    out["recurring_drivers"] = rec
    out["recurring_min_share"] = min_share
    return out


SPEND_LEVERS = ("sea_spend_eur_m", "us_spend_eur_m")


def _fixed_spend_levers(t: dict) -> dict:
    """The run's final levers with the spend levers forced back to the move's own allocation (what the move text says,
    before Vireon's company turns reallocated it in play). Deterministic; no LLM."""
    from sim import world
    own = world.apply_effects(world.baseline_levers(t.get("as_of")), t["world_start"].get("move_lever_effects", []))
    lv = {k: list(v) for k, v in t["rounds"][-1]["world"]["levers"].items()}
    for k in SPEND_LEVERS:
        lv[k] = list(own[k])
    return lv


def _final(t: dict, lever: str) -> float:
    return round(float(t["rounds"][-1]["world"]["levers"][lever][-1]), 2)


def _driver_eur(t: dict, actor: str, lever: str) -> float:
    return round(sum(float(w.get("eur", 0.0) or 0.0) for w in t.get("waterfall") or []
                     if w.get("actor_id") == actor and w.get("lever") == lever), 2)


def typed_extras(plays: dict[str, list[dict]], exclude_seeds: tuple = (1,)) -> dict:
    """$0 rows from the recorded runs: fixed-spend results, results without some seeds, every pairwise move difference,
    Harbor Ridge's final effort level and the sales org's US win-rate effect per seed."""
    from sim import world
    hold = {t["seed"]: t for t in plays.get(HOLD, [])}
    by = {m: {t["seed"]: t for t in ts} for m, ts in plays.items()}
    gm = lambda lv, t: world.simulate(lv, t.get("as_of"))["gross_margin_2y_eur"]  # noqa: E731
    adaptive, fixed = {}, {}
    for m, ts in by.items():
        if m == HOLD:
            continue
        adaptive[m] = {s: gm(t["rounds"][-1]["world"]["levers"], t) - gm(hold[s]["rounds"][-1]["world"]["levers"], hold[s])
                       for s, t in ts.items() if s in hold}
        fixed[m] = {s: gm(_fixed_spend_levers(t), t) - gm(_fixed_spend_levers(hold[s]), hold[s])
                    for s, t in ts.items() if s in hold}

    def block(vals: dict[str, dict[int, float]], drop: tuple = ()) -> dict:
        out = {"vs_hold": {}, "pairwise": {}}
        for m, v in vals.items():
            x = [round(v[s], 2) for s in sorted(v) if s not in drop]
            out["vs_hold"][m] = _stats(x)
        ms = list(vals)
        for i, a in enumerate(ms):
            for b in ms[i + 1:]:
                common = sorted(s for s in set(vals[a]) & set(vals[b]) if s not in drop)
                d = [round(vals[a][s] - vals[b][s], 2) for s in common]
                out["pairwise"][f"{a} minus {b}"] = dict(_stats(d), seeds_won=[s for s, y in zip(common, d) if y > 0],
                                                         seeds_lost=[s for s, y in zip(common, d) if y < 0])
        return out
    return {"exclude_seeds": list(exclude_seeds),
            "adaptive": block(adaptive), "adaptive_without": block(adaptive, exclude_seeds),
            "fixed_spend": block(fixed), "fixed_spend_without": block(fixed, exclude_seeds),
            "final_spend_sea_us": {m: {str(s): [_final(t, k) for k in SPEND_LEVERS] for s, t in sorted(ts.items())}
                                   for m, ts in by.items()},
            "hr_effort_final": {m: {str(s): _final(t, "hr_effort_index") for s, t in sorted(ts.items())} for m, ts in by.items()},
            "sales_org_us_win_rate_eur": {m: {str(s): _driver_eur(t, "sales_org", "us_win_rate_pct") for s, t in sorted(ts.items())}
                                          for m, ts in by.items()},
            "harbor_ridge_effort_eur": {m: {str(s): _driver_eur(t, "harbor_ridge", "hr_effort_index") for s, t in sorted(ts.items())}
                                        for m, ts in by.items()},
            "us_duty_pumps_final": {m: {str(s): _final(t, "us_duty_pumps_pct") for s, t in sorted(ts.items())} for m, ts in by.items()}}


def extras_markdown(r: dict) -> list[str]:
    ex = r["typed_extras"]
    seeds = r["seeds"]
    drop = ", ".join(f"s{s}" for s in ex["exclude_seeds"])

    def b90(st):
        return f"[{_m(st['boot90'][0])}, {_m(st['boot90'][1])}]" if st.get("boot90") else "n/a"
    L = ["", "## Robustness rows ($0, re-simulated from the recorded final levers)", "",
         "*Adaptive* = as played (Vireon's company turns may reallocate the budget). *Fixed spend* = the same final levers "
         "with the spend levers forced back to the move's own allocation. *Without " + drop + "* drops those seeds.", "",
         "| Move minus hold | Adaptive | Adaptive without " + drop + " | Fixed spend | Fixed spend without " + drop + " |",
         "|---|---|---|---|---|"]
    for m in ex["adaptive"]["vs_hold"]:
        row = [ex[k]["vs_hold"][m] for k in ("adaptive", "adaptive_without", "fixed_spend", "fixed_spend_without")]
        L.append(f"| {m} | " + " | ".join(f"{_m(x['mean'])} {b90(x)}, {x['n_positive']}/{x['n']} > 0" for x in row) + " |")
    L += ["", "| Pair (same seed) | Adaptive | Adaptive without " + drop + " | Fixed spend | Fixed spend without " + drop + " |",
          "|---|---|---|---|---|"]
    for pk in ex["adaptive"]["pairwise"]:
        row = [ex[k]["pairwise"][pk] for k in ("adaptive", "adaptive_without", "fixed_spend", "fixed_spend_without")]
        L.append(f"| {pk} | " + " | ".join(f"{_m(x['mean'])} {b90(x)}, wins {len(x['seeds_won'])}/{x['n']}"
                                         + (f" ({', '.join('s' + str(s) for s in x['seeds_won'])})" if 0 < len(x['seeds_won']) < x['n'] else "")
                                         for x in row) + " |")
    L += ["", "## Harbor Ridge and the sales org, per seed", "",
          "Final `hr_effort_index` level (100 = today; data bound 89.9 to 110.1), the waterfall euros of Harbor Ridge's effort "
          "line, the sales org's `us_win_rate_pct` line, and the final US pump duty.", "",
          "| Move | Quantity | " + " | ".join(f"s{s}" for s in seeds) + " |", "|---|---|" + "---|" * len(seeds)]
    for m in ex["hr_effort_final"]:
        L.append(f"| {m} | HR effort level | " + " | ".join(f"{ex['hr_effort_final'][m].get(str(s), '')}" for s in seeds) + " |")
        L.append(f"| {m} | HR effort EUR | " + " | ".join(_m(ex['harbor_ridge_effort_eur'][m][str(s)]) if str(s) in ex['harbor_ridge_effort_eur'][m] else "" for s in seeds) + " |")
        L.append(f"| {m} | sales org US win-rate EUR | " + " | ".join(_m(ex['sales_org_us_win_rate_eur'][m][str(s)]) if str(s) in ex['sales_org_us_win_rate_eur'][m] else "" for s in seeds) + " |")
        L.append(f"| {m} | final spend SEA / US (EUR M) | " + " | ".join(" / ".join(f"{v:g}" for v in ex['final_spend_sea_us'][m][str(s)]) if str(s) in ex['final_spend_sea_us'][m] else "" for s in seeds) + " |")
        L.append(f"| {m} | US pump duty % | " + " | ".join(f"{ex['us_duty_pumps_final'][m].get(str(s), '')}" for s in seeds) + " |")
    return L


def _m(x: float | None) -> str:
    return "n/a" if x is None else f"{x / 1e6:+.2f}M"


def typed_markdown(r: dict) -> str:
    ty = r["typed"]
    seeds = ", ".join(map(str, r["seeds"]))
    L = ["# Alternatives compared in euros, paired by seed against hold", "",
         f"Typed plays, seeds {seeds}, {r['rounds']} rounds, `{r['model']}`, same 8 actors; only the move changes. Each move is "
         "compared with the `hold` reference move (the EUR 6M not spent) on the same seed, so reactions that happen "
         "anyway cancel. Euros: 24-month gross margin from `sim/world.py`, re-simulated at summary time from each run's "
         "final lever state (`sim/engine.vs_hold`). REV_PER_EUR (revenue per spearhead euro) is an ungrounded "
         "constant (3 by default), so the ranking is also shown under 1..5.", ""]
    L += ["## Move minus hold, 24-month gross margin (EUR)", "",
          "| Move | Seeds | Mean | Min | Max | Bootstrap 90% of the mean | Seeds beating hold | Month-23 run-rate vs hold, mean EUR/month [min, max] |",
          "|---|---|---|---|---|---|---|---|"]
    for m, x in ty["moves"].items():
        g, rr = x["gm_stats"], x["run_rate_stats"]
        b = f"[{_m(g['boot90'][0])}, {_m(g['boot90'][1])}]" if g["boot90"] else "n/a"
        L.append(f"| {m} | {g['n']} | {_m(g['mean'])} | {_m(g['min'])} | {_m(g['max'])} | {b} | {g['n_positive']} of {g['n']} | "
                 f"{rr['mean']:+,.0f} [{rr['min']:+,.0f}, {rr['max']:+,.0f}] |")
    L += ["", "Per seed (move minus hold, EUR M):", "", "| Move | " + " | ".join(f"s{s}" for s in r["seeds"]) + " |",
          "|---|" + "---|" * len(r["seeds"])]
    for m, x in ty["moves"].items():
        L.append(f"| {m} | " + " | ".join(_m(x["move_minus_hold_2y_eur"][str(s)]) if str(s) in x["move_minus_hold_2y_eur"]
                                          else "failed" for s in r["seeds"]) + " |")
    L += ["", "## Ranking under the revenue-per-euro sweep (mean of move minus hold)", "",
          "| REV_PER_EUR | " + " | ".join(ty["moves"]) + " | Ranking |", "|---|" + "---|" * (len(ty["moves"]) + 1)]
    for v, rk in ty["sweep_ranking"].items():
        L.append(f"| {v} | " + " | ".join(f"{_m(x['sweep_mean_eur'][v])} ({x['sweep_n_positive'][v]}/{x['gm_stats']['n']} > 0)"
                                         for x in ty["moves"].values()) + f" | {' > '.join(rk)} |")
    L.append(f"\nSame full ranking at every value 1..5: **{ty['sweep_ranking_same_at_every_value']}**. "
             f"Same top move at every value: **{ty['sweep_top_same_at_every_value']}**. "
             f"Same order among the moves (hold left out): **{ty['sweep_ranking_moves_only_same_at_every_value']}**. "
             "Values where the mean beats hold: "
             + "; ".join(f"{m} {', '.join(v) or 'none'}" for m, v in ty["sweep_values_above_hold"].items()) + ".")
    L += ["", f"## Each move vs the SEA proposal ({REF}), same seed", "",
          "| Move | Mean difference | Min | Max | Bootstrap 90% | Seeds where it beats the proposal |", "|---|---|---|---|---|---|"]
    for m, x in ty["moves"].items():
        p = x.get("vs_" + REF)
        if not p:
            continue
        st = p["stats"]
        b = f"[{_m(st['boot90'][0])}, {_m(st['boot90'][1])}]" if st["boot90"] else "n/a"
        L.append(f"| {m} | {_m(st['mean'])} | {_m(st['min'])} | {_m(st['max'])} | {b} | "
                 f"{len(p['seeds_won'])} of {st['n']}: {', '.join('s' + str(s) for s in p['seeds_won']) or 'none'} |")
    L += ["", f"## Stable responses: waterfall drivers (actor x lever) in at least {ty['recurring_min_share']:.0%} of seeds", "",
          "Euros here are each driver's waterfall line vs no reaction (path-dependent; quote totals, not single lines). "
          "'Also under hold' marks a driver that recurs without the move too: a response to the situation, not to the move.", "",
          "| Move | Actor | Lever | Seeds | Median EUR | Sign (neg/pos) | Also under hold |", "|---|---|---|---|---|---|---|"]
    for m, rows in ty["recurring_drivers"].items():
        for d in rows:
            L.append(f"| {m} | {d['actor_id']} | {d['lever']} | {d['seeds']} of {d['n']} | {_m(d['median_eur'])} | "
                     f"{d['n_negative']}/{d['n_positive']} | {'yes' if d['also_recurs_under_hold'] else ('-' if m == 'hold' else 'no')} |")
    L += ["", "## Per run: traceability and euro checks", "",
          "| Run | Numbers traced | Missing citations | Under 90% | `engine.check_transcript` |", "|---|---|---|---|---|"]
    for c in r["checks"]:
        L.append(f"| {c['run_id']} | {c['traced_pct']}% of {c['numbers']} | {c['citations_missing']} | "
                 f"{'**yes**' if c['under_90'] else 'no'} | {'; '.join(c['engine_check_problems']) or 'ok'} |")
    L.append(f"\nRuns under 90% traced: {sum(1 for c in r['checks'] if c['under_90'])} of {len(r['checks'])}.")
    if r.get("typed_extras"):
        L += extras_markdown(r)
    if r.get("failed"):
        L += ["", "## Failed plays (left out)", ""] + [f"- {f['move_id']} seed {f['seed']}: {f['error'][:200]}" for f in r["failed"]]
    else:
        L += ["", "Failed plays: none."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--moves", default=",".join(MOVES))
    ap.add_argument("--n", type=int, default=3, help="seeds 1..n, the same for every move")
    ap.add_argument("--seeds", default=None, help="explicit seeds, e.g. 1,3,4 (overrides --n)")
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-score", action="store_true")
    ap.add_argument("--extras", action="store_true", help="typed: add the $0 robustness rows (fixed spend, without seed 1, "
                                                          "pairwise, Harbor Ridge levels)")
    ap.add_argument("--no-cluster", action="store_true", help="skip the LLM clustering of responses and the strengthen call")
    ap.add_argument("--max-usd", type=float, default=None, help="stop starting plays once global spend rose this much")
    ap.add_argument("--out-json", default=None)
    ap.add_argument("--rerun", action="store_true", help="ignore finished transcripts on disk (use after an engine upgrade)")
    ap.add_argument("--typed", action="store_true", help="typed plays with euros per round (run ids cmp-<move>-s<seed>-typed)")
    a = ap.parse_args()
    ensemble.REUSE_DISK = not a.rerun
    ensemble.TYPED = a.typed
    sfx = ensemble.TYPED_SUFFIX if a.typed else ""
    moves = [m.strip() for m in a.moves.split(",") if m.strip()]
    for m in moves:
        if m not in ALL_MOVES:
            sys.exit(f"unknown move {m}; known: {list(ALL_MOVES)}")
    if a.typed and "hold" in moves:  # hold first, so the reference exists whatever happens to the other plays
        moves = ["hold"] + [m for m in moves if m != "hold"]
    seeds = [int(x) for x in a.seeds.split(",")] if a.seeds else list(range(1, a.n + 1))
    before = llm.spent_usd()
    print(f"compare {moves} x seeds {seeds}: spent before ${before:.3f}", file=sys.stderr)
    ensemble.MAX_USD, ensemble.START_USD = a.max_usd, before
    specs = [(m, 0, s, a.rounds, a.model, f"{PRE}{m}-s{s}{sfx}", False) for m in moves for s in seeds]
    all_plays = ensemble.run_plays(specs, a.workers)
    plays = {m: [t for t in all_plays if t["move_id"] == m] for m in moves}
    llm.set_run(f"{PRE}summary")
    from sim import world
    stub = bool(world.simulate(world.baseline_levers()).get("stub"))
    res = {"world_model_stub": stub, "moves": {}, "seeds": seeds, "rounds": a.rounds, "model": all_plays[0]["model"], "judge": None}
    for m in moves:
        ts = plays[m]
        summ = None if a.no_cluster else ensemble.summarize(m, ts)
        sc = None if a.no_score else score_plays(ts)
        if sc:
            res["judge"] = sc["judge"]
        last = _last_world(ts, "gross_margin_2y_eur")
        vs = _last_world(ts, "vs_no_move_eur")
        res["moves"][m] = {"plays": [t["run_id"] for t in ts], "summary": summ, "score": sc,
                           "findings_per_play": statistics.mean(len(t["debrief"].get("findings", [])) for t in ts) if ts else 0.0,
                           "euro_last_round": last, "euro_vs_no_move_last_round": vs}
    res["failed"] = list(ensemble.FAILED)
    if a.typed:
        res["typed"] = typed_summary(plays, seeds)
        if a.extras:
            res["typed_extras"] = typed_extras(plays)
        res["checks"] = [run_checks(t) for t in all_plays]
    res["strengthen"] = None if a.no_cluster else strengthen({m: res["moves"][m]["summary"] for m in moves}, plays)
    res["spent_usd_before"], res["spent_usd_after"] = round(before, 4), round(llm.spent_usd(), 4)
    out = Path(a.out_json) if a.out_json else ROOT / "runs" / f"{PRE}summary" / (f"summary-s{'-'.join(map(str, seeds))}-r{a.rounds}{sfx}.json" if a.seeds else f"summary-n{a.n}-r{a.rounds}{sfx}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = typed_markdown(res) if a.typed else to_markdown(res)
    out.with_suffix(".md").write_text(md, encoding="utf-8")
    print(md)
    print(f"wrote {out} and {out.with_suffix('.md')}; spent ${before:.3f} -> ${llm.spent_usd():.3f}", file=sys.stderr)


if __name__ == "__main__":
    main()
