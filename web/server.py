"""Counterplay live demo server (stdlib only). Judges play a move round by round in the browser.

Routes: GET / (page), GET /health, POST /chat (Maritime contract), POST /api/game, POST /api/game/<id>/round,
GET /api/game/<id>, GET /api/config, GET /api/decide (runs/brief/decide.json), GET /playbook and /brief,
GET /static/app.js|app.css and /static/fonts/*.woff2|.txt (whitelist).
Env: PORT (8080), OPENROUTER_API_KEY (used by sim/llm.py only, never logged), COUNTERPLAY_DEMO_CAP_USD (2.00),
COUNTERPLAY_OFFLINE=1 (replay only), COUNTERPLAY_FAKE=1 (stub API, self-test), WEB_MAX_CONCURRENT (2),
WEB_GAMES_PER_IP_HOUR (20), DATA_DIR (/data; finished games are written there if it is writable).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
import threading
import time
import unicodedata
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import game_api  # noqa: E402

API, API_KIND = game_api.load()
MOVES = game_api.moves()
MOVE_IDS = {m["id"] for m in MOVES}
TOTAL_ROUNDS = 3
MAX_TEXT = 300
MAX_CONCURRENT = int(os.environ.get("WEB_MAX_CONCURRENT", "2"))
PER_IP_HOUR = int(os.environ.get("WEB_GAMES_PER_IP_HOUR", "20"))
CAP_USD = float(os.environ.get("COUNTERPLAY_DEMO_CAP_USD", "2.00"))
RESERVE_USD = 0.05  # assumed spend of one running round, held back against the cap
SPEND_FILE = ROOT / "runs" / "spend.jsonl"
DATA_DIR = Path(os.environ.get("DATA_DIR", "/data"))
# The recorded game the page replays when live play is off: move, seed, the picks the recording was made with.
REPLAY = {"move": os.environ.get("REPLAY_MOVE", "split"), "seed": int(os.environ.get("REPLAY_SEED", "1")),
          "picks": [int(x) for x in os.environ.get("REPLAY_PICKS", "2,1,1").split(",")]}
MAX_GAMES_KEPT = 300
BRIEF_DIR = Path(os.environ.get("BRIEF_DIR") or ROOT / "runs" / "brief")  # BRIEF_DIR: selftest only
STATIC_TOP_FILES = {"app.js", "app.css"}
STATIC_TOP = {".js": "application/javascript", ".css": "text/css"}
STATIC_FONT_EXT = {".woff2": "font/woff2", ".txt": "text/plain"}


class SpendMeter:
    """Spend made by this process: new lines that sim/llm.py appends to runs/spend.jsonl after the server started."""

    def __init__(self, path: Path):
        self.path, self.lock, self.total = path, threading.Lock(), 0.0
        self.offset = path.stat().st_size if path.exists() else 0

    def read(self) -> float:
        with self.lock:
            if not self.path.exists():
                return self.total
            with open(self.path, "rb") as f:
                f.seek(self.offset)
                chunk = f.read()
            end = chunk.rfind(b"\n")
            if end < 0:
                return self.total
            for line in chunk[:end + 1].splitlines():
                try:
                    self.total += float(json.loads(line).get("cost_usd") or 0.0)
                except (ValueError, AttributeError):
                    pass
            self.offset += end + 1
            return self.total


METER = SpendMeter(SPEND_FILE)
LOCK = threading.Lock()
SCHED = threading.Condition(LOCK)
GAMES: dict[str, dict] = {}
IP_LOG: dict[str, list[float]] = {}
GLOBAL_HOUR = int(os.environ.get("COUNTERPLAY_GLOBAL_GAMES_HOUR", "30"))  # all visitors together
QUEUE: list[str] = []      # game ids waiting for a model-call slot, FIFO
RUNNING: set[str] = set()


def offline() -> bool:
    return os.environ.get("COUNTERPLAY_OFFLINE") == "1"


CAP_HIT = False  # set once the demo cap forced offline, so the page can say "spend cap reached", not "offline"


def live_enabled() -> bool:
    global CAP_HIT
    if offline():
        return False
    if METER.read() + RESERVE_USD * len(RUNNING) >= CAP_USD:
        os.environ["COUNTERPLAY_OFFLINE"] = "1"  # from now on sim/llm.py can only replay its cache
        CAP_HIT = True
        return False
    return True


def clean_text(s) -> str:
    s = "".join(ch if unicodedata.category(ch)[0] != "C" else " " for ch in str(s or ""))
    return re.sub(r"\s+", " ", s).strip()[:MAX_TEXT]


def trust_proxy() -> bool:
    return os.environ.get("TRUST_PROXY", "0") == "1"


_FIRST_REQ = [True]


def peer_kind(ip: str) -> str:
    """Coarse class of an address, so logs never carry a full IP."""
    import ipaddress
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return "unknown"
    return "loopback" if a.is_loopback else "private" if a.is_private else "public"


def log_first_request(h: BaseHTTPRequestHandler) -> None:
    if _FIRST_REQ[0]:
        _FIRST_REQ[0] = False
        hops = [x for x in h.headers.get("X-Forwarded-For", "").split(",") if x.strip()]
        sys.stderr.write(f"[web] first request: socket peer is {peer_kind(h.client_address[0])}, "
                         f"X-Forwarded-For hops={len(hops)}, trust_proxy={trust_proxy()}\n")


def client_ip(h: BaseHTTPRequestHandler) -> str:
    """Behind Maritime's proxy the socket peer is the proxy, so take the RIGHTMOST X-Forwarded-For hop: the one the
    proxy itself appended. Client-supplied hops sit to its left and are ignored, so they cannot dodge the limit.
    TRUST_PROXY=0 ignores the header (direct exposure)."""
    xff = h.headers.get("X-Forwarded-For", "") if trust_proxy() else ""
    hops = [x.strip() for x in xff.split(",") if x.strip()]
    return (hops[-1] if hops else h.client_address[0]) or "?"


# The single source of lever names (the UI keeps no map of its own). Covers every lever key in runs/*/transcript.json.
LEVER_LABELS = {
    "hr_effort_index": "Harbor Ridge selling effort", "us_win_rate_pct": "US win rate on deals",
    "us_service_renewal_rate_pct": "US service renewals", "us_volume_change_pct": "US volume",
    "sea_volume_change_pct": "Southeast Asia volume", "sales_effort_sea_index": "Southeast Asia sales effort",
    "us_price_protection_accounts": "US accounts given price protection", "brno_us_hours_week": "Brno hours on US orders",
    "sea_price_vs_local": "Southeast Asia price versus local makers", "sea_spend_eur_m": "Spend in Southeast Asia",
    "us_spend_eur_m": "Spend in the US", "us_separator_surcharge_pct": "US separator surcharge",
    "us_pump_surcharge_pct": "US pump surcharge", "us_duty_process_pct": "US duty on separators",
    "us_duty_pumps_pct": "US duty on pumps"}


def lever_label(k) -> str:
    k = str(k or "")
    return LEVER_LABELS.get(k) or k.replace("_", " ")


def _num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def norm_round(r: dict, seed: int = 1, prev_vs_hold: float | None = 0.0) -> dict:
    """Map the API's round dict to what the page shows (contract: web/contract.md); tolerant to a few key names."""
    reacts = []
    for x in r.get("reactions", []) or []:
        cites = x.get("cites") or x.get("citations") or []
        if isinstance(cites, str):
            cites = [cites]
        les = [{"lever": str(e.get("lever", "")), "lever_label": lever_label(e.get("lever")), "change": _num(e.get("change"))}
               for e in (x.get("lever_effects") or []) if isinstance(e, dict)]
        reacts.append({"actor_id": str(x.get("actor_id", "")), "actor_name": str(x.get("actor_name") or x.get("actor_id", "")),
                       "side": str(x.get("side", "")), "reaction": str(x.get("reaction", "")),
                       "cites": [str(c) for c in cites], "why": str(x.get("why") or ""),
                       "early_signal": str(x.get("early_signal") or ""), "lever_effects": les})
    opts = [{"response": str(o.get("response", "")), "pros": str(o.get("pros", "")), "cons": str(o.get("cons", ""))}
            for o in (r.get("options_full") or [])]
    eur = r.get("euros_vs_hold_eur")
    sd = r.get("surprise_detail") or {}
    surprise = str(r.get("surprise", ""))
    chains = [{"steps": [str(s) for s in (c.get("steps") or [])], "description": str(c.get("description", "")),
               "cites": [str(s) for s in (c.get("cites") or [])]} for c in (r.get("chains") or []) if isinstance(c, dict)]
    rwf = [{"actor_id": str(w.get("actor_id", "")), "lever": str(w.get("lever", "")), "lever_label": lever_label(w.get("lever")),
            "eur": _num(w.get("eur"))} for w in (r.get("round_waterfall") or [])]
    # The doing-nothing baseline for this round (the hold run on the same seed), so that on the board
    # sum(round_waterfall) - hold_round_eur = this round's change in euro_vs_hold. Without a hold run (stub API) it is
    # implied by that arithmetic and flagged as such.
    hb = hold_baseline(seed)
    rsum = sum(w["eur"] for w in rwf)
    if hb is not None and r.get("round") in hb["by_round"]:
        hold_r, hold_src = hb["by_round"][r.get("round")], hb["run_id"]
    elif eur is not None and prev_vs_hold is not None:
        hold_r, hold_src = round(rsum - (float(eur) - prev_vs_hold), 2), "implied"
    else:
        hold_r, hold_src = None, None
    return {"round": r.get("round"), "reactions": reacts, "world_update": str(r.get("world_update", "")),
            "hold_round_eur": hold_r, "hold_source": hold_src,
            "surprise": surprise,
            "surprise_detail": {"event": str(sd.get("event") or surprise), "plausible_because": str(sd.get("plausible_because", "")),
                                "cites": [str(c) for c in (sd.get("cites") or [])]},
            "chains": chains, "round_waterfall": rwf,
            "euro_vs_hold": None if eur is None else float(eur), "options": opts}


