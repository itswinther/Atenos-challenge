"""Atenos-format export: a run's debrief as rows in the case's own data model, ready for the decision tracker.

Writes runs/<run_id>/export/:
  assumptions.csv      same columns as data/vireon/csv/assumptions.csv  (one per tripwire: what the plan relies on)
  instruments.csv      same columns as data/vireon/csv/instruments.csv  (the tripwire as an instrument: holding,
                       weakened, not_holding, cadence, look_at, data_file)
  decision_points.csv  decision_point_id, decision_id, decide, owner, owner_role, due, due_text, signal, source

Owners are people from people.csv, picked by a fixed keyword map (the role that owns that area in the case:
the COO owns Brno, the CFO the tariff and margin, ...). Due dates are parsed from the debrief's text; when the text
has no date the row gets the case's own cadence (31 days after the run's date) and says so in due_text.

Usage: python -I sim/export.py runs/<run_id>/transcript.json          # writes the export folder
       python -I sim/export.py runs/<run_id>/transcript.json --check  # builds in a temp dir and validates only
       python -I sim/export.py --selftest                             # due-date parsing cases
"""
from __future__ import annotations

import argparse
import calendar
import csv
import datetime as dt
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim.data import CASE_DATE, CSV_DIR, table  # noqa: E402

DP_COLUMNS = ["decision_point_id", "decision_id", "decide", "owner", "owner_role", "due", "due_text", "signal", "source"]

# Area keywords -> person_id in people.csv. Scored by hits; ties go to the earlier entry. Fallback: the CEO.
OWNER_RULES: list[tuple[str, tuple[str, ...]]] = [
    ("aino", ("brno", "assembly", "fitter", "plant", "tampere", "lead time", "capacity", "hours", "operations")),
    ("oskari", ("service", "renewal", "lifecycle", "response time")),
    ("mikko", ("tariff", "duty", "margin", "budget", "cost", "eur", "surcharge", "price protection")),
    ("jonas", ("harbor ridge", "distributor", "tallgrass", "list price", "pricing", "customer", "account", "pipeline",
               "quote", "competitor")),
    ("presenter", ("southeast asia", "sea ", "sea-", "spearhead", "incentive", "quota", "commission", "sales",
                   "shortlist", "tender", "singapore", "hire")),
]
FALLBACK_OWNER = "elina"
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_abbr) if m})
MONTHS["sept"] = 9


