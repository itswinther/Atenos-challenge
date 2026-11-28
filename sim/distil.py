"""Rule distillation: transcripts -> explicit reaction rules the policy search samples from.

Rule = {id, actor, trigger, lever, change, start_month, p, source: "calibrated"|"elicited", n, interval, cites}
  elicited  : read from the effects the engine applied (control["applied"], world v2.2 level semantics: latest wins,
              "additional" adds). One rule per (move, actor, lever) carrying its 24-month contribution profile.
              p = recurrence: plays of the move in which the effect appears / plays of the move (n).
              profile = element-wise median over the plays where it appears; interval = 90% Wilson interval on p.
  calibrated: p and size come from the CRM fits in sim/calibrate.py (bootstrap draws carried for the policy).
              They carry the price-triggered part of the levers the CRM measures (win rate, service renewal rate);
              move-triggered elicited rules on those levers stay.

`python -I sim/distil.py [transcript.json ...] [--calibration PATH] [--out PATH]`
Without transcript paths it reads runs/*/transcript.json that carry lever_effects; if none exist it falls back to
the FIXTURE transcripts in tests/fixtures.py and marks every rule "fixture": true.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim.contract import HORIZON_MONTHS, LEVERS  # noqa: E402
from sim.data import num, table  # noqa: E402

CALIBRATED_LEVERS = ("us_win_rate_pct", "us_service_renewal_rate_pct")
Z90 = 1.6449


def wilson(k: int, n: int, z: float = Z90) -> list[float]:
    if n == 0:
        return [0.0, 1.0]
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]


def effects(t: dict, with_round: bool = False) -> list[tuple]:
    """(actor_id, lever_effect[, round]) in a transcript: actor reactions, plus company steps if they carry effects."""
    out = []
    for i, rnd in enumerate(t.get("rounds", [])):
        k = rnd.get("round", i + 1)
        for r in rnd.get("reactions", []):
            for e in r.get("lever_effects", []) or []:
                out.append((r.get("actor_id", "?"), e, k) if with_round else (r.get("actor_id", "?"), e))
        comp = rnd.get("company") or {}
        if isinstance(comp, dict):
            for e in comp.get("lever_effects", []) or []:
                out.append(("company", e, k) if with_round else ("company", e))
    return out


COMPANY_LEVERS = {k for k, v in LEVERS.items() if v[1] == "company"}  # the policy sets these; never a reaction rule


def applied_effects(t: dict) -> list[tuple[str, dict, int]]:
    """(actor_id, effect, round) as the engine APPLIED them (world v2.2: control["applied"], after control's caps, the
    untouched-market cap and the win x volume guard). Transcripts without control["applied"] (the fixtures, pre-v2.2
    runs) fall back to the actors' own lever_effects."""
    out = []
    for i, rnd in enumerate(t.get("rounds", [])):
        k = rnd.get("round", i + 1)
        ctl = rnd.get("control") or {}
        if isinstance(ctl, dict) and isinstance(ctl.get("applied"), list):
            out += [(e.get("actor_id", "?"), e, k) for e in ctl["applied"]]
        else:
            out += [(r.get("actor_id", "?"), e, k) for r in rnd.get("reactions", []) for e in r.get("lever_effects") or []]
    return out


def contributions(t: dict) -> dict[tuple[str, str], dict]:
    """Per (actor, lever) the 24-month contribution at the end of the play, with world v2.2 semantics (sim/engine.py
    WorldTrack): an actor's effect is a LEVEL; restating a lever replaces it from the new start month (latest wins)
    unless the effect is marked "additional", which adds. Company levers are left out (the policy sets them)."""
    out: dict[tuple[str, str], dict] = {}
    for actor, e, rnd in applied_effects(t):
        lv, ch = e.get("lever"), e.get("change")
        if actor == "company" or lv not in LEVERS or lv in COMPANY_LEVERS or not isinstance(ch, (int, float)):
            continue
        g = out.setdefault((actor, lv), {"profile": [0.0] * HORIZON_MONTHS, "cites": [], "rounds": []})
        s0 = max(0, min(HORIZON_MONTHS - 1, int(e.get("start_month", 0))))
        for m in range(s0, HORIZON_MONTHS):
            g["profile"][m] = g["profile"][m] + float(ch) if e.get("additional") else float(ch)
        g["rounds"].append(rnd)
        for c in e.get("cites", []) or []:
            if c not in g["cites"]:
                g["cites"].append(c)
    return {k: v for k, v in out.items() if any(v["profile"])}