def agg_rows(wf: list[dict]) -> list[dict]:
    """Sum the waterfall by (actor, lever) over the rounds: one row per actor lever."""
    acc: dict[tuple[str, str], float] = {}
    for w in wf:
        k = (str(w.get("actor_id", "")), str(w.get("lever", "")))
        acc[k] = acc.get(k, 0.0) + float(w.get("eur") or 0)
    return [{"actor_id": k[0], "lever": k[1], "lever_label": lever_label(k[1]), "eur": round(v, 2)} for k, v in acc.items()]


def hold_baseline(seed: int) -> dict | None:
    """What the hold run (same seed, no move) does to the company versus the no-move world: its own waterfall."""
    if API_KIND != "real":
        return None
    for name in (f"eng-hold-s{seed}", f"cmp-hold-s{seed}-typed"):
        p = ROOT / "runs" / name / "transcript.json"
        if p.exists():
            h = json.loads(p.read_text(encoding="utf-8"))
            by_round: dict[int, float] = {}
            for w in h.get("waterfall") or []:
                r = max(1, int(w.get("round") or 0))          # round-0 rows count with round 1, as on the board
                by_round[r] = by_round.get(r, 0.0) + float(w.get("eur") or 0)
            return {"total": float(h["world_summary"]["total_change_eur"]), "rows": agg_rows(h.get("waterfall") or []),
                    "run_id": name, "by_round": {k: round(v, 2) for k, v in by_round.items()}}
    return None


