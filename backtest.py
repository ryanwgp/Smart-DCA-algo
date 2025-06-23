import yfinance as yf
import pandas as pd
from config import *

# Optional: allow interactive overrides
def prompt_override(var_name, default, cast_type=str):
    user_input = input(f"{var_name} [{default}]: ").strip()
    if user_input:
        try:
            return cast_type(user_input)
        except ValueError:
            print(f"Invalid input for {var_name}, using default.")
    return default

print("\n--- Configure Backtest Parameters ---")
ticker = prompt_override("Ticker", ticker)
start_date = prompt_override("Start Date (YYYY-MM-DD)", start_date)
end_date = prompt_override("End Date (YYYY-MM-DD)", end_date)
baseline_dca_amount = prompt_override("Baseline DCA Amount", baseline_dca_amount, float)
rsi_threshold = prompt_override("RSI Threshold", rsi_threshold, int)
rsi_dca_amount = prompt_override("RSI DCA Amount", rsi_dca_amount, float)
rsi_window = prompt_override("RSI Window", rsi_window, int)

print("\nFetching historical data...")
raw_data = yf.download(ticker, start=start_date, end=end_date)
raw_data.columns = [col.lower() for col in raw_data.columns]
data = raw_data.rename(columns={col: col.split(" ")[0] for col in raw_data.columns})
print("Data fetched.")

# Compute RSI
delta = data["close"].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)
avg_gain = gain.rolling(window=rsi_window).mean()
avg_loss = loss.rolling(window=rsi_window).mean()
rs = avg_gain / avg_loss
rsi = 100 - (100 / (1 + rs))
data["rsi"] = rsi

# Simulate Smart DCA
print("\n--- Running Smart DCA Strategy ---")
cash = 0
shares = 0
principal = 0
last_rsi_buy = None

for date, row in data.iterrows():
    price = row["close"]
    current_rsi = row["rsi"]

    # Monthly DCA (1st trading day of each month)
    if date.day == 1:
        if principal + baseline_dca_amount <= MAX_PRINCIPAL:
            principal += baseline_dca_amount
            shares += baseline_dca_amount / price
            print(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount:.0f} at ${price:.2f}")

    # RSI buy
    if pd.notna(current_rsi) and current_rsi < rsi_threshold:
        if last_rsi_buy is None or (date - last_rsi_buy).days > COOLDOWN_DAYS["RSI"]:
            if principal + rsi_dca_amount <= MAX_PRINCIPAL:
                principal += rsi_dca_amount
                shares += rsi_dca_amount / price
                last_rsi_buy = date
                print(f"[{date.date()}] RSI Buy Trigger: ${rsi_dca_amount:.0f} at ${price:.2f}")

# Final summary
final_price = data["close"].iloc[-1]
portfolio_value = shares * final_price
roi = ((portfolio_value - principal) / principal) * 100 if principal else 0

print("\n--- Strategy Summary ---")
print(f"Total Invested: ${principal:,.2f}")
print(f"Final Portfolio Value: ${portfolio_value:,.2f}")
print(f"Net Gain/Loss: ${portfolio_value - principal:,.2f}")
print(f"ROI: {roi:.2f}%")
