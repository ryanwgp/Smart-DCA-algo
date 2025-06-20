import json
import os
from datetime import datetime, timedelta

SIGNAL_LOG_PATH = "signal_memory.json"

def load_signal_memory():
    if not os.path.exists(SIGNAL_LOG_PATH):
        return {}
    with open(SIGNAL_LOG_PATH, "r") as f:
        return json.load(f)

def save_signal_memory(memory):
    with open(SIGNAL_LOG_PATH, "w") as f:
        json.dump(memory, f, indent=2)

def is_in_cooldown(signal, memory, cooldown_days):
    if signal not in memory:
        return False
    last_date = memory[signal].get("last_trigger_date")
    if not last_date:
        return False
    days_since = (datetime.now() - datetime.strptime(last_date, "%Y-%m-%d")).days
    return days_since < cooldown_days