def norm_outcome(o: dict, seed: int = 1) -> dict:
    wf = [{"round": w.get("round"), "actor_id": str(w.get("actor_id", "")), "lever": str(w.get("lever", "")),
           "eur": float(w.get("eur") or 0)} for w in (o.get("waterfall") or [])]
    vh = o.get("move_minus_hold_eur")
    vh = None if vh is None else float(vh)
    tot = o.get("total_vs_no_move_eur")
    rows = agg_rows(wf)
    move_sum = sum(r["eur"] for r in rows)
    hb = hold_baseline(seed)
    if hb is None and vh is not None:   # stub or no hold run on disk: the baseline is whatever closes the arithmetic
        hb = {"total": move_sum - vh, "rows": [], "run_id": "implied"}
    # result vs hold = (move's change vs the no-move world) - (hold's change vs the no-move world)
    reconciles = hb is not None and vh is not None and abs(move_sum - hb["total"] - vh) < 5.0
    finds = (o.get("debrief") or {}).get("findings") or []
    # The response picked after the last round lands in the company's rows of that round; it has no board column, so
    # the outcome carries it (the board's Vireon Total and the outcome line show it).
    last = max([int(w["round"] or 0) for w in wf] or [0])
    final_resp = round(sum(w["eur"] for w in wf if w["actor_id"] == "vireon" and int(w["round"] or 0) == last and last > 0), 2)
    return {"rows": rows, "move_sum_eur": round(move_sum, 2),
            "total_vs_no_move_eur": None if tot is None else float(tot),
            "hold_baseline_eur": None if hb is None else round(hb["total"], 2),
            "hold_rows": [] if hb is None else hb["rows"], "hold_source": None if hb is None else hb["run_id"],
            "reconciles": bool(reconciles), "vs_hold_eur": vh, "final_response_eur": final_resp,
            "per_round": [float(x) for x in (o.get("per_round_vs_hold_eur") or [])],
            "findings": [{"finding": str(f.get("finding", "")), "kind": str(f.get("kind", "")),
                          "euro_impact": str(f.get("euro_impact", ""))} for f in finds[:6]]}


