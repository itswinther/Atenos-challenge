"""Self-test of web/server.py: stub live API, no network, no key. Plays a full game, checks free-text cleaning, the
per-IP limit and the cap fallback (cap 0 -> replay only). Run: python -I web/selftest.py"""
import json
import os
import socket
import subprocess
import sys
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
    check(len(g["options"]) == 3, "options shown")
    if g["mode"] == "live":
        check(call(port, f"/api/game/{gid}/round", {})[0] == 400, "empty response refused")
    check(call(port, f"/api/game/{gid}/round", {"free_text": "ok\x07\n" + "y" * 500})[0] == 202, "last response")
    g = wait_idle(port, gid)
    check(g["finished"] and g["outcome"] and g["outcome"]["waterfall"], "outcome")
    check(g["mode"] != "live" or len(g["responses"][-1]) <= 300 and "\x07" not in g["responses"][-1], "free text cleaned and capped")
    return g


p, port = serve(WEB_GAMES_PER_IP_HOUR=2)
try:
    check(call(port, "/chat", {"message": "hi"})[1].get("reply"), "/chat")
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
print("web selftest ok")
