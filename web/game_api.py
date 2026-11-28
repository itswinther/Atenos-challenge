"""Picks the live-play API: the real one in sim/live.py when it has play_round, else the stub (web/fake_live.py).

COUNTERPLAY_FAKE=1 forces the stub (verify.sh self-test, no network, no sim imports)."""
from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def load():
    if os.environ.get("COUNTERPLAY_FAKE") != "1":
        try:
            m = importlib.import_module("sim.live")
            if hasattr(m, "play_round") and hasattr(m, "new_game"):
                return m, "real"
        except Exception as e:  # noqa: BLE001
            print(f"[web] real live API unavailable: {e}", file=sys.stderr)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    return importlib.import_module("fake_live"), "fake"


def moves():
    """[{id, title}] for the five playable moves."""
    ids = ["sea-all-in", "split", "us-all-in", "staged", "hold"]
    if os.environ.get("COUNTERPLAY_FAKE") == "1":
        return [{"id": i, "title": i, "text": ""} for i in ids]
    try:
        from sim.moves import ALL_MOVES
        return [{"id": i, "title": ALL_MOVES[i].get("title", i), "text": ALL_MOVES[i].get("text", "")} for i in ids if i in ALL_MOVES]
    except Exception:  # noqa: BLE001
        return [{"id": i, "title": i, "text": ""} for i in ids]
