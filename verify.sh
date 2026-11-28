#!/usr/bin/env bash
# One command that says whether the whole project works.
# Add this project's real checks as `step` lines below. Keep it fast.
set -u
cd "$(dirname "$0")"
log="$(mktemp)"
trap 'rm -f "$log"' EXIT
fail=0
steps=0
step() {
  local name="$1"; shift
  steps=$((steps + 1))
  if "$@" >"$log" 2>&1; then
    echo "ok    $name"
  else
    echo "FAIL  $name"
    tail -n 15 "$log" | sed 's/^/      /'
    fail=1
  fi
}

# step "tests"            <test command>
# step "build"            <build command>
# step "main flow"        <scripted end-to-end run>
# step "baseline is zero" <do-nothing run scores 0>

# Python from the project venv (uv). Install: uv venv .venv  (standard library only so far)
if [ -x .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python.exe
elif [ -x .venv/bin/python ]; then PY=.venv/bin/python
else echo "FAIL  no .venv: run 'uv venv .venv'"; echo FAIL; exit 1; fi
export PYTHONIOENCODING=utf-8

step "case data present (31 CSVs)" bash -c '[ "$(ls data/vireon/csv/*.csv | wc -l)" -eq 31 ]'
step "ledger reproduces the tariff brief" "$PY" -I sim/ledger.py --check
step "ledger baseline state builds"       "$PY" -I sim/ledger.py
REC=runs/sea-all-in-haiku-s1-r3/transcript.json
step "scorer sanity: key 9/9, empty 0/9 (offline)" env COUNTERPLAY_OFFLINE=1 "$PY" -I eval/score.py --check
step "recorded run replays offline"     env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/engine.py --move sea-all-in --rounds 3 --seed 1 --model haiku
step "recorded run: every citation resolves, >=90% numbers traced" "$PY" -I eval/trace.py "$REC" --strict --min-traced=90
step "answer key is valid JSON, 9 items"  "$PY" -I -c "import json; k=json.load(open('eval/answer_key.json',encoding='utf-8')); assert len(k['items'])==9, len(k['items'])"
LIVE=runs/rit-live-sea-all-in-s1/transcript.json
step "export date parsing self-test"       "$PY" -I sim/export.py --selftest
step "html report self-test"               "$PY" -I sim/html_report.py --selftest
step "live seat replays offline (picks 1,3,2)" env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/live.py --script 1,3,2
step "typed live seat replays offline (split, picks 2,1,1)" env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/live.py --typed --move split --seed 1 --script 2,1,1 --run-id live-typed-split-s1
step "leadership brief builds offline from runs/" "$PY" -I sim/brief.py
step "leadership brief: every number traces to a file in runs/" "$PY" -I sim/brief.py --check
step "live run export matches case columns" "$PY" -I sim/export.py "$LIVE" --check
step "live run html report renders"        "$PY" -I sim/html_report.py "$LIVE" --check
step "backtest masks cover all 31 CSVs"    "$PY" -I eval/backtest.py --masks
step "backtest leak probe: 0 leaks"        "$PY" -I eval/backtest.py --probe
step "backtest judge sanity (offline)"     env COUNTERPLAY_OFFLINE=1 "$PY" -I eval/backtest.py --check
step "backtest runs saw no later facts"    "$PY" -I eval/backtest.py --audit
step "backtest scores replay offline"      env COUNTERPLAY_OFFLINE=1 "$PY" -I eval/backtest.py --score
step "backtest leadership-baseline scores replay offline" env COUNTERPLAY_OFFLINE=1 "$PY" -I eval/backtest.py --score --lead
step "world model unit checks"            "$PY" -I sim/world.py
step "engine selftest (fake LLM, offline)" "$PY" -I sim/engine.py --selftest
step "hold run replays offline"           env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/engine.py --move hold --typed --run-id eng-hold-s1
step "hold run: euros, bounds, guards"    "$PY" -I sim/engine.py --check runs/eng-hold-s1/transcript.json
step "hold run: citations resolve, >=90% traced" "$PY" -I eval/trace.py runs/eng-hold-s1/transcript.json --strict --min-traced=90
step "us typed run replays offline"       env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/engine.py --move us-all-in --typed --run-id eng-us-all-in-s1
step "us run: euros, bounds, guards"      "$PY" -I sim/engine.py --check runs/eng-us-all-in-s1/transcript.json
step "typed run replays offline"          env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/engine.py --move sea-all-in --typed --run-id eng-sea-all-in-s1
step "typed run: waterfall = total, >=80% lever effects valid" "$PY" -I sim/engine.py --check runs/eng-sea-all-in-s1/transcript.json
step "typed run: citations resolve, >=90% traced" "$PY" -I eval/trace.py runs/eng-sea-all-in-s1/transcript.json --strict --min-traced=90
step "silo run replays offline"           env COUNTERPLAY_OFFLINE=1 "$PY" -I sim/engine.py --move sea-all-in --rounds 3 --seed 1 --model haiku --view silo --run-id asym-silo-s1
step "ensemble selftest"                   "$PY" -I eval/ensemble.py --selftest
step "compare summary replays offline"    bash -c 'd="$(mktemp -d)"; env COUNTERPLAY_OFFLINE=1 "$0" -I eval/compare.py --n 3 --rounds 3 --out-json "$d/c.json"; r=$?; rm -rf "$d"; exit $r' "$PY"
step "typed compare summary (5 moves x 8 seeds) replays offline" bash -c 'd="$(mktemp -d)"; env COUNTERPLAY_OFFLINE=1 "$0" -I eval/compare.py --typed --moves hold,sea-all-in,us-all-in,split,staged --n 8 --rounds 3 --no-score --no-cluster --out-json "$d/t.json"; r=$?; rm -rf "$d"; exit $r' "$PY"
step "typed cmp runs: euros check (seed 2, all moves)" bash -c 'for m in hold sea-all-in us-all-in split staged; do "$0" -I sim/engine.py --check runs/cmp-$m-s2-typed/transcript.json || exit 1; done' "$PY"
step "framing probe run: euros check (sea-all-in-defend s2)" "$PY" -I sim/engine.py --check runs/cmp-sea-all-in-defend-s2-typed/transcript.json
step "lane 5 tests (stub + engine levers)" "$PY" -I tests/test_policy.py
step "policy reproducibility (stub, do nothing=0)" "$PY" -I tests/repro_check.py
step "reward red-team on world v2.2"       "$PY" -I tests/test_redteam.py --world sim.world
step "held-out v4 (freeze 6) replays"      "$PY" -I eval/heldout.py --replay
step "rule model rebuilds every typed play exactly" "$PY" -I tests/rule_check.py --rules runs/pol-rules-n8d/rules.json
step "visibility map: every fact classified" "$PY" -I sim/visibility.py --check
step "leadership baseline replays offline" env COUNTERPLAY_OFFLINE=1 "$PY" -I eval/baseline.py --seed 1 --view leadership --run-id asym-baseline-lead-s1
step "web demo server selftest (stub API, no network)" "$PY" -I web/selftest.py

if [ "$steps" -eq 0 ]; then
  echo "FAIL  no checks configured yet: add at least one step line to verify.sh"
  fail=1
fi
if [ "$fail" -eq 0 ]; then echo PASS; else echo FAIL; fi
exit "$fail"
