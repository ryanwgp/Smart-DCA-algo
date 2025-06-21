import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime

# --- Configuration ---
ticker = "VOO"
start_date = "2018-01-01"
end_date = "2024-12-31"

baseline_dca_amount = 1000
rsi_threshold = 30
rsi_dca_amount = 250
rsi_window = 14

print("Fetching historical VOO data...")

# Download VOO data
raw_data = yf.download(ticker, start=start_date, end=end_date, auto_adjust=True)

# Normalize column names
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [' '.join(col).strip().lower() for col in raw_data.columns]
else:
    raw_data.columns = [col.lower() for col in raw_data.columns]

print("\nColumn names after flattening and lowercasing:")
print(raw_data.columns.tolist())

# Rename columns if necessary
renamed_columns = {}
for col in raw_data.columns:
    if "close" in col:
        renamed_columns[col] = "close"
    elif "open" in col:
        renamed_columns[col] = "open"
    elif "high" in col:
        renamed_columns[col] = "high"
    elif "low" in col:
        renamed_columns[col] = "low"
    elif "volume" in col:
        renamed_columns[col] = "volume"

raw_data.rename(columns=renamed_columns, inplace=True)
data = raw_data.copy()

# --- Calculate RSI ---
delta = data['close'].diff()
gain = delta.where(delta > 0, 0.0)
loss = -delta.where(delta < 0, 0.0)

avg_gain = gain.rolling(window=rsi_window, min_periods=1).mean()
avg_loss = loss.rolling(window=rsi_window, min_periods=1).mean()

rs = avg_gain / avg_loss
data['rsi'] = 100 - (100 / (1 + rs))

# --- Smart DCA Strategy ---
print("\n--- Running Smart DCA Strategy ---")
portfolio = 0
cash_invested = 0
holdings = []
last_month = None

for date, row in data.iterrows():
    price = row['close']
    rsi = row['rsi']
    current_month = date.month
    current_year = date.year

    # Monthly baseline DCA
    if (current_year, current_month) != last_month:
        shares = baseline_dca_amount / price
        portfolio += shares
        cash_invested += baseline_dca_amount
        holdings.append((date, "Baseline DCA", baseline_dca_amount, price, shares))
        print(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")
        last_month = (current_year, current_month)

    # RSI buy signal
    if rsi < rsi_threshold:
        shares = rsi_dca_amount / price
        portfolio += shares
        cash_invested += rsi_dca_amount
        holdings.append((date, "RSI Buy Trigger", rsi_dca_amount, price, shares))
        print(f"[{date.date()}] RSI Buy Trigger: ${rsi_dca_amount} at ${price:.2f}")

# --- Final Smart DCA Value ---
final_price = data['close'].iloc[-1]
final_value = portfolio * final_price
net_gain = final_value - cash_invested
roi = (net_gain / cash_invested) * 100

print("\n--- Strategy Summary ---")
print(f"Total Invested: ${cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${net_gain:,.2f}")
print(f"ROI: {roi:.2f}%")

# --- Buy & Hold Benchmark ---
print("\n--- Running Buy & Hold Strategy ---")
bh_portfolio = 0
bh_cash_invested = 0
last_month_bh = None

for date, row in data.iterrows():
    price = row['close']
    current_month = date.month
    current_year = date.year

    if (current_year, current_month) != last_month_bh:
        shares = baseline_dca_amount / price
        bh_portfolio += shares
        bh_cash_invested += baseline_dca_amount
        last_month_bh = (current_year, current_month)

# Final benchmark value
final_bh_value = bh_portfolio * final_price
bh_net_gain = final_bh_value - bh_cash_invested
bh_roi = (bh_net_gain / bh_cash_invested) * 100

print("\n--- Buy & Hold Summary ---")
print(f"Total Invested: ${bh_cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_bh_value:,.2f}")
print(f"Net Gain/Loss: ${bh_net_gain:,.2f}")
print(f"ROI: {bh_roi:.2f}%")
