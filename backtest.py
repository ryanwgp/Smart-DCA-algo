import yfinance as yf
import pandas as pd
import numpy as np
from ta.momentum import RSIIndicator
from datetime import datetime

# --- Fetch Historical Data ---
print("Fetching historical VOO data...")
ticker = 'VOO'
data = yf.download(ticker, start='2018-01-01', end='2024-01-01')

# --- Preprocess ---
data.columns = [col.lower() for col in data.columns]
required_cols = ['open', 'high', 'low', 'close', 'volume']
data.dropna(subset=required_cols, inplace=True)
data = data[required_cols]

# --- Add RSI Indicator ---
rsi_period = 14
rsi = RSIIndicator(close=data['close'], window=rsi_period)
data['rsi'] = rsi.rsi()

# --- Backtest Smart DCA Strategy ---
print("\n--- Running Smart DCA Strategy ---")
initial_balance = 0
balance = 0
shares_held = 0
monthly_base_investment = 1000
rsi_trigger_investment = 250
total_invested = 0
last_month = None
logs = []

for date, row in data.iterrows():
    price = row['close']
    current_month = date.month
    current_year = date.year

    # Monthly DCA
    if last_month != (current_year, current_month):
        shares_bought = monthly_base_investment / price
        shares_held += shares_bought
        balance += shares_bought * price
        total_invested += monthly_base_investment
        logs.append(f"[{date.date()}] Baseline DCA: ${monthly_base_investment} at ${price:.2f}")
        last_month = (current_year, current_month)

    # RSI Buy Signal
    if row['rsi'] < 30:
        shares_bought = rsi_trigger_investment / price
        shares_held += shares_bought
        balance += shares_bought * price
        total_invested += rsi_trigger_investment
        logs.append(f"[{date.date()}] RSI Buy Trigger: ${rsi_trigger_investment} at ${price:.2f}")

final_price = data.iloc[-1]['close']
final_value = shares_held * final_price
roi = (final_value - total_invested) / total_invested * 100

# --- Results ---
print("\n".join(logs))
print("\n--- Strategy Summary ---")
print(f"Total Invested: ${total_invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${final_value - total_invested:,.2f}")
print(f"ROI: {roi:.2f}%")

# --- Buy & Hold Benchmark ---
print("\n--- Running Buy & Hold Strategy ---")
bh_shares = 0
bh_invested = 0
last_month_bh = None

for date, row in data.iterrows():
    price = row['close']
    current_month = date.month
    current_year = date.year

    if last_month_bh != (current_year, current_month):
        shares_bought = monthly_base_investment / price
        bh_shares += shares_bought
        bh_invested += monthly_base_investment
        last_month_bh = (current_year, current_month)