def elicited_rules(transcripts: list[dict]) -> list[dict]:
    """One rule per (move, actor, lever): its 24-month contribution profile (element-wise median over the plays in
    which it appears), p = recurrence (plays with it / plays of the move), 90% Wilson interval on p."""
    plays: dict[str, int] = {}
    groups: dict[tuple, dict] = {}
    for t in transcripts:
        mv = t.get("move_id") or "?"
        plays[mv] = plays.get(mv, 0) + 1
        for (actor, lv), c in contributions(t).items():
            g = groups.setdefault((mv, actor, lv), {"profiles": [], "cites": [], "plays": [], "rounds": set()})
            g["profiles"].append(c["profile"])
            g["plays"].append(t.get("run_id"))
            g["rounds"].update(c["rounds"])
            g["cites"] += [x for x in c["cites"] if x not in g["cites"]]
    rules = []
    for (mv, actor, lv), g in sorted(groups.items()):
        k, n = len(g["plays"]), plays[mv]
        prof = [round(median(col), 4) for col in zip(*g["profiles"])]
        first = next((m for m, v in enumerate(prof) if v), 0)
        rules.append({"id": f"el-{mv}-{actor}-{lv}", "actor": actor, "trigger": {"move": mv}, "lever": lv,
                      "change": prof[-1], "profile": prof, "start_month": first,
                      "change_range": [min(p_[-1] for p_ in g["profiles"]), max(p_[-1] for p_ in g["profiles"])],
                      "p": round(k / n, 4), "source": "elicited", "n": n, "k": k, "interval": wilson(k, n),
                      "rounds": sorted(g["rounds"]), "cites": g["cites"], "runs": sorted(g["plays"])})
    return rules


def calibrated_rules(cal: dict) -> list[dict]:
    """Rules whose p and size come from the CRM fits. The policy evaluates them per rollout with a bootstrap draw."""
    wp = cal["win_price"]
    pc = wp["coefficients"]["price_vs_local_idx"]
    deals = [r for r in table("us_pipeline_deals") if r["outcome"] in ("won", "lost")]
    sep_share = sum(num(r["value_eur_list"]) for r in deals if r["product_line"] == "Separators") / \
        sum(num(r["value_eur_list"]) for r in deals)
    requesters = [r["customer_id"] for r in table("us_separator_orders_open") if r["price_protection_requested"] == "yes"]
    ren = table("us_service_contract_renewals")
    values = {}
    for r in ren:
        if r["customer_id"] in requesters:
            values[r["customer_id"]] = num(r["annual_value_eur"])
    n_contracts = len({r["contract_id"] for r in ren})
    lc = cal["lapse"]["coefficients"]
    return [
        {"id": "cal-us-win-vs-separator-surcharge", "actor": "us_customers",
         "trigger": {"lever": "us_separator_surcharge_pct", "when": "changes vs baseline"},
         "lever": "us_win_rate_pct", "change": "model:win_price", "start_month": 1, "p": 1.0, "source": "calibrated",
         "n": wp["n"], "interval": pc["ci90"], "calibrated": pc["calibrated"], "coef": pc["coef"],
         "model": {"name": "win_price", "price_feature_index": 1, "features_at": {
             "price_vs_local_idx": cal["current"]["price_vs_local_idx_separators"], "seg_water_utility":
             wp["feature_means"]["seg_water_utility"], "pl_process_pumps": 0.0, "pl_separators": 1.0},
             "separator_value_share": round(sep_share, 4)},
         "cites": ["us_pipeline_deals.csv", "price_position_monthly.csv", "sim/calibrate.py#win_price"]},
        {"id": "cal-us-service-lapse-after-discount-request", "actor": "us_service_customers",
         "trigger": {"lever": "us_separator_surcharge_pct", "when": "up and requesters not protected"},
         "lever": "us_service_renewal_rate_pct", "change": "model:lapse", "start_month": 1, "p": "model:lapse",
         "source": "calibrated", "n": cal["lapse"]["n"], "interval": lc["discount_requested"]["ci90"],
         "calibrated": lc["discount_requested"]["calibrated"], "coef": lc["discount_requested"]["coef"],
         "model": {"name": "lapse", "requester_annual_value_eur": values, "n_contracts": n_contracts,
                   "observed": cal["lapse"]["observed"]},
         "cites": ["us_service_contract_renewals.csv", "us_separator_orders_open.csv#price_protection_requested",
                   "sim/calibrate.py#lapse"]},
    ]


def company_effects(t: dict) -> list[dict]:
    """The play's own Vireon decisions: the move's lever effects plus the company turns (additive, contract)."""
    out = [dict(e) for e in (t.get("world_start") or {}).get("move_lever_effects", [])]
    for rnd in t.get("rounds", []):
        comp = rnd.get("company") or {}
        if isinstance(comp, dict):
            out += [dict(e) for e in comp.get("lever_effects") or []]
    return out


