# Ticker and date range
ticker = "VOO"
start_date = "2018-01-01"
end_date = "2024-12-31"

# DCA settings
baseline_dca_amount = 1000
rsi_window = 14

# Investment trigger thresholds (editable)
TRIGGERS = {
    "RSI": 30,
    "VIX": 25,
    "SPY_DROP_PCT": 10,
    "FEAR_GREED": 25
}

# Additional investments per signal
ADDITIONAL_INVEST = {
    "RSI": 250,
    "VIX": 300,
    "SPY_DROP_PCT": 500,
    "FEAR_GREED": 200
}

# Signal cooldowns in days
COOLDOWN_DAYS = {
    "RSI": 5,
    "VIX": 3,
    "SPY_DROP_PCT": 7,
    "FEAR_GREED": 7
}