def public(g: dict) -> dict:
    with LOCK:
        pos = QUEUE.index(g["id"]) + 1 if g["id"] in QUEUE else 0
        last = g["rounds"][-1] if g["rounds"] else None
        awaiting = bool(last) and g["status"] == "idle" and not g["finished"]
        return {"id": g["id"], "move": g["move"], "seed": g["seed"], "mode": g["mode"], "status": g["status"],
                "rounds": g["rounds"], "rounds_done": len(g["rounds"]), "total_rounds": TOTAL_ROUNDS,
                "options": last["options"] if awaiting else [], "responses": g["responses"],
                "queue_position": pos, "elapsed_s": round(time.time() - g["busy_since"], 1) if g["busy_since"] else 0,
                "actors": g["actors"], "outcome": g["outcome"], "error": g["error"], "finished": g["finished"],
                "replay_picks": REPLAY["picks"] if g["mode"] == "replay" else None}


def persist(g: dict) -> None:
    try:
        if DATA_DIR.is_dir() and os.access(DATA_DIR, os.W_OK):
            (DATA_DIR / f"game-{g['id']}.json").write_text(json.dumps(public(g)), encoding="utf-8")
    except OSError:
        pass


def actor_list() -> list[dict]:
    try:
        if os.environ.get("COUNTERPLAY_FAKE") == "1":
            raise ImportError
        from sim.actors import ACTORS
        return [{"id": a["id"], "name": a["name"]} for a in ACTORS]
    except Exception:  # noqa: BLE001
        import fake_live
        return [{"id": k, "name": v} for k, v in fake_live.ACTOR_NAMES.items()]


_TL = threading.local()


def _install_control_tap() -> None:
    """Remember, per thread, the control step's last output, so the page can show the citations behind the surprise.
    (play_round returns the surprise text only. Cleaner: lane 7 adds `surprise_cites` to the round dict.)"""
    if API_KIND != "real":
        return
    from sim import engine
    orig = engine.control_turn

    def tap(*a, **k):
        out = orig(*a, **k)
        _TL.control = out
        return out
    engine.control_turn = tap


_install_control_tap()


def surprise_info(res: dict) -> dict:
    c = getattr(_TL, "control", None) or {}
    sp = c.get("surprise") or {}
    cites = res.get("surprise_cites") or sp.get("cites") or []
    return {"cites": [str(x) for x in cites][:6], "why": str(sp.get("plausible_because", ""))[:400]}


def run_round(gid: str, pick, text) -> None:
    g = GAMES[gid]
    with SCHED:
        QUEUE.append(gid)
        g["status"], g["busy_since"] = "queued", time.time()
        while QUEUE[0] != gid or len(RUNNING) >= MAX_CONCURRENT:
            SCHED.wait(1.0)
        QUEUE.remove(gid)
        RUNNING.add(gid)
        g["status"], g["busy_since"] = "running", time.time()
        SCHED.notify_all()
    try:
        if g["mode"] == "live" and not live_enabled():
            raise RuntimeError("The live demo budget is used up. Start the replay instead.")
        _TL.control = None
        res = API.play_round(g["state"], pick=pick, free_text=text)
        out = norm_outcome(res.get("outcome") or API.outcome(g["state"]), g["seed"]) if res.get("done") else None
        with LOCK:
            if out is not None:
                g["outcome"], g["finished"] = out, True
            else:
                prev = g["rounds"][-1]["euro_vs_hold"] if g["rounds"] else 0.0
                nr = norm_round(res, g["seed"], prev)
                nr["surprise_info"] = surprise_info(res) if nr["surprise"] else {"cites": [], "why": ""}
                g["rounds"].append(nr)
    except Exception as e:  # noqa: BLE001
        msg = str(e)
        if "offline and not cached" in msg:
            msg = "That path was not recorded for the replay."
        with LOCK:
            g["error"] = re.sub(r"sk-[A-Za-z0-9_-]+", "[key]", msg)[:300]
            if g["responses"] and len(g["responses"]) >= len(g["rounds"]):
                g["responses"].pop()  # the response was not played; the visitor may pick again
    finally:
        with SCHED:
            RUNNING.discard(gid)
            g["status"], g["busy_since"] = "idle", 0
            SCHED.notify_all()
        if g["finished"]:
            persist(g)
            if isinstance(g["state"], dict) and str(g["state"].get("run_id", "")).startswith("web-"):
                shutil.rmtree(ROOT / "runs" / g["state"]["run_id"], ignore_errors=True)


