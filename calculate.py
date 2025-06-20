from config import TRIGGERS, ADDITIONAL_INVEST
from indicators import get_rsi, get_vix, get_spy_drop_pct, get_fear_greed_index

def calculate_investment():
    amount_to_invest = 0
    triggers_fired = []

    # RSI: low = oversold
    rsi = get_rsi("VOO")
    if rsi is not None and rsi < TRIGGERS["RSI"]:
        amount_to_invest += ADDITIONAL_INVEST["RSI"]
        triggers_fired.append(f"RSI ({rsi}) below threshold")

    # VIX: high = fear
    vix = get_vix()
    if vix is not None and vix > TRIGGERS["VIX"]:
        amount_to_invest += ADDITIONAL_INVEST["VIX"]
        triggers_fired.append(f"VIX ({vix}) above threshold")

    # SPY drop: indicates selloff
    drop_pct = get_spy_drop_pct()
    if drop_pct is not None and drop_pct > TRIGGERS["SPY_DROP_PCT"]:
        amount_to_invest += ADDITIONAL_INVEST["SPY_DROP_PCT"]
        triggers_fired.append(f"S&P 500 dropped {drop_pct}%")

    # Fear & Greed: low = extreme fear
    fear_greed = get_fear_greed_index()
    if fear_greed is not None and fear_greed < TRIGGERS["FEAR_GREED"]:
        amount_to_invest += ADDITIONAL_INVEST["FEAR_GREED"]
        triggers_fired.append(f"Fear & Greed Index ({fear_greed}) is fearful")

    return amount_to_invest, triggers_fired
