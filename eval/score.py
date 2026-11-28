"""Recall of the frozen answer key: which hidden weaknesses did a set of findings expose?

An LLM judge (fixed model, temperature 0) maps each key item to at most one finding that states the same mechanism,
not just the same topic. Usage:
  python -I eval/score.py runs/<run_id>/transcript.json [...]     score runs (simulation or baseline)
  python -I eval/score.py --check                                 sanity: key itself -> 9/9, empty -> 0/9
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm  # noqa: E402

KEY = json.loads((ROOT / "eval" / "answer_key.json").read_text(encoding="utf-8"))
JUDGE = llm.STRONG


def score(findings: list[dict], label: str = "") -> dict:
    if not findings:
        return {"label": label, "recall": 0, "n_key": len(KEY["items"]), "n_findings": 0, "items": []}
    fl = [{"id": f.get("id") or f"F{i + 1}", "finding": f.get("finding", "")} for i, f in enumerate(findings)]
    msgs = [
        {"role": "system", "content": "You grade a strategy simulation against an answer key. For each key item, find the ONE "
                                      "finding that states the same causal mechanism (same actors or levers, same direction). "
                                      "Same topic is not enough: a finding that mentions incentives but not that they pay "
                                      "for the US instead of the move does not match an item about that. If none matches, "
                                      "use null. Answer with one JSON object only."},
        {"role": "user", "content": f"KEY ITEMS:\n{json.dumps([{'id': k['id'], 'weakness': k['weakness']} for k in KEY['items']], ensure_ascii=False)}\n\n"
                                    f"FINDINGS:\n{json.dumps(fl, ensure_ascii=False)}\n\n"
                                    'JSON: {"items": [{"key_id": str, "finding_id": str or null, "why": "max 20 words"}]}'},
    ]
    out = llm.chat_json(msgs, model=JUDGE, seed=0, temperature=0.0, tag=f"judge:{label}")
    items = out.get("items", [])
    ids = {f["id"] for f in fl}
    hits = [i for i in items if i.get("finding_id") in ids]
    return {"label": label, "recall": len(hits), "n_key": len(KEY["items"]), "n_findings": len(fl),
            "judge": JUDGE, "items": items}


def check() -> int:
    as_findings = [{"id": f"F{i + 1}", "finding": k["weakness"]} for i, k in enumerate(KEY["items"])]
    full = score(as_findings, "sanity-key")
    empty = score([], "sanity-empty")
    ok = full["recall"] == full["n_key"] and empty["recall"] == 0
    print(f"{'ok  ' if full['recall'] == full['n_key'] else 'FAIL'} key scored against itself: {full['recall']}/{full['n_key']}")
    print(f"{'ok  ' if empty['recall'] == 0 else 'FAIL'} empty findings: {empty['recall']}/{empty['n_key']}")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    for p in sys.argv[1:]:
        t = json.loads(Path(p).read_text(encoding="utf-8"))
        s = score(t["debrief"].get("findings", []), t["run_id"])
        print(json.dumps({"run_id": t["run_id"], "recall": f"{s['recall']}/{s['n_key']}", "n_findings": s["n_findings"],
                          "matched": [i["key_id"] for i in s["items"] if i.get("finding_id")]}))