def create_game(ip: str, body: dict) -> tuple[int, dict]:
    want_replay = bool(body.get("replay")) or not live_enabled()
    if want_replay:
        move, seed, mode = REPLAY["move"], REPLAY["seed"], "replay"
    else:
        move = str(body.get("move", ""))
        if move not in MOVE_IDS:
            return 400, {"error": "unknown move"}
        seed, mode = 1, "live"  # only eng-hold-s1 exists as the hold reference for euros vs hold
        with LOCK:
            now = time.time()
            for k in [k for k, v in IP_LOG.items() if not v or now - v[-1] >= 3600]:
                IP_LOG.pop(k)  # forget visitors idle for an hour
            if sum(1 for v in IP_LOG.values() for x in v if now - x < 3600) >= GLOBAL_HOUR:
                return 429, {"error": f"Limit: {GLOBAL_HOUR} live games per hour in total. Try the replay.",
                             "can_replay": True}
            log = [t for t in IP_LOG.get(ip, []) if now - t < 3600]
            if len(log) >= PER_IP_HOUR:
                return 429, {"error": f"Limit: {PER_IP_HOUR} live games per hour per visitor. Try the replay.",
                             "can_replay": True}
            IP_LOG[ip] = log + [now]
    try:
        state = API.new_game(move, seed)
    except Exception as e:  # noqa: BLE001
        return 500, {"error": f"could not start: {str(e)[:200]}"}
    gid = uuid.uuid4().hex[:12]
    if isinstance(state, dict) and "run_id" in state:
        state["run_id"] = f"web-{gid}"  # one run directory per game: concurrent games must not share files
    g = {"id": gid, "move": move, "seed": seed, "mode": mode, "state": state, "status": "idle", "rounds": [],
         "responses": [], "outcome": None, "error": "", "finished": False, "busy_since": 0, "actors": actor_list()}
    with LOCK:
        GAMES[gid] = g
        while len(GAMES) > MAX_GAMES_KEPT:
            GAMES.pop(next(iter(GAMES)))
    return 200, public(g)


def start_round(gid: str, body: dict) -> tuple[int, dict]:
    g = GAMES.get(gid)
    if not g:
        return 404, {"error": "no such game"}
    with LOCK:
        if g["status"] != "idle":
            return 409, {"error": "a round is already in progress"}
        if g["finished"]:
            return 409, {"error": "the game is over"}
        n = len(g["rounds"])
        pick, text = None, None
        if n > 0:
            if g["mode"] == "replay":
                pick = REPLAY["picks"][min(n - 1, len(REPLAY["picks"]) - 1)]
                g["responses"].append(f"option {pick} (recorded)")
            else:
                opts = g["rounds"][-1]["options"]
                raw = body.get("pick")
                text = clean_text(body.get("free_text"))
                if text:
                    g["responses"].append(text)
                elif isinstance(raw, int) and not isinstance(raw, bool) and 1 <= raw <= len(opts):
                    pick = raw
                    g["responses"].append(opts[raw - 1]["response"])
                else:
                    return 400, {"error": "pick an option or write a response"}
        g["error"] = ""
        g["status"], g["busy_since"] = "queued", time.time()
    threading.Thread(target=run_round, args=(gid, pick, text), daemon=True).start()
    return 202, public(g)


