# Constraints
MAX_PRINCIPAL = 50000
BASELINE_MONTHLY_DCA = 800

# Indicator trigger thresholds
TRIGGERS = {
    "RSI": 30,
    "VIX": 25,
    "SPY_DROP_PCT": 10,
    "FEAR_GREED": 25
}

# Additional investment amounts per trigger
ADDITIONAL_INVEST = {
    "RSI": 250,
    "VIX": 300,
    "SPY_DROP_PCT": 500,
    "FEAR_GREED": 200
}

# Cooldowns (in days) per signal
COOLDOWN_DAYS = {
    "RSI": 5,
    "VIX": 3,
    "SPY_DROP_PCT": 7,
    "FEAR_GREED": 7
}

# Portfolio allocation (must sum to 1.0)
ALLOCATION = {
    "VOO": 0.7,
    "VTI": 0.3
}
