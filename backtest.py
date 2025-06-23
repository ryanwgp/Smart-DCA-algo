import yfinance as yf
import pandas as pd
from config import *

# --- Download historical data ---
print("Fetching historical VOO data...")
raw_data = yf.download(ticker, start=start_date, end=end_date)

# --- Clean column names ---
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [' '.join(col).strip().lower() for col in raw_data.columns]
else:
    raw_data.columns = [col.strip().lower() for col in raw_data.columns]

print("\nColumn names after flattening and lowercasing:")
print(raw_data.columns.tolist())

# --- Identify close column ---
close_col = next((col for col in raw_data.columns if "close" in col), None)
if close_col is None:
    raise ValueError("No 'close' column found in dataset.")

# --- RSI calculation ---
def calculate_rsi(series, window):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

raw_data["rsi"] = calculate_rsi(raw_data[close_col], rsi_window)

# --- Smart DCA Strategy ---
print("\n--- Running Smart DCA Strategy ---")
portfolio = 0
cash_invested = 0
last_signal_day = {}
last_month = None

for date, row in raw_data.iterrows():
    price = row[close_col]
    rsi = row["rsi"]
    current_month = (date.year, date.month)

    # Monthly baseline DCA
    if current_month != last_month:
        shares = baseline_dca_amount / price
        portfolio += shares
        cash_invested += baseline_dca_amount
        print(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")
        last_month = current_month

    # RSI trigger logic
    if not pd.isna(rsi) and rsi < TRIGGERS["RSI"]:
        last = last_signal_day.get("RSI")
        if last is None or (date - last).days >= COOLDOWN_DAYS["RSI"]:
            shares = ADDITIONAL_INVEST["RSI"] / price
            portfolio += shares
            cash_invested += ADDITIONAL_INVEST["RSI"]
            last_signal_day["RSI"] = date
            print(f"[{date.date()}] RSI Trigger: ${ADDITIONAL_INVEST['RSI']} at ${price:.2f}")

# --- Smart DCA Final Results ---
final_price = raw_data[close_col].iloc[-1]
final_value = portfolio * final_price
gain = final_value - cash_invested
roi = (gain / cash_invested) * 100

print("\n--- Smart DCA Strategy Summary ---")
print(f"Total Invested: ${cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${gain:,.2f}")
print(f"ROI: {roi:.2f}%")

# --- Buy & Hold Benchmark ---
print("\n--- Running Buy & Hold Benchmark ---")
bh_portfolio = 0
bh_cash_invested = 0
last_month_bh = None

for date, row in raw_data.iterrows():
    price = row[close_col]
    current_month = (date.year, date.month)

    if current_month != last_month_bh:
        shares = baseline_dca_amount / price
        bh_portfolio += shares
        bh_cash_invested += baseline_dca_amount
        last_month_bh = current_month

# --- Benchmark Final Results ---
final_bh_value = bh_portfolio * final_price
bh_gain = final_bh_value - bh_cash_invested
bh_roi = (bh_gain / bh_cash_invested) * 100

print("\n--- Buy & Hold Summary ---")
print(f"Total Invested: ${bh_cash_invested:,.2f}")
print(f"Final Portfolio Value: ${final_bh_value:,.2f}")
print(f"Net Gain/Loss: ${bh_gain:,.2f}")
print(f"ROI: {bh_roi:.2f}%")

# --- Performance Comparison ---
print("\n--- Performance Comparison ---")
outperformance = roi - bh_roi
print(f"Smart DCA ROI: {roi:.2f}%")
print(f"Buy & Hold ROI: {bh_roi:.2f}%")
print(f"Difference: {outperformance:+.2f}%")
