"""Traceability of a run's findings: does every citation exist, and does every number come from the data?

A number in a finding counts as traced if, within 1%, it equals a number in a fact the finding cites or in the
ledger, directly or at a thousand or million scale ("EUR 6.2M" = 6200000). Years 2020 to 2030 are dates, not
quantities, and are not counted. Citations may be a fact id, a whole file ("x.csv": valid but coarse) or a ledger
key ("LEDGER:<key>"). Kill criterion 2: more than 10% untraced numbers.
Usage: python -I eval/trace.py runs/<id>/transcript.json [--strict] [--min-traced=90]
(--strict: exit 1 on a missing citation; --min-traced: exit 1 below that share of traced numbers)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import rag  # noqa: E402
from sim.data import CSV_DIR  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402

NUM = re.compile(r"(?<![\w.])\d+(?:,\d{3})*(?:\.\d+)?")


def _vals(text: str) -> list[float]:
    out = []
    for n in NUM.findall(text or ""):
        try:
            out.append(float(n.replace(",", "")))
        except ValueError:
            pass
    return out


def _is_year(v: float) -> bool:
    return v.is_integer() and 2020 <= v <= 2030


def _traced(v: float, pool: list[float]) -> bool:
    for p in pool:
        for scale in (1, 1e3, 1e6):
            q = v * scale
            if abs(q - p) <= max(0.01 * abs(p), 1e-9) or (abs(p) < 100 and abs(q - p) < 0.051):
                return True
    return False


def _resolve(cite: str):
    """('fact'|'file'|'ledger'|None, text) for one citation."""
    f = rag.by_id(cite)
    if f:
        return "fact", f["text"]
    if cite.startswith("LEDGER:"):
        state = baseline_state()
        key = cite.split(":", 1)[1]
        return ("ledger", json.dumps(state[key])) if key in state else (None, "")
    if cite.endswith(".csv") and (CSV_DIR / cite).exists():
        return "file", " ".join(x["text"] for x in rag.facts() if x["id"].startswith(cite))
    return None, ""


def trace(t: dict) -> dict:
    ledger_pool = _vals(json.dumps(baseline_state())) + _vals(t["move"]["text"])  # the move is given to every actor
    missing, coarse, total_n, traced_n, untraced = [], [], 0, 0, []
    findings = t["debrief"].get("findings", [])
    for f in findings:
        pool = list(ledger_pool)
        for c in f.get("cites", []):
            kind, text = _resolve(c)
            if kind is None:
                missing.append(c)
            elif kind == "file":
                coarse.append(c)
            pool += _vals(text) + _vals(c)
        for v in _vals(f.get("finding", "")):
            if _is_year(v):
                continue
            total_n += 1
            if _traced(v, pool):
                traced_n += 1
            else:
                untraced.append((f.get("id"), v))
    return {"run_id": t["run_id"], "findings": len(findings), "citations_missing": missing, "citations_file_level": coarse,
            "numbers": total_n, "numbers_traced": traced_n,
            "traced_pct": round(100 * traced_n / total_n, 1) if total_n else 100.0, "untraced": untraced}


if __name__ == "__main__":
    strict = "--strict" in sys.argv
    min_traced = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--min-traced=")), None)
    rc = 0
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        r = trace(json.loads(Path(p).read_text(encoding="utf-8")))
        print(json.dumps(r))
        if strict and r["citations_missing"]:
            rc = 1
        if min_traced is not None and r["traced_pct"] < min_traced:
            print(f"traced {r['traced_pct']}% < {min_traced}%: untraced {r['untraced']}")
            rc = 1
    sys.exit(rc)
