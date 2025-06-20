from config import TRIGGERS, ADDITIONAL_INVEST, COOLDOWN_DAYS, SIGNAL_THRESHOLDS
from indicators import get_rsi, get_vix, get_spy_drop_pct, get_fear_greed_index
from utils import load_signal_memory, save_signal_memory, is_in_cooldown
from datetime import datetime

def calculate_investment():
    memory = load_signal_memory()
    updated_memory = memory.copy()
    amount_to_invest = 0
    triggers_fired = []

    def check_signal(name, current_value, condition, threshold):
        nonlocal amount_to_invest, triggers_fired
        cooldown = COOLDOWN_DAYS.get(name, 3)
        prev_value = memory.get(name, {}).get("last_value", None)

        if is_in_cooldown(name, memory, cooldown):
            return

        # Crossing into trigger zone
        crossed = False
        if condition == "below" and prev_value is not None:
            crossed = prev_value > threshold and current_value <= threshold
        elif condition == "above" and prev_value is not None:
            crossed = prev_value < threshold and current_value >= threshold
        elif prev_value is None:
            crossed = True  # First time running

        if crossed:
            amount_to_invest += ADDITIONAL_INVEST[name]
            triggers_fired.append(f"{name} crossed {condition} threshold ({current_value})")
            updated_memory[name] = {
                "last_value": current_value,
                "last_trigger_date": datetime.now().strftime("%Y-%m-%d")
            }
        else:
            updated_memory[name] = {
                "last_value": current_value,
                "last_trigger_date": memory.get(name, {}).get("last_trigger_date")
            }

    # Run checks
    check_signal("RSI", get_rsi("VOO"), "below", SIGNAL_THRESHOLDS["RSI"])
    check_signal("VIX", get_vix(), "above", SIGNAL_THRESHOLDS["VIX"])
    check_signal("SPY_DROP_PCT", get_spy_drop_pct(), "above", SIGNAL_THRESHOLDS["SPY_DROP_PCT"])
    check_signal("FEAR_GREED", get_fear_greed_index(), "below", SIGNAL_THRESHOLDS["FEAR_GREED"])

    save_signal_memory(updated_memory)
    return amount_to_invest, triggers_fired
