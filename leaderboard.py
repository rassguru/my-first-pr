"""Small local JSON leaderboard shared by the play_*.py games."""

import json
import os
from datetime import datetime, timezone

SCORES_FILE = os.path.join(os.path.dirname(__file__), "scores.json")


def _load_all():
    if not os.path.exists(SCORES_FILE):
        return {}
    with open(SCORES_FILE) as f:
        return json.load(f)


def _save_all(data):
    with open(SCORES_FILE, "w") as f:
        json.dump(data, f, indent=2)


def record_score(mode, name, score):
    data = _load_all()
    entries = data.setdefault(mode, [])
    entries.append(
        {
            "name": name or "Player",
            "score": score,
            "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
    )
    entries.sort(key=lambda e: e["score"], reverse=True)
    data[mode] = entries[:10]
    _save_all(data)
    return data[mode]


def top_scores(mode, limit=5):
    return _load_all().get(mode, [])[:limit]


def print_leaderboard(mode, limit=5):
    entries = top_scores(mode, limit)
    if not entries:
        return
    print(f"--- Top {len(entries)} ({mode}) ---")
    for i, entry in enumerate(entries, start=1):
        print(f"{i}. {entry['name']} - {entry['score']}")
