"""Self-test of web/server.py: stub live API, no network, no key. Plays a full game, checks free-text cleaning, the
per-IP limit and the cap fallback (cap 0 -> replay only). Run: python -I web/selftest.py"""
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def call(port, path, body=None):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def raw(port, path):
    """(status, content-type, bytes) of a GET, without JSON decoding."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), e.read()


def serve(**env):
    port = free_port()
    e = {**os.environ, "PORT": str(port), "COUNTERPLAY_FAKE": "1", "FAKE_LIVE_DELAY": "0.05", "DATA_DIR": "/nonexistent",
         "OPENROUTER_API_KEY": "", **{k: str(v) for k, v in env.items()}}
    e.pop("COUNTERPLAY_OFFLINE", None) if "COUNTERPLAY_OFFLINE" not in env else None
    p = subprocess.Popen([sys.executable, "-I", str(HERE / "server.py")], env=e, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try:
            if call(port, "/health")[0] == 200:
                return p, port
        except OSError:
            time.sleep(0.1)
    p.kill(); raise SystemExit("FAIL server did not start")


def wait_idle(port, gid):
    for _ in range(100):
        d = call(port, f"/api/game/{gid}")[1]
        if d["status"] == "idle":
            return d
        time.sleep(0.05)
    raise SystemExit("FAIL round did not finish")


def check(c, msg):
    if not c:
        raise SystemExit("FAIL " + msg)


def play(port, body):
    code, g = call(port, "/api/game", body)
    check(code == 200, f"create game {code} {g}")
    gid = g["id"]
    for r in range(3):
        check(call(port, f"/api/game/{gid}/round", {"pick": 1} if r else {})[0] == 202, "round start")
        g = wait_idle(port, gid)
        check(not g["error"] and g["rounds_done"] == r + 1, f"round {r + 1}: {g['error']}")
        check(all(x["cites"] for x in g["rounds"][-1]["reactions"]), "citations present")
        rd = g["rounds"][-1]
        check(all(k in rd for k in ("surprise_detail", "chains", "round_waterfall")), "round has the contract fields")
        check(set(rd["surprise_detail"]) == {"event", "plausible_because", "cites"}, "surprise_detail shape")
        check(all(k in x for x in rd["reactions"] for k in ("why", "early_signal", "lever_effects", "cites")), "reaction fields")
    check(len(g["options"]) == 3, "options shown")
    if g["mode"] == "live":
        check(call(port, f"/api/game/{gid}/round", {})[0] == 400, "empty response refused")
    check(call(port, f"/api/game/{gid}/round", {"free_text": "ok\x07\n" + "y" * 500})[0] == 202, "last response")
    g = wait_idle(port, gid)
    check(g["finished"] and g["outcome"] and g["outcome"]["rows"], "outcome")
    check(g["mode"] != "live" or len(g["responses"][-1]) <= 300 and "\x07" not in g["responses"][-1], "free text cleaned and capped")
    return g


BRIEF = tempfile.mkdtemp()
p, port = serve(WEB_GAMES_PER_IP_HOUR=2, BRIEF_DIR=BRIEF)
try:
    check(call(port, "/chat", {"message": "hi"})[1].get("reply"), "/chat")
    # /api/decide and the playbook: 404 while nothing is built, then served as-is
    code, d = call(port, "/api/decide")
    check(code == 404 and d == {"error": "decide.json not built"}, "decide 404")
    check(raw(port, "/playbook")[0] == 404 and raw(port, "/brief")[0] == 404, "playbook 404 when not built")
    (Path(BRIEF) / "decide.json").write_text('{"headline": {"best_move": "split"}, "moves": []}', encoding="utf-8")
    (Path(BRIEF) / "index.html").write_text("<!doctype html><title>pb</title>", encoding="utf-8")
    code, d = call(port, "/api/decide")
    check(code == 200 and d["headline"]["best_move"] == "split", "decide 200")
    for path in ("/playbook", "/brief"):
        code, ct, body = raw(port, path)
        check(code == 200 and ct.startswith("text/html") and b"<title>pb</title>" in body, path + " served")
    # /static whitelist
    for path in ("/static/app.js", "/static/app.css"):
        if (HERE / path.split("/")[-1]).exists():
            code, ct, body = raw(port, path)
            check(code == 200 and body == (HERE / path.split("/")[-1]).read_bytes(), path + " allowed")
            check(ct.startswith("application/javascript" if path.endswith("js") else "text/css"), path + " content type")
    fonts = [f for f in (HERE / "fonts").glob("*") if f.suffix in (".woff2", ".txt")] if (HERE / "fonts").is_dir() else []
    for f in fonts[:2]:
        code, ct, body = raw(port, "/static/fonts/" + f.name)
        check(code == 200 and body == f.read_bytes(), f"font {f.name} allowed")
        check(ct.startswith("font/woff2" if f.suffix == ".woff2" else "text/plain"), "font content type")
    for path in ("/static/index.html", "/static/server.py", "/static/selftest.py", "/static/../server.py", "/static/%2e%2e/server.py",
                 "/static/..%2fserver.py", "/static/fonts/../server.py", "/static/fonts/%2e%2e/server.py", "/static/fonts/a.exe",
                 "/static/fonts/", "/static/", "/static/fonts/x.py", "/static/app.js/..", "/static/contract.md",
                 "/static/fonts/..%5cserver.py", "/static/..%5cserver.py"):
        check(raw(port, path)[0] == 404, "static denied: " + path)
    g = play(port, {"move": "split"})
    check(g["mode"] == "live", "live mode")
    check(call(port, "/api/game", {"move": "nope"})[0] == 400, "unknown move refused")
    play(port, {"move": "hold"})
    code, d = call(port, "/api/game", {"move": "staged"})
    check(code == 429 and d.get("can_replay"), "per-IP limit")
    code, g = call(port, "/api/game", {"replay": True})
    check(code == 200 and g["mode"] == "replay", "replay allowed past the limit")
finally:
    p.kill()
p, port = serve(COUNTERPLAY_DEMO_CAP_USD=0)
try:
    check(call(port, "/api/config")[1]["live"] is False, "cap 0 turns live off")
    g = play(port, {"move": "split"})
    check(g["mode"] == "replay", "cap reached: game is a replay")
finally:
    p.kill()
# Lever labels: one server-side map that covers every lever in the recorded runs, and the real (offline replay) game
# carries the new round fields with this round's actor euros summing to the recorded transcript's.
sys.path.insert(0, str(HERE))
os.environ["COUNTERPLAY_FAKE"] = "1"
import server  # noqa: E402
levers = set()
for tf in (HERE.parent / "runs").glob("*/transcript.json"):
    try:
        t = json.loads(tf.read_text(encoding="utf-8"))
    except ValueError:
        continue
    levers |= {w.get("lever") for w in t.get("waterfall") or []}
check(levers and all(l in server.LEVER_LABELS for l in levers), f"lever labels cover {sorted(levers - set(server.LEVER_LABELS))}")
rec = HERE.parent / "runs" / "live-typed-split-s1" / "transcript.json"
if rec.exists() and (HERE.parent / "runs" / "cache").is_dir() and (HERE.parent / "runs" / "eng-hold-s1").is_dir():
    rt = json.loads(rec.read_text(encoding="utf-8"))
    e = {**os.environ, "COUNTERPLAY_OFFLINE": "1", "DATA_DIR": "/nonexistent", "OPENROUTER_API_KEY": ""}
    e.pop("COUNTERPLAY_FAKE", None)
    port = free_port()
    p = subprocess.Popen([sys.executable, "-I", str(HERE / "server.py")], env={**e, "PORT": str(port)}, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                if call(port, "/health")[0] == 200:
                    break
            except OSError:
                time.sleep(0.1)
        code, g = call(port, "/api/game", {"replay": True})
        check(code == 200 and g["mode"] == "replay", "real replay game")
        gid = g["id"]
        for r in range(4):
            check(call(port, f"/api/game/{gid}/round", {})[0] == 202, "real replay round start")
            for _ in range(300):
                g = call(port, f"/api/game/{gid}")[1]
                if g["status"] == "idle":
                    break
                time.sleep(0.1)
            check(not g["error"], "real replay: " + g["error"])
        check(g["finished"] and len(g["rounds"]) == 3, "real replay finished")
        for rd in g["rounds"]:
            n = rd["round"]
            check(all(x["why"] and x["lever_effects"] and all(k in x["lever_effects"][0] for k in ("lever", "lever_label", "change"))
                      for x in rd["reactions"] if x["lever_effects"]), f"round {n} why and lever_effects")
            check(any(x["early_signal"] for x in rd["reactions"]) and rd["chains"] and rd["round_waterfall"], f"round {n} fields")
            check(n == 3 or rd["surprise_detail"]["plausible_because"], f"round {n} surprise_detail")
            check(all(w["lever_label"] and w["lever_label"] != w["lever"] for w in rd["round_waterfall"]), "lever_label on waterfall rows")
            skip = ("vireon", "vireon_move")
            got = sum(w["eur"] for w in rd["round_waterfall"] if w["actor_id"] not in skip)
            want = sum(w["eur"] for w in rt["waterfall"] if w["round"] == n and w["actor_id"] not in skip)
            check(abs(got - want) < 0.05, f"round {n} actor euros {got} vs transcript {want}")
        check(all(r.get("lever_label") for r in g["outcome"]["rows"]) and g["outcome"]["reconciles"], "outcome rows labelled, reconciles")
    finally:
        p.kill()
print("web selftest ok")
