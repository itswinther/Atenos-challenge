"""OpenRouter client with a disk cache, so every recorded run replays offline and the demo cannot fail on Wi-Fi.

Cache: runs/cache/<sha256 of model+messages+seed>.json (tracked in git). Spend: runs/spend.jsonl, one line per paid call.
Set COUNTERPLAY_OFFLINE=1 to forbid network calls (verify.sh does): a cache miss then raises.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "runs" / "cache"
SPEND = ROOT / "runs" / "spend.jsonl"
URL = "https://openrouter.ai/api/v1/chat/completions"
CHEAP = "anthropic/claude-haiku-5.5"
STRONG = "anthropic/claude-sonnet-5.5"
BUDGET_USD = 20.0  # owner's cap for the Atenos entry, live demo excluded (shared $30 key; 8 -> 10 Sat 19:20 -> 20 Sun 01:35, other project done)
_RUN = os.environ.get("COUNTERPLAY_RUN", "")  # run id written to the spend log only (never part of the cache key)


def set_run(run_id: str | None) -> None:
    """Label later paid calls in runs/spend.jsonl with this run id, so spend can be split per run and per lane."""
    global _RUN
    _RUN = run_id or ""


def _key() -> str:
    if os.environ.get("OPENROUTER_API_KEY"):
        return os.environ["OPENROUTER_API_KEY"]
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("OPENROUTER_API_KEY="):
                return line.split("=", 1)[1].strip()
    raise RuntimeError("OPENROUTER_API_KEY missing: add it to .env (git-ignored)")


def spent_usd() -> float:
    if not SPEND.exists():
        return 0.0
    return sum(json.loads(l).get("cost_usd", 0.0) for l in SPEND.read_text(encoding="utf-8").splitlines() if l.strip())


def chat(messages: list[dict], model: str = CHEAP, seed: int = 0, temperature: float = 0.7,
         max_tokens: int = 8000, tag: str = "") -> str:
    """One chat completion. Cached by (model, messages, seed, temperature, max_tokens)."""
    body = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens, "seed": seed}
    h = hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:24]
    path = CACHE / f"{h}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["content"]
    if os.environ.get("COUNTERPLAY_OFFLINE") == "1":
        raise RuntimeError(f"offline and not cached: {tag or h}. Re-record the run with network access.")
    if spent_usd() >= BUDGET_USD:
        raise RuntimeError(f"budget cap ${BUDGET_USD} reached ({spent_usd():.2f} spent); ask the owner before raising it")
    req = urllib.request.Request(URL, data=json.dumps({**body, "usage": {"include": True}}).encode("utf-8"),
                                 headers={"Authorization": f"Bearer {_key()}", "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                resp = json.loads(r.read().decode("utf-8"))
            break
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as e:
            if attempt == 3:
                raise RuntimeError(f"OpenRouter failed after 4 tries ({tag}): {e}") from e
            time.sleep(2 ** attempt * 2)
    if "choices" not in resp:
        raise RuntimeError(f"OpenRouter error ({tag}): {json.dumps(resp)[:300]}")
    content = resp["choices"][0]["message"]["content"] or ""
    usage = resp.get("usage", {})
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"model": model, "tag": tag, "content": content, "usage": usage}, ensure_ascii=False, indent=1),
                    encoding="utf-8")
    with SPEND.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model, "tag": tag, "run": _RUN, "cache": h,
                            "tokens_in": usage.get("prompt_tokens"), "tokens_out": usage.get("completion_tokens"),
                            "cost_usd": usage.get("cost", 0.0)}) + "\n")
    return content


def _repair(text: str):
    """Last-resort parse of a malformed reply: drop fences and trailing commas, then cut back to the longest prefix
    that closes as a JSON object. Only used after every ordinary try failed, so recorded runs replay unchanged."""
    t = re.sub(r"```(?:json)?", "", text)
    start = t.find("{")
    if start < 0:
        return None
    t = re.sub(r",\s*([}\]])", r"\1", t[start:])
    depth, in_str, esc, ends = 0, False, False, []
    for i, ch in enumerate(t):
        if in_str:
            esc = (ch == "\\") and not esc
            if ch == '"' and not esc:
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            depth += 1
        elif ch in "}]":
            depth -= 1
            if depth == 0:
                ends.append(i + 1)
    for end in reversed(ends):
        try:
            obj = json.loads(t[:end])
            if isinstance(obj, dict):
                return obj
        except json.JSONDecodeError:
            pass
    return None


def chat_json(messages: list[dict], **kw) -> dict:
    """chat() that must return one JSON object; tolerates a ```json fence. On unparsable output, retries with
    seed+1000 (a different cache key), up to twice. If all three fail: repair the replies, then two more tries
    (seed+3000, seed+4000). The first three tries are unchanged, so every recorded run replays byte for byte."""
    seed = kw.pop("seed", 0)
    err, texts = None, []
    for k in range(3):
        text = chat(messages, seed=seed + 1000 * k, **kw)
        texts.append(text)
        m = re.search(r"\{.*\}", text, re.S)
        try:
            return json.loads(m.group(0)) if m else json.loads(text)
        except json.JSONDecodeError as e:
            err = e
    for text in texts:
        obj = _repair(text)
        if obj is not None:
            return obj
    for k in (3, 4):
        text = chat(messages, seed=seed + 1000 * k, **kw)
        m = re.search(r"\{.*\}", text, re.S)
        try:
            return json.loads(m.group(0)) if m else json.loads(text)
        except json.JSONDecodeError as e:
            err = e
        obj = _repair(text)
        if obj is not None:
            return obj
    raise ValueError(f"no parsable JSON object after 5 tries and repair ({kw.get('tag', '')}): {err}")
