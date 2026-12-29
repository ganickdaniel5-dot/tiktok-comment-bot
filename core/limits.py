import json
from datetime import date
from pathlib import Path

STATE_FILE = Path("data/state.json")

def _load_state() -> dict:
    if not STATE_FILE.exists():
        return {}
    return json.loads(STATE_FILE.read_text(encoding="utf-8"))

def _save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")

def get_today_count(account_id: str) -> int:
    state = _load_state()
    today = str(date.today())
    acc_data = state.get(account_id, {})
    if acc_data.get("date") != today:
        return 0
    return int(acc_data.get("count", 0))

def increment_count(account_id: str) -> int:
    state = _load_state()
    today = str(date.today())
    count = get_today_count(account_id) + 1
    state[account_id] = {"date": today, "count": count}
    _save_state(state)
    return count
