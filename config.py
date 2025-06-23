ticker = "VOO"
start_date = "2018-01-01"
end_date = "2024-12-31"
rsi_window = 14

# Constraints
MAX_PRINCIPAL = 50000
baseline_dca_amount = 1000

# Trigger thresholds
TRIGGERS = {
    "RSI": 30,
    "VIX": 25,
    "SPY_DROP_PCT": 10,
    "SMA_CROSS": True,  # 50-day crosses below 200-day
    "MACD_CROSS": True  # MACD crosses below signal
}

# Additional investment per trigger
ADDITIONAL_INVEST = {
    "RSI": 250,
    "VIX": 300,
    "SPY_DROP_PCT": 300,
    "SMA_CROSS": 200,
    "MACD_CROSS": 200
}

# Cooldowns
COOLDOWN_DAYS = {
    "RSI": 5,
    "VIX": 3,
    "SPY_DROP_PCT": 7,
    "SMA_CROSS": 10,
    "MACD_CROSS": 10
}

# Allocation for portfolio (extend later if needed)
ALLOCATION = {
    "VOO": 1.0
}
