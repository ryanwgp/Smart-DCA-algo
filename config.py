# Base monthly DCA investment
BASELINE_MONTHLY_DCA = 800
BASELINE_WEEKLY_DCA = BASELINE_MONTHLY_DCA // 4  # $200/week

# Indicator thresholds
TRIGGERS = {
    "VIX": 25,
    "RSI": 30,
    "SPY_DROP_PCT": 10,
    "FEAR_GREED": 25,
}

# Additional investments per signal
ADDITIONAL_INVEST = {
    "VIX": 300,
    "RSI": 250,
    "SPY_DROP_PCT": 500,
    "FEAR_GREED": 200,
}

# Allocation (percentages must add to 1)
ALLOCATION = {
    "VOO": 0.7,
    "XLV": 0.2,
    "PLTR": 0.1,
}

# Cooldown period per trigger (in days)
COOLDOWN_DAYS = {
    "RSI": 5,
    "VIX": 3,
    "SPY_DROP_PCT": 7,
    "FEAR_GREED": 7
}

# Minimum signal delta to count as new (for "crossing into zone")
SIGNAL_THRESHOLDS = {
    "RSI": 30,
    "VIX": 25,
    "SPY_DROP_PCT": 5,
    "FEAR_GREED": 30
}