def config() -> dict:
    spent = METER.read()
    live = live_enabled()
    return {"moves": MOVES, "live": live, "offline": offline(), "cap_reached": CAP_HIT, "api": API_KIND, "cap_usd": CAP_USD,
            "spent_usd": round(spent, 4), "max_text": MAX_TEXT, "per_ip_hour": PER_IP_HOUR, "total_rounds": TOTAL_ROUNDS,
            "replay": REPLAY, "running": len(RUNNING), "queued": len(QUEUE)}


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "Counterplay"

    def log_message(self, fmt, *a):  # no query strings, no bodies
        log_first_request(self)
        sys.stderr.write("[web] %s %s\n" % (self.command, self.path.split("?")[0]))

    def send(self, code: int, obj=None, raw: bytes | None = None, ctype="application/json"):
        data = raw if raw is not None else json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + ("; charset=utf-8" if ctype.startswith("text") else ""))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def static(self, rel: str):
        """Whitelist: web/app.js, web/app.css, and web/fonts/*.woff2|.txt. Nothing else, no '..', no other separators."""
        if rel.startswith("fonts/"):
            name, base, exts = rel[len("fonts/"):], HERE / "fonts", STATIC_FONT_EXT
        else:
            name, base, exts = rel, HERE, STATIC_TOP
        if not re.fullmatch(r"[A-Za-z0-9._-]+", name) or ".." in name:
            return self.send(404, {"error": "not found"})
        ext = name[name.rfind("."):] if "." in name else ""
        if (base is HERE and name not in STATIC_TOP_FILES) or ext not in exts:
            return self.send(404, {"error": "not found"})
        f = base / name
        if not f.is_file():
            return self.send(404, {"error": "not found"})
        return self.send(200, raw=f.read_bytes(), ctype=exts[ext])

    def body(self) -> dict | None:
        """The JSON body, or None if it is missing a sane length (then the connection closes, so an unread body can
        never be parsed as the next request on this keep-alive connection)."""
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = -1
        if n < 0 or n > 4096:
            self.close_connection = True
            return None
        data = self.rfile.read(n) if n else b""
        try:
            d = json.loads(data or b"{}")
            return d if isinstance(d, dict) else {}
        except ValueError:
            return {}

    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/health":
            return self.send(200, {"ok": True})
        if p == "/":
            return self.send(200, raw=(HERE / "index.html").read_bytes(), ctype="text/html")
        if p in ("/brief", "/playbook"):  # the leadership one-pager (static, built offline by sim/brief.py)
            f = BRIEF_DIR / "index.html"
            return self.send(200, raw=f.read_bytes(), ctype="text/html") if f.exists() else self.send(404, {"error": "Playbook not built"})
        if p == "/api/decide":
            f = BRIEF_DIR / "decide.json"
            return self.send(200, raw=f.read_bytes()) if f.exists() else self.send(404, {"error": "decide.json not built"})
        if p.startswith("/static/"):
            return self.static(p[len("/static/"):])
        if p == "/api/config":
            return self.send(200, config())
        m = re.fullmatch(r"/api/game/([0-9a-f]{12})", p)
        if m:
            g = GAMES.get(m.group(1))
            return self.send(200, public(g)) if g else self.send(404, {"error": "no such game"})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        p = self.path.split("?")[0]
        b = self.body()
        if b is None:
            self.send_response(413)
            self.send_header("Content-Length", "0")
            self.send_header("Connection", "close")
            return self.end_headers()
        if p == "/chat":
            return self.send(200, {"reply": "Counterplay is a web demo: open this agent's URL in a browser and play a move "
                                            "round by round. Every reaction cites its data row and every euro is computed "
                                            "by a deterministic ledger."})
        if p == "/api/game":
            code, obj = create_game(client_ip(self), b)
            return self.send(code, obj)
        m = re.fullmatch(r"/api/game/([0-9a-f]{12})/round", p)
        if m:
            code, obj = start_round(m.group(1), b)
            return self.send(code, obj)
        self.send(404, {"error": "not found"})


def main() -> None:
    port = int(os.environ.get("PORT", "8080"))
    srv = ThreadingHTTPServer(("0.0.0.0", port), H)
    srv.daemon_threads = True
    print(f"[web] trust_proxy={trust_proxy()} (TRUST_PROXY=1 only behind a proxy that appends X-Forwarded-For)", file=sys.stderr, flush=True)
    print(f"[web] listening on 0.0.0.0:{port} api={API_KIND} cap=${CAP_USD:.2f} offline={offline()}", file=sys.stderr, flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
