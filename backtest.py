import yfinance as yf
import pandas as pd
from datetime import datetime
from config import *

# Prompt for runtime thresholds
TRIGGERS["RSI"] = int(input("Enter RSI threshold: "))
TRIGGERS["VIX"] = int(input("Enter VIX threshold: "))
TRIGGERS["SPY_DROP_PCT"] = int(input("Enter SPY drop % threshold: "))
TRIGGERS["FEAR_GREED"] = int(input("Enter Fear & Greed index threshold: "))

# Fetch price data
print("Fetching historical VOO data...")
raw_data = yf.download(ticker, start=start_date, end=end_date)

# Flatten multi-index if present and convert columns to lowercase
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [' '.join(col).strip().lower() for col in raw_data.columns]
else:
    raw_data.columns = [str(col).lower() for col in raw_data.columns]

# Print column names for confirmation
print("\nColumn names after flattening and lowercasing:")
print(raw_data.columns.tolist())

# Calculate RSI
def calculate_rsi(series, window):
    delta = series.diff()
    up = delta.clip(lower=0)
    down = -delta.clip(upper=0)
    ma_up = up.rolling(window=window).mean()
    ma_down = down.rolling(window=window).mean()
    rs = ma_up / ma_down
    rsi = 100 - (100 / (1 + rs))
    return rsi

raw_data["rsi"] = calculate_rsi(raw_data["close"], rsi_window)

# Run Smart DCA Strategy
print("\n--- Running Smart DCA Strategy ---")
portfolio = 0
cash_invested = 0
shares_owned = 0
last_signal_day = {}

for date, row in raw_data.iterrows():
    price = row["close"]
    rsi = row["rsi"]
    is_first_day = date.day == 1

    # Baseline DCA
    if is_first_day:
        shares = baseline_dca_amount / price
        shares_owned += shares
        cash_invested += baseline_dca_amount
        print(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")

    # RSI Rule
    if not pd.isna(rsi) and rsi < TRIGGERS["RSI"]:
        last = last_signal_day.get("RSI")
        if last is None or (date - last).days >= COOLDOWN_DAYS["RSI"]:
            shares = ADDITIONAL_INVEST["RSI"] / price
            shares_owned += shares
            cash_invested += ADDITIONAL_INVEST["RSI"]
            last_signal_day["RSI"] = date
            print(f"[{date.date()}] RSI Buy Trigger: ${ADDITIONAL_INVEST['RSI']} at ${price:.2f}")

# Final Results
final_price = raw_data["close"].iloc[-1]
final_value = shares_owned * final_price
gain = final_value - cash_invested
roi = (gain / cash_invested) * 100

print("\n--- Strategy Summary ---")
print(f"Total Invested: ${cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${gain:,.2f}")
print(f"ROI: {roi:.2f}%")