def case_columns(name: str) -> list[str]:
    rows = table(name)
    if rows:
        return list(rows[0].keys())
    with (CSV_DIR / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        return next(csv.reader(f))


def people() -> dict[str, dict]:
    return {p["person_id"]: p for p in table("people")}


def owner_for(text: str) -> dict:
    t = f" {text.lower()} "
    best, best_hits = FALLBACK_OWNER, 0
    for pid, words in OWNER_RULES:
        hits = sum(t.count(w) for w in words)
        if hits > best_hits:
            best, best_hits = pid, hits
    return people()[best]


def parse_due(text: str, run_date: str) -> tuple[str, str]:
    """(ISO date, how it was obtained). Earliest explicit date wins; 'January 2027' -> last day of that month."""
    s = text or ""
    iso = re.findall(r"\b(20\d\d)-(\d\d)-(\d\d)\b", s)
    if iso:
        return min("-".join(x) for x in iso), "date in text"
    ym = re.search(r"\b(20\d\d)-(0[1-9]|1[0-2])\b", s)
    if ym:
        y, mo = int(ym.group(1)), int(ym.group(2))
        return dt.date(y, mo, calendar.monthrange(y, mo)[1]).isoformat(), "end of the month named in text"
    m = re.search(r"\b(" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\.?\s+(20\d\d)\b", s, re.I)
    if m:
        y, mo = int(m.group(2)), MONTHS[m.group(1).lower()]
        if re.search(r"\bbefore\s+(the\s+)?$", s[:m.start()], re.I):
            return (dt.date(y, mo, 1) - dt.timedelta(days=1)).isoformat(), "day before the month named in text"
        return dt.date(y, mo, calendar.monthrange(y, mo)[1]).isoformat(), "end of the month named in text"
    d = dt.date.fromisoformat(run_date) + dt.timedelta(days=31)
    return d.isoformat(), "no date in text: case cadence, 31 days after the run date"


def slug(text: str, n: int = 6) -> str:
    stop = {"the", "a", "an", "is", "are", "at", "of", "to", "in", "on", "for", "and", "or", "will", "can", "has",
            "have", "does", "do", "its", "it", "be", "by", "with", "what", "how", "which", "that", "this"}
    words = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in stop]
    return "-".join(words[:n]) or "item"


def decision_id_of(t: dict) -> str:
    for c in t.get("move", {}).get("cites", []):
        if c.startswith("decisions.csv#"):
            return c.split("#", 1)[1]
    return t.get("move_id", "custom")


MODEL_TABLES = {"decisions.csv", "assumptions.csv", "instruments.csv", "instrument_readings.csv", "people.csv",
                "meetings.csv"}  # the decision model itself, not a signal: never an instrument's data_file


def data_file_of(look_at: str) -> str:
    files = {p.name for p in CSV_DIR.glob("*.csv")} - MODEL_TABLES
    for name in re.findall(r"([a-z0-9_]+\.csv)", look_at or ""):
        if name in files:
            return name
    return ""


def case_instrument_like(text: str) -> dict | None:
    """The case instrument whose question shares the most content words (at least 3) with `text`, else None."""
    words = lambda x: set(slug(x, 99).split("-")) - {"vireon", "us"}
    mine, best, best_n = words(text), None, 2
    for r in table("instruments"):
        n = len(mine & words(r["question"] + " " + r["look_at"]))
        if n > best_n:
            best, best_n = r, n
    return best


def unit_of(*texts: str) -> str:
    s = " ".join(texts).lower()
    if re.search(r"h/week|hours? a week|hours? per week|\bh\b", s):
        return "hours per week"
    if "%" in s or "percent" in s or "share" in s:
        return "percent"
    if "eur" in s or "€" in s:
        return "EUR"
    return "status (written evidence)"


def build(t: dict) -> dict[str, list[dict]]:
    d = t.get("debrief", {})
    run_id, src = t["run_id"], f"counterplay:{t['run_id']}"
    run_date = t.get("as_of") or CASE_DATE
    decision_id = decision_id_of(t)
    case_instr = {r["data_file"]: r for r in table("instruments") if r.get("data_file")}
    assumptions, instruments, dps, seen = [], [], [], set()
    for i, w in enumerate(d.get("tripwires", []), 1):
        q = w.get("question", "")
        base = f"cp-{slug(q)}"
        aid = base if base not in seen else f"{base}-{i}"
        seen.add(aid)
        data_file = data_file_of(w.get("look_at", ""))
        match = case_instr.get(data_file) if data_file else case_instrument_like(q + " " + w.get("holding", ""))
        data_file = data_file or (match or {}).get("data_file", "")
        owner = owner_for(" ".join(str(w.get(k, "")) for k in ("question", "look_at", "holding")))
        basis = f"Proven Play run {run_id}, tripwire {i}: {q}"
        if match:
            basis += f" Same signal as case instrument {match['instrument_id']} (assumption {match['assumption_id']})."
        assumptions.append({"assumption_id": aid, "decision_id": decision_id, "statement": w.get("holding", ""),
                            "owner": owner["name"], "load_bearing": "yes", "basis": basis, "latest_status": "",
                            "source": src})
        instruments.append({"instrument_id": aid.replace("cp-", "cpi-", 1), "assumption_id": aid, "question": q,
                            "look_at": w.get("look_at", ""),
                            "unit": match["unit"] if match else unit_of(q, w.get("holding", ""), w.get("weakened", "")),
                            "cadence": match["cadence"] if match else "every 31 days",
                            "holding": w.get("holding", ""), "weakened": w.get("weakened", ""),
                            "not_holding": w.get("not_holding", ""), "revisit_when": w.get("revisit_when", ""),
                            "data_file": data_file, "source": src})
    for i, p in enumerate(d.get("decision_points", []), 1):
        owner = owner_for(p.get("decide", ""))
        due, how = parse_due(p.get("by", ""), run_date)
        dps.append({"decision_point_id": f"dp-{i}-{slug(p.get('decide', ''), 4)}", "decision_id": decision_id,
                    "decide": p.get("decide", ""), "owner": owner["name"], "owner_role": owner["role"], "due": due,
                    "due_text": f"{p.get('by', '')} ({how})", "signal": p.get("on_signal", ""), "source": src})
    return {"assumptions": assumptions, "instruments": instruments, "decision_points": dps}


def write(rows: dict[str, list[dict]], out: Path) -> dict[str, Path]:
    out.mkdir(parents=True, exist_ok=True)
    cols = {"assumptions": case_columns("assumptions"), "instruments": case_columns("instruments"),
            "decision_points": DP_COLUMNS}
    paths = {}
    for name, rs in rows.items():
        p = out / f"{name}.csv"
        with p.open("w", encoding="utf-8", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=cols[name])
            wr.writeheader()
            wr.writerows(rs)
        paths[name] = p
    return paths


def validate(out: Path, t: dict) -> list[str]:
    """Problems found (empty = valid): headers equal the case files', ids resolve, owners exist, dates are ISO."""
    errs = []
    read = {}
    for name in ("assumptions", "instruments", "decision_points"):
        with (out / f"{name}.csv").open(encoding="utf-8", newline="") as f:
            r = csv.reader(f)
            header = next(r)
            read[name] = [dict(zip(header, row)) for row in r]
        want = DP_COLUMNS if name == "decision_points" else case_columns(name)
        if header != want:
            errs.append(f"{name}.csv header {header} != case {want}")
    d = t.get("debrief", {})
    if len(read["instruments"]) != len(d.get("tripwires", [])):
        errs.append("one instrument per tripwire expected")
    if len(read["decision_points"]) != len(d.get("decision_points", [])):
        errs.append("one row per decision point expected")
    aids = {a["assumption_id"] for a in read["assumptions"]}
    if len(aids) != len(read["assumptions"]):
        errs.append("duplicate assumption_id")
    for ins in read["instruments"]:
        if ins["assumption_id"] not in aids:
            errs.append(f"instrument {ins['instrument_id']} points to missing assumption {ins['assumption_id']}")
        for k in ("holding", "weakened", "not_holding", "cadence", "look_at"):
            if not ins[k].strip():
                errs.append(f"instrument {ins['instrument_id']} has empty {k}")
        if ins["data_file"] and not (CSV_DIR / ins["data_file"]).exists():
            errs.append(f"instrument {ins['instrument_id']} data_file {ins['data_file']} not in the case")
    names = {p["name"]: p["role"] for p in table("people")}
    decisions = {r["decision_id"] for r in table("decisions")} | {t.get("move_id", "")}
    for a in read["assumptions"]:
        if a["owner"] not in names:
            errs.append(f"assumption {a['assumption_id']} owner {a['owner']} not in people.csv")
        if a["decision_id"] not in decisions:
            errs.append(f"assumption {a['assumption_id']} decision {a['decision_id']} unknown")
    for p in read["decision_points"]:
        if names.get(p["owner"]) != p["owner_role"]:
            errs.append(f"decision point {p['decision_point_id']} owner/role not in people.csv")
        try:
            dt.date.fromisoformat(p["due"])
        except ValueError:
            errs.append(f"decision point {p['decision_point_id']} due {p['due']!r} is not ISO")
        if not p["signal"].strip():
            errs.append(f"decision point {p['decision_point_id']} has no signal")
    return errs


DUE_CASES = [  # (text in the debrief's "by" field, run date, expected due date)
    ("2026-12-05", "2026-11-28", "2026-12-05"),
    ("2026-12-15, or 2026-12-10 at the latest", "2026-11-28", "2026-12-10"),
    ("2027-02 (Feb 2027 tender review)", "2026-11-28", "2027-02-28"),
    ("2027-01 (January leadership review)", "2026-11-28", "2027-01-31"),
    ("January 2027 leadership review", "2026-11-28", "2027-01-31"),
    ("before February 2027", "2026-11-28", "2027-01-31"),
    ("Sept 2027", "2026-11-28", "2027-09-30"),
    ("next leadership weekly", "2026-11-28", "2026-12-29"),
]


def selftest() -> None:
    bad = [(txt, parse_due(txt, rd)[0], want) for txt, rd, want in DUE_CASES if parse_due(txt, rd)[0] != want]
    if bad:
        raise SystemExit(f"FAIL due-date parsing: {bad}")
    print(f"selftest OK: {len(DUE_CASES)} due-date cases (ISO, YYYY-MM, month name, 'before', no date)")


def export(t: dict, out: Path | None = None) -> Path:
    out = out or Path(__file__).resolve().parent.parent / "runs" / t["run_id"] / "export"
    write(build(t), out)
    errs = validate(out, t)
    if errs:
        raise ValueError("export invalid:\n  " + "\n  ".join(errs))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript", nargs="?")
    ap.add_argument("--check", action="store_true", help="build in a temp dir and validate; write nothing")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    if not a.transcript:
        sys.exit(0 if a.selftest else ap.error("transcript required"))
    t = json.loads(Path(a.transcript).read_text(encoding="utf-8"))
    if a.check:
        with tempfile.TemporaryDirectory() as tmp:
            out = export(t, Path(tmp))
            n = {k: len(v) for k, v in build(t).items()}
        print(f"export OK for {t['run_id']}: columns match the case files; rows {n}")
    else:
        out = export(t)
        print(f"wrote {out}")
