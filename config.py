# config.py

ticker = "VOO"
start_date = "2018-01-01"
end_date = "2024-12-31"

baseline_dca_amount = 1000
rsi_threshold = 30
rsi_dca_amount = 250
rsi_window = 14

# Constraints
MAX_PRINCIPAL = 50000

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
