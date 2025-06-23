import yfinance as yf
import pandas as pd
from config import *

# Download historical data
print("Fetching historical VOO data...")
raw_data = yf.download(ticker, start=start_date, end=end_date)

# Flatten and clean column names
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [' '.join(col).strip().lower() for col in raw_data.columns]
else:
    raw_data.columns = [col.lower().strip() for col in raw_data.columns]

print("\nColumn names after flattening and lowercasing:")
print(raw_data.columns.tolist())

# Identify 'close' column
close_col = next((col for col in raw_data.columns if "close" in col), None)
if close_col is None:
    raise ValueError("No 'close' column found in data.")

# RSI calculation
def calculate_rsi(series, window):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

raw_data["rsi"] = calculate_rsi(raw_data[close_col], rsi_window)

# Strategy execution
print("\n--- Running Smart DCA Strategy ---")
cash_invested = 0
shares_owned = 0
last_signal_day = {}

for date, row in raw_data.iterrows():
    price = row[close_col]
    rsi = row["rsi"]
    is_first_day = date.day == 1

    # Monthly DCA
    if is_first_day:
        shares = baseline_dca_amount / price
        shares_owned += shares
        cash_invested += baseline_dca_amount
        print(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")

    # RSI trigger
    if not pd.isna(rsi) and rsi < TRIGGERS["RSI"]:
        last = last_signal_day.get("RSI")
        if last is None or (date - last).days >= COOLDOWN_DAYS["RSI"]:
            shares = ADDITIONAL_INVEST["RSI"] / price
            shares_owned += shares
            cash_invested += ADDITIONAL_INVEST["RSI"]
            last_signal_day["RSI"] = date
            print(f"[{date.date()}] RSI Trigger: ${ADDITIONAL_INVEST['RSI']} at ${price:.2f}")

# Final calculation
final_price = raw_data[close_col].iloc[-1]
final_value = shares_owned * final_price
gain = final_value - cash_invested
roi = (gain / cash_invested) * 100

print("\n--- Strategy Summary ---")
print(f"Total Invested: ${cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${gain:,.2f}")
print(f"ROI: {roi:.2f}%")
