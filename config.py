# Core Configuration
ticker = "VOO"
start_date = "2018-01-01"
end_date = "2024-12-31"

# DCA Strategy
baseline_dca_amount = 1000
rsi_window = 14

# Constraints
MAX_PRINCIPAL = 50000

# Indicator trigger thresholds (prompted at runtime)
TRIGGERS = {
    "RSI": None,           # Will be prompted
    "VIX": None,           # Will be prompted
    "SPY_DROP_PCT": None,  # Will be prompted
    "FEAR_GREED": None     # Will be prompted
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

# Portfolio allocation (for future use if supporting multi-ETF)
ALLOCATION = {
    "VOO": 1.0
}

# Placeholder data for external inputs
VIX_today = 20  # Replace with actual VIX value
fear_greed_index = 40  # Replace with actual F&G value
spy_today_pct_drop = 5  # Replace with calculated SPY drop percentage