def committed_path(t: dict) -> dict[str, list[float]]:
    """Committed spearhead totals per month (EUR M) as the play's own decisions set them (move + company turns)."""
    path = {"sea": [0.0] * HORIZON_MONTHS, "us": [0.0] * HORIZON_MONTHS}
    for e in company_effects(t):
        k = {"sea_spend_eur_m": "sea", "us_spend_eur_m": "us"}.get(e.get("lever"))
        if k:
            for m in range(max(0, int(e.get("start_month", 0))), HORIZON_MONTHS):
                path[k][m] += float(e["change"])
    return path


def play_library(transcripts: list[dict]) -> dict:
    """Per announced move, every play's summed actor contributions (24-month profile per lever, latest-wins levels as
    applied by the engine) with the allocation that play actually ran (its committed SEA/US totals by month, from the
    move and the company turns). The policy samples ONE whole play per rollout, so the correlations between actors in a
    play are kept, and picks among the plays of the announced move whose allocation in force is closest to the plan's."""
    lib: dict[str, list[dict]] = {}
    for t in transcripts:
        contrib: dict[str, list[float]] = {}
        for (actor, lv), c in contributions(t).items():
            cur = contrib.setdefault(lv, [0.0] * HORIZON_MONTHS)
            contrib[lv] = [a + b for a, b in zip(cur, c["profile"])]
        path = committed_path(t)
        lib.setdefault(t.get("move_id") or "?", []).append({
            "run_id": t.get("run_id"), "seed": t.get("seed"), "contrib": {k: [round(x, 6) for x in v] for k, v in contrib.items()},
            "committed_sea": [round(x, 4) for x in path["sea"]], "committed_us": [round(x, 4) for x in path["us"]],
            "company_effects": company_effects(t)})
    for v in lib.values():
        v.sort(key=lambda r: (r["seed"] or 0, r["run_id"] or ""))
    return lib


def distil(transcripts: list[dict], cal: dict | None, library: bool = False) -> dict:
    # Elicited rules on the CRM-measured levers are kept: they are triggered by the move (attention, competitor push),
    # while the calibrated rules carry the price-triggered part (surcharge -> win rate, surcharge -> lapses). Different
    # triggers, so no double count. (Until 16:05 they were replaced, which dropped move-triggered win-rate effects.)
    rules, replaced = list(elicited_rules(transcripts)), []
    if cal:
        rules += calibrated_rules(cal)
    fixture = any(t.get("fixture") for t in transcripts)
    for r in rules:
        if fixture and r["source"] == "elicited":
            r["fixture"] = True
    out = {"rules": rules, "n_transcripts": len(transcripts), "fixture": fixture,
           "moves": sorted({t.get("move_id") for t in transcripts}), "replaced_by_calibration": replaced,
           "runs": sorted(t.get("run_id") for t in transcripts)}
    if library:
        out["library"] = play_library(transcripts)
    return out


def load_transcripts(paths: list[str]) -> list[dict]:
    if paths:
        return [json.loads(Path(p).read_text(encoding="utf-8")) for p in paths]
    found = []
    for p in sorted((ROOT / "runs").glob("*/transcript.json")):
        t = json.loads(p.read_text(encoding="utf-8"))
        if effects(t):
            found.append(t)
    if found:
        return found
    sys.path.insert(0, str(ROOT / "tests"))
    import fixtures  # noqa: E402
    return fixtures.transcripts()


def main(argv: list[str]) -> int:
    opts = {"--calibration": str(ROOT / "runs/pol-calibration/calibration.json"), "--out": None}
    lib = "--library" in argv
    argv = [a for a in argv if a != "--library"]
    paths = []
    for a in list(argv):  # a glob pattern expands here (Windows shells do not)
        if "*" in a:
            argv.remove(a)
            paths += sorted(str(x) for x in ROOT.glob(a))
    it = iter(argv)
    for a in it:
        if a in opts:
            opts[a] = next(it)
        else:
            paths.append(a)
    cal_path = Path(opts["--calibration"])
    cal = json.loads(cal_path.read_text(encoding="utf-8")) if cal_path.exists() else None
    out = distil(load_transcripts(paths), cal, library=lib)
    text = json.dumps(out, indent=1)
    if opts["--out"]:
        Path(opts["--out"]).parent.mkdir(parents=True, exist_ok=True)
        Path(opts["--out"]).write_text(text, encoding="utf-8")
    print(json.dumps({"n_rules": len(out["rules"]), "fixture": out["fixture"], "moves": out["moves"],
                      "replaced": out["replaced_by_calibration"],
                      "rules": [(r["id"], r["p"], r["change"]) for r in out["rules"]]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
