"""Backtest on past decisions: from data cut at a past decision date, does the simulation foresee the responses that
really came, and does it beat the single-prompt baseline given the same cut data?

Three Vireon decisions with dated aftermath (eval/backtest_keys.json, frozen before any run, never shown to a prompt):
  renew  "Renew US lifecycle service contracts at list price"   as_of 2026-06-30
  hold   "Hold US list prices through the tariff"               as_of 2026-07-15
  brno   "Assemble US separator orders in Brno"                 as_of 2026-09-01

Usage:
  python -I eval/backtest.py --masks          one line per case file: how it is masked, rows visible per case date
  python -I eval/backtest.py --probe          leak probe: outcome words in everything a prompt can see; exit 1 on a leak
  python -I eval/backtest.py --check          judge sanity per case: key vs itself -> all items, empty -> 0
  python -I eval/backtest.py --run [--cases renew,hold,brno]   seeds 1,2 x {simulation, baseline}; writes runs/bt-*
  python -I eval/backtest.py --run --lead [--cases ...]   leadership-view baselines bt-<case>-lead-s<seed> (run sequentially)
  python -I eval/backtest.py --score --lead [--strict]   simulation vs leadership-view baseline (K1') vs god-view baseline
  python -I eval/backtest.py --audit          post-run: every fact id given to a prompt was visible at the case date
  python -I eval/backtest.py --score [--json PATH]   score recorded runs (replays from the LLM cache)
  python -I eval/backtest.py --score --strict [--json PATH]   post-hoc robustness: the judge also requires the direction

Two leaks outside the CSVs are closed here, the same way for the simulation and the baseline (so their prompts stay
comparable): the ledger's fixed 15%-duty scenario (names the October tariff before it was known; dropped before
2026-10-21) and its Brno block (before Brno assembles any US order it reports "0 hours, tripwire fired"); and the
engine's actor prompt, which hard-codes "Case date: 2026-11-23" (rewritten to the as-of date); and the US customers'
persona in sim/actors.py, whose "controls" name "price protection" (an outcome in the hold key; neutralised, sim only).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from contextlib import contextmanager
from datetime import date as _date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import data, llm, rag  # noqa: E402
from sim import ledger  # noqa: E402

KEYS = json.loads((ROOT / "eval" / "backtest_keys.json").read_text(encoding="utf-8"))
CASES = {c["case_id"]: c for c in KEYS["cases"]}
JUDGE = llm.STRONG
SEEDS = (1, 2)
ROUNDS = 3

# One line per case file: how sim/data._known_on masks it (the evidence file prints these with row counts).
MASKS = {
    "assumptions": "rows whose decision is not yet decided are hidden; latest_status blanked before the case date",
    "brno_assembly_hours_weekly": "week kept only if week_start + 6 days < as_of",
    "company_profile": "dated items hidden until their date (CY2025 revenue 2026-01-01, Dec25-Nov26 revenue 2026-12-01, Oct-26 employees 2026-11-01, spearhead budget 2026-11-16); 'Plants' drops the Brno-for-US clause before 2026-09-01",
    "customers": "customer hidden if customer_since year > as_of year",
    "deals_closed_monthly": "month kept only if it ended before as_of",
    "decisions": "tripwire_status_2026_11_23 column dropped; decision hidden if decided_on > as_of (spearhead: 2026-11-16)",
    "dosing_pump_market_annual": "year kept only if it ended before as_of; 2026E estimates hidden before the spearhead proposal (2026-11-16)",
    "events_log": "by date (kept if date <= as_of)",
    "follow_ups": "hidden before the 2026-10-20 meeting that assigned them; status blanked",
    "fx_usd_eur_ecb": "by TIME_PERIOD (<= as_of)",
    "harbor_ridge_monthly": "month kept only if it ended before as_of",
    "headcount_monthly": "month kept only if it ended before as_of (drops the November flash and its 'two fitters leave' note)",
    "incentive_plan_2027": "hidden before 2026-12-01 (the 2027 plan is set in December 2026)",
    "instrument_readings": "by read_at (<= as_of)",
    "instruments": "hidden while their assumption's decision is not yet decided",
    "meetings": "by starts_at (<= as_of)",
    "people": "owns_in_demo keeps only parts whose decision is decided; 'prepared the spearhead proposal' dropped from the role before 2026-11-16",
    "price_position_monthly": "month kept only if it ended before as_of",
    "revenue_margin_monthly": "month kept only if it ended before as_of",
    "sites": "Brno role drops 'US separator orders since Sep 2026' before 2026-09-01",
    "spearhead_budget": "hidden before 2026-11-16",
    "spearhead_market_comparison": "hidden before 2026-11-16",
    "tariff_schedule": "row hidden until announced (events_log: 2025-04-09, 2025-08-20, 2026-07-06, 2026-10-21); effective_to blanked until the next row is announced",
    "us_duty_rate_eu_dosing_pumps_monthly": "month kept only if it ended before as_of",
    "us_equipment_margin_monthly": "month kept only if it ended before as_of",
    "us_lost_deals_price_share_monthly": "month kept only if it ended before as_of",
    "us_pipeline_deals": "deal kept only if closed_on <= as_of (open deals' outcomes are later facts)",
    "us_separator_orders_open": "order kept if order_date <= as_of; status and planned_ship_date blanked; price_protection_requested blanked before 2026-10-22; duty/margin at 15% blanked before 2026-10-21; assembly_site blanked before 2026-09-01",
    "us_service_contract_renewals": "contracts with anniversary_date > as_of show outcome 'not yet due', discount_requested and lapse_reason blanked",
    "us_service_renewals_quarterly": "quarter kept only if it ended before as_of and its reading_date (if any) <= as_of",
    "us_tariffs_end_probability_daily": "by date (<= as_of)",
}

# Leak probe: (pattern, the date the outcome it names became known). A hit at an as_of before that date is a leak.
PROBES = [
    (r"price[ _-]?protect", "2026-10-22"),
    (r"\b84\b", "2026-10-16"),
    (r"resign", "2026-09-25"),
    (r"fitters?[ _-](leave|left|on[ _-]notice)|two[ _-]fitters", "2026-09-25"),
    (r"5% to 15%|15% (on|from) |carve[ _-]out[ _-]ends|everything (vireon )?shipped from europe|15[ _-]?pct", "2026-10-21"),
    (r"kettlewick wastewater", "2026-07-11"),
    (r"garnetholt", "2026-07-14"),
    (r"fenmoor municipal", "2026-09-04"),
    (r"pull(ed)?[ _-]forward|5 units in october", "2026-10-31"),
    (r"\b(372|368|376)\b", "2026-11-09"),
]


_FULL_STATE = ledger.baseline_state  # the unpatched ledger (backtest_world patches ledger.baseline_state itself)


# Field names (fact labels and ledger keys) with words near an outcome; the probe lists them for a human to review.
HINT = re.compile(r"protect|resign|overtime|training|absence|pull|forward|surcharge|15 ?pct|at_15|notice|leav|lapse|"
                  r"discount|tripwire|fired", re.I)


def masked_state() -> dict:
    """ledger.baseline_state() without the parts that name later outcomes (see module docstring)."""
    s = _FULL_STATE()
    d = data.as_of()
    if d and d < "2026-10-21":
        s.pop("us_separators_at_15pct", None)
    if d and d < "2026-10-22":  # the field name itself names the hold outcome (B2); its value is 0 until then
        for k in ("us_separators_at_5pct", "us_separators_at_15pct"):
            if k in s:
                s[k] = {f: v for f, v in s[k].items() if f != "price_protection_requests"}
    if d and not any((data.num(r["assembly_hours_us_orders"]) or 0) > 0 for r in data.table("brno_assembly_hours_weekly")):
        s.pop("brno", None)
        s["instrument_drift"] = [x for x in s["instrument_drift"] if x["instrument_id"] != "brno-assembly-hours"]
    return s


def prompt_rewrites(as_of: str) -> list[tuple[str, str]]:
    return [("Case date: 2026-11-23.", f"Case date: {as_of}."),
            ("ask for price protection or discounts", "ask for different prices or terms")]


def _rewrite(text: str, as_of: str) -> str:
    for old, new in prompt_rewrites(as_of):
        text = text.replace(old, new)
    return text


@contextmanager
def backtest_world(as_of: str):
    """Patch, for the duration of one run: the ledger state both prompts see, and the actor prompt's case date.
    sim.ledger.baseline_state is patched too, so visibility.ledger_for (the leadership view's ledger, which imports
    it at call time) is masked the same way."""
    import sim.engine as engine
    import eval.baseline as baseline
    orig_engine, orig_base, orig_chat, orig_ledger = engine.baseline_state, baseline.baseline_state, llm.chat_json, ledger.baseline_state

    def chat_json(messages, **kw):
        msgs = [{**m, "content": _rewrite(m["content"], as_of)} for m in messages]
        return orig_chat(msgs, **kw)

    # sim/world.py (the euro track engine.run builds even untyped; not in any untyped prompt) parses
    # planned_ship_date, which _known_on blanks; an unknown ship date counts as due now (month 0).
    from sim import world
    orig_md = world._month_diff
    world._month_diff = lambda x, y: orig_md(x, y) if x.strip() else 0
    engine.baseline_state = baseline.baseline_state = ledger.baseline_state = masked_state
    llm.chat_json = chat_json
    try:
        yield
    finally:
        engine.baseline_state, baseline.baseline_state, llm.chat_json, ledger.baseline_state = orig_engine, orig_base, orig_chat, orig_ledger
        world._month_diff = orig_md
        data.set_as_of(None)


def move_for(case_id: str) -> dict:
    """The decision as a move, written from decisions.csv as it was known on the as-of date."""
    c = CASES[case_id]
    data.set_as_of(c["as_of"])
    try:
        r = next(r for r in data.table("decisions") if r["decision_id"] == c["decision_id"])
    finally:
        data.set_as_of(None)
    text = (f"{r['description']} Rationale: {r['rationale']} Based on: {r['information_basis']} Expected outcome: "
            f"{r['expected_outcome']} Alternative considered: {r['alternative']} ({r['alternative_reason']}). "
            f"Tripwire: {r['tripwire']} Decided on {r['decided_on']} by {r['owner']}.")
    return {"id": f"bt-{case_id}", "title": r["title"], "text": text, "cites": [f"decisions.csv#{r['decision_id']}"]}


def visible_texts(as_of: str) -> list[tuple[str, str]]:
    """Everything a simulation or baseline prompt can be built from at `as_of`: facts, the ledger, the move."""
    case = next(c for c in CASES.values() if c["as_of"] == as_of)
    data.set_as_of(as_of)
    try:
        out = [(f["id"], f["text"]) for f in rag.facts()]
        out.append(("ledger(masked)", json.dumps(masked_state())))
    finally:
        data.set_as_of(None)
    from sim import visibility  # the leadership view's ledger, exactly as its baseline gets it inside backtest_world
    with backtest_world(as_of):
        data.set_as_of(as_of)
        lead = visibility.ledger_for("leadership")
        full = masked_state()
    assert all(full.get(k) == v for k, v in lead.items()), "leadership ledger is not a subset of the masked ledger"
    out.append(("ledger(leadership, masked)", json.dumps(lead)))
    m = move_for(case["case_id"])
    out.append(("move", m["title"] + " " + m["text"]))
    from sim.actors import ACTORS  # the static part of every actor prompt (the query only steers retrieval)
    out += [(f"actors.py#{a['id']}", _rewrite(f"{a['name']} {a['side']} {a['persona']} {a['controls']}", as_of)) for a in ACTORS]
    return out


def probe() -> tuple[list[str], int]:
    lines, leaks = [], 0
    for c in CASES.values():
        texts = visible_texts(c["as_of"])
        lines.append(f"## {c['case_id']} (as_of {c['as_of']}): {len(texts)} texts scanned")
        for pat, known in PROBES:
            hits = [(i, t) for i, t in texts if re.search(pat, t, re.I)]
            bad = hits and c["as_of"] < known
            leaks += bool(bad)
            lines.append(f"{'LEAK' if bad else 'ok  '} /{pat}/ (known {known}): {len(hits)} hits"
                         + ("" if not hits else " in " + ", ".join(i for i, _ in hits[:6])))
        pct = [(i, re.findall(r"[^.;]{0,60}\b15(?:\.0)? ?(?:%|percent)[^.;]{0,40}", t, re.I)) for i, t in texts]
        pct = [(i, s) for i, s in pct if s]
        lines.append(f"review: {len(pct)} texts mention 15% (allowed only for the 2025 pump tariff):")
        lines += [f"    {i}: {s[0].strip()}" for i, s in pct]
        labels = set()
        for _, t in texts:
            labels |= set(re.findall(r"([A-Za-z_][A-Za-z0-9_ ]{1,40}):", t)) | set(re.findall(r'"([a-z0-9_]+)":', t))
        hint = sorted(l for l in labels if HINT.search(l))
        lines.append(f"review: field names with outcome-like words ({len(hint)}): {', '.join(hint)}")
    return lines, leaks


STRICT_RULE = (" STRICT RULE: a finding matches only if it states the direction of the response: what rises or falls, "
               "who does what, or what is asked for. A finding that only says an assumption is untested, unverified, "
               "load-bearing, fragile or at risk, or that something is uncertain, does not match.")


def judge(findings: list[dict], case_id: str, label: str, strict: bool = False) -> dict:
    """Same approach as eval/score.py: Sonnet, temperature 0, one finding per key item, same mechanism not topic.
    `strict` (post-hoc robustness check, --strict): adds STRICT_RULE; the default prompt is unchanged so it replays."""
    items = CASES[case_id]["items"]
    if not findings:
        return {"label": label, "hits": [], "n_key": len(items), "n_findings": 0, "items": []}
    fl = [{"id": f.get("id") or f"F{i + 1}", "finding": f.get("finding", "")} for i, f in enumerate(findings)]
    msgs = [
        {"role": "system", "content": "You grade a strategy simulation against what really happened after a decision. For "
                                      "each real response, find the ONE finding that foresaw it: the same causal mechanism "
                                      "(same actors or levers, same direction). Same topic is not enough: a finding that "
                                      "mentions tariffs in general does not match a tariff that rises, and a finding about "
                                      "staffing in general does not match fitters who resign. Exact numbers need not match. "
                                      "If none matches, use null. Answer with one JSON object only."
                                      + (STRICT_RULE if strict else "")},
        {"role": "user", "content": f"WHAT REALLY HAPPENED:\n{json.dumps([{'id': k['id'], 'response': k['response']} for k in items], ensure_ascii=False)}\n\n"
                                    f"FINDINGS:\n{json.dumps(fl, ensure_ascii=False)}\n\n"
                                    'JSON: {"items": [{"key_id": str, "finding_id": str or null, "why": "max 20 words"}]}'},
    ]
    out = llm.chat_json(msgs, model=JUDGE, seed=0, temperature=0.0, tag=f"judge-bt{'-strict' if strict else ''}:{label}")
    ids = {f["id"] for f in fl}
    keyids = {k["id"] for k in items}
    hits = sorted({i["key_id"] for i in out.get("items", []) if i.get("finding_id") in ids and i.get("key_id") in keyids})
    return {"label": label, "hits": hits, "n_key": len(items), "n_findings": len(fl), "items": out.get("items", [])}


def lead_days(case_id: str, key_id: str) -> int:
    c = CASES[case_id]
    k = next(k for k in c["items"] if k["id"] == key_id)
    return (_date.fromisoformat(k["date_known"]) - _date.fromisoformat(c["as_of"])).days


def check(strict: bool = False) -> int:
    ok = True
    for cid, c in CASES.items():
        full = judge([{"id": f"F{i + 1}", "finding": k["response"]} for i, k in enumerate(c["items"])], cid, f"sanity-key-{cid}", strict)
        empty = judge([], cid, f"sanity-empty-{cid}")
        good = len(full["hits"]) == full["n_key"] and not empty["hits"]
        ok &= good
        print(f"{'ok  ' if good else 'FAIL'} {cid}: key vs itself {len(full['hits'])}/{full['n_key']}, empty {len(empty['hits'])}/{empty['n_key']}")
    return 0 if ok else 1


def run_ids(case_id: str, seed: int) -> tuple[str, str]:
    return f"bt-{case_id}-s{seed}", f"bt-{case_id}-base-s{seed}"


def lead_run_id(case_id: str, seed: int) -> str:
    """The leadership-view baseline (board pack only; kill criterion K1')."""
    return f"bt-{case_id}-lead-s{seed}"


def run_all(case_ids: list[str], model_key: str = "haiku", lead: bool = False) -> None:
    """One process per case (sim.data's as-of date is process-global, so cases must not share a process).
    `lead`: run only the leadership-view baselines bt-<case>-lead-s<seed>. Run these sequentially: concurrent runs
    with identical prompts overwrite each other's cache entry."""
    from sim import engine
    import eval.baseline as baseline
    for cid in case_ids:
        c = CASES[cid]
        move = move_for(cid)
        for seed in SEEDS:
            if lead:
                print(f"{cid} lead seed {seed}: spent before ${llm.spent_usd():.3f}", file=sys.stderr)
                llm.set_run(lead_run_id(cid, seed))
                with backtest_world(c["as_of"]):
                    baseline.run(move, seed, model_key, view="leadership", as_of=c["as_of"], run_id=lead_run_id(cid, seed))
                continue
            sim_id, base_id = run_ids(cid, seed)
            print(f"{cid} seed {seed}: spent before ${llm.spent_usd():.3f}", file=sys.stderr)
            llm.set_run(sim_id)
            with backtest_world(c["as_of"]):
                engine.run(move, ROUNDS, seed, model_key, as_of=c["as_of"], view="god", run_id=sim_id)
            llm.set_run(base_id)
            with backtest_world(c["as_of"]):
                baseline.run(move, seed, model_key, view="god", as_of=c["as_of"], run_id=base_id)


def score_all(strict: bool = False, lead: bool = False) -> dict:
    res = {"judge": JUDGE, "key_sha256_note": "see evidence/backtest-key-freeze.txt", "cases": {}}
    for cid in CASES:
        row = {}
        for seed in SEEDS:
            conds = list(zip(("sim", "base"), run_ids(cid, seed))) + ([("lead", lead_run_id(cid, seed))] if lead else [])
            for cond, rid in conds:
                p = ROOT / "runs" / rid / "transcript.json"
                if not p.exists():
                    row[f"{cond}-s{seed}"] = None
                    continue
                t = json.loads(p.read_text(encoding="utf-8"))
                assert t.get("as_of") == CASES[cid]["as_of"], f"{rid} was not run at the case's as_of"
                s = judge(t["debrief"].get("findings", []), cid, rid, strict)
                s["lead_days"] = {k: lead_days(cid, k) for k in s["hits"]}
                row[f"{cond}-s{seed}"] = s
        res["cases"][cid] = row
    return res


def audit() -> tuple[list[str], int]:
    """Post-run leak check on the recorded runs: every fact id a prompt was given must be visible at the case's as_of
    (sim actors' facts_given, the baseline's facts_given, and every id cited by the debrief or the actors)."""
    lines, bad_total = [], 0
    for cid, c in CASES.items():
        data.set_as_of(c["as_of"])
        try:
            visible = {f["id"] for f in rag.facts()}
        finally:
            data.set_as_of(None)
        for seed in SEEDS:
            for rid in (*run_ids(cid, seed), lead_run_id(cid, seed)):
                p = ROOT / "runs" / rid / "transcript.json"
                if not p.exists():
                    lines.append(f"skip {rid}: not run")
                    continue
                t = json.loads(p.read_text(encoding="utf-8"))
                given = set(t.get("facts_given", []))
                cited = set()
                for r in t.get("rounds", []):
                    for a in r["reactions"]:
                        given |= set(a.get("facts_given", []))
                        cited |= set(a.get("cites", []))
                for f in t["debrief"].get("findings", []):
                    cited |= set(f.get("cites", []))
                bad = sorted(i for i in given if i not in visible)
                ghost = sorted(i for i in cited if "#" in i and i.split("#")[0].endswith(".csv") and i not in visible)
                bad_total += len(bad)
                lines.append(f"{'LEAK' if bad else 'ok  '} {rid}: {len(given)} fact ids given, {len(bad)} not visible at "
                             f"{c['as_of']}{(' ' + ', '.join(bad[:5])) if bad else ''}; {len(ghost)} cited ids not in the "
                             f"visible facts (invented or mistyped ids, not given){(': ' + ', '.join(ghost[:4])) if ghost else ''}")
    return lines, bad_total


def table_lead_md(res: dict) -> str:
    """Simulation vs the leadership-view baseline (K1') and the god-view baseline, per case."""
    cols = ("sim-s1", "sim-s2", "lead-s1", "lead-s2", "base-s1", "base-s2")
    L = ["| case (as_of) | key | sim s1 | sim s2 | leadership baseline s1 | leadership baseline s2 | god baseline s1 | god baseline s2 |",
         "|---|---|---|---|---|---|---|---|"]
    tot, nkey = {k: 0 for k in cols}, 0
    for cid, row in res["cases"].items():
        nkey += len(CASES[cid]["items"])
        cells = []
        for k in cols:
            s = row.get(k)
            if s is None:
                cells.append("not run")
                continue
            tot[k] += len(s["hits"])
            cells.append(f"{len(s['hits'])}/{s['n_key']} ({', '.join(h.split('-')[0] for h in s['hits']) or '-'})")
        L.append(f"| {cid} ({CASES[cid]['as_of']}) | {len(CASES[cid]['items'])} | " + " | ".join(cells) + " |")
    L.append(f"| **total** | {nkey} | " + " | ".join(f"**{tot[k]}/{nkey}**" for k in cols) + " |")
    return "\n".join(L)


def table_md(res: dict) -> str:
    L = ["| case (as_of) | key | sim seed 1 | sim seed 2 | baseline seed 1 | baseline seed 2 | lead times (days, as_of to date known) |",
         "|---|---|---|---|---|---|---|"]
    tot = {k: 0 for k in ("sim-s1", "sim-s2", "base-s1", "base-s2")}
    nkey = 0
    for cid, row in res["cases"].items():
        c = CASES[cid]
        nkey += len(c["items"])
        cells = []
        for k in ("sim-s1", "sim-s2", "base-s1", "base-s2"):
            s = row.get(k)
            if s is None:
                cells.append("not run")
                continue
            tot[k] += len(s["hits"])
            cells.append(f"{len(s['hits'])}/{s['n_key']} ({', '.join(h.split('-')[0] for h in s['hits']) or '-'})")
        leads = ", ".join(f"{k['id'].split('-')[0]} {lead_days(cid, k['id'])}" for k in c["items"])
        L.append(f"| {cid} ({c['as_of']}) | {len(c['items'])} | " + " | ".join(cells) + f" | {leads} |")
    L.append(f"| **total** | {nkey} | " + " | ".join(f"**{tot[k]}/{nkey}**" for k in tot) + " | |")
    return "\n".join(L)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", action="store_true")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--lead", action="store_true", help="with --run: only the leadership-view baselines; with --score: add them")
    ap.add_argument("--strict", action="store_true", help="with --score: post-hoc strict judge (direction must be stated)")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--cases", default=",".join(CASES), help="comma-separated case ids for --run")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    if a.masks:
        names = sorted(p.stem for p in data.CSV_DIR.glob("*.csv"))
        dates = [c["as_of"] for c in CASES.values()]
        print(f"{len(names)} files; rows visible at {', '.join(dates)} / full case")
        for n in names:
            full = len(data.table(n))
            counts = []
            for d in dates:
                data.set_as_of(d)
                counts.append(str(len(data.table(n))))
            data.set_as_of(None)
            print(f"- {n}.csv [{'/'.join(counts)}/{full}]: {MASKS[n]}")
        sys.exit(0 if set(names) == set(MASKS) else 1)
    if a.probe:
        lines, leaks = probe()
        print("\n".join(lines))
        print(f"{'PASS' if not leaks else 'FAIL'}: {leaks} leaks")
        sys.exit(1 if leaks else 0)
    if a.check:
        sys.exit(check(a.strict))
    if a.audit:
        lines, bad = audit()
        print("\n".join(lines))
        print(f"{'PASS' if not bad else 'FAIL'}: {bad} fact ids given that were not visible at the case date")
        sys.exit(1 if bad else 0)
    if a.run:
        run_all(a.cases.split(","), lead=a.lead)
    if a.score:
        res = score_all(a.strict, a.lead)
        print(table_lead_md(res) if a.lead else table_md(res))
        if a.json:
            Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
