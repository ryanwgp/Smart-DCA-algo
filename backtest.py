import yfinance as yf
import pandas as pd
import numpy as np
from datetime import timedelta
from config import *

def flatten_columns(df):
    df.columns = [' '.join(col).strip().lower() if isinstance(col, tuple) else col.lower() for col in df.columns]
    return df

def calculate_rsi(series, window):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def calculate_macd(series):
    ema12 = series.ewm(span=12, adjust=False).mean()
    ema26 = series.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()
    return macd, signal

def cooldown_expired(last_trigger, current_date, cooldown):
    return (current_date - last_trigger).days >= cooldown if last_trigger else True

# --- Fetch and prepare data ---
print("Fetching historical VOO data...")
data = yf.download(ticker, start=start_date, end=end_date, progress=False)
data = flatten_columns(data)
close_col = [col for col in data.columns if "close" in col][0]
data = data.rename(columns={close_col: "close"})

# --- Indicators ---
data["rsi"] = calculate_rsi(data["close"], rsi_window)
data["sma_50"] = data["close"].rolling(50).mean()
data["sma_200"] = data["close"].rolling(200).mean()
data["sma_cross"] = data["sma_50"] < data["sma_200"]
data["spy_drop_pct"] = data["close"].pct_change(periods=5) * -100
data["macd"], data["macd_signal"] = calculate_macd(data["close"])
data["macd_cross"] = data["macd"] < data["macd_signal"]

# --- Simulation ---
portfolio = 0
invested = 0
last_triggered = {key: None for key in TRIGGERS}
logs = []

for date, row in data.iterrows():
    # Baseline DCA on 1st of month
    if date.day == 1:
        price = row["close"]
        portfolio += baseline_dca_amount / price
        invested += baseline_dca_amount
        logs.append(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")
    
    # Check triggers
    for trigger, threshold in TRIGGERS.items():
        condition = False
        if trigger == "RSI":
            condition = row["rsi"] < threshold
        elif trigger == "SPY_DROP_PCT":
            condition = row["spy_drop_pct"] > threshold
        elif trigger == "SMA_CROSS":
            condition = row["sma_cross"]
        elif trigger == "MACD_CROSS":
            condition = row["macd_cross"]

        if condition and cooldown_expired(last_triggered[trigger], date, COOLDOWN_DAYS[trigger]):
            amount = ADDITIONAL_INVEST[trigger]
            price = row["close"]
            portfolio += amount / price
            invested += amount
            last_triggered[trigger] = date
            logs.append(f"[{date.date()}] {trigger} Trigger: ${amount} at ${price:.2f}")

# --- Results ---
final_price = data["close"].iloc[-1]
final_value = portfolio * final_price
roi = (final_value - invested) / invested * 100

print("\n--- Smart DCA Strategy Summary ---")
print(f"Total Invested: ${invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${final_value - invested:,.2f}")
print(f"ROI: {roi:.2f}%\n")

# --- Buy & Hold Benchmark ---
print("--- DCA Benchmark ---")
dca_units = 0
dca_invested = 0
for date, row in data.iterrows():
    if date.day == 1:
        price = row["close"]
        dca_units += baseline_dca_amount / price
        dca_invested += baseline_dca_amount

dca_value = dca_units * final_price
dca_roi = (dca_value - dca_invested) / dca_invested * 100

print(f"Total Invested: ${dca_invested:,.2f}")
print(f"Final Portfolio Value: ${dca_value:,.2f}")
print(f"Net Gain/Loss: ${dca_value - dca_invested:,.2f}")
print(f"ROI: {dca_roi:.2f}%\n")

# Optional: print logs
# for log in logs:
#     print(log)
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import timedelta
from config import *

def flatten_columns(df):
    df.columns = [' '.join(col).strip().lower() if isinstance(col, tuple) else col.lower() for col in df.columns]
    return df

def calculate_rsi(series, window):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def calculate_macd(series):
    ema12 = series.ewm(span=12, adjust=False).mean()
    ema26 = series.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()
    return macd, signal

def cooldown_expired(last_trigger, current_date, cooldown):
    return (current_date - last_trigger).days >= cooldown if last_trigger else True

# --- Fetch and prepare data ---
print("Fetching historical VOO data...")
data = yf.download(ticker, start=start_date, end=end_date, progress=False)
data = flatten_columns(data)
close_col = [col for col in data.columns if "close" in col][0]
data = data.rename(columns={close_col: "close"})

# --- Indicators ---
data["rsi"] = calculate_rsi(data["close"], rsi_window)
data["sma_50"] = data["close"].rolling(50).mean()
data["sma_200"] = data["close"].rolling(200).mean()
data["sma_cross"] = data["sma_50"] < data["sma_200"]
data["spy_drop_pct"] = data["close"].pct_change(periods=5) * -100
data["macd"], data["macd_signal"] = calculate_macd(data["close"])
data["macd_cross"] = data["macd"] < data["macd_signal"]

# --- Simulation ---
portfolio = 0
invested = 0
last_triggered = {key: None for key in TRIGGERS}
logs = []

for date, row in data.iterrows():
    # Baseline DCA on 1st of month
    if date.day == 1:
        price = row["close"]
        portfolio += baseline_dca_amount / price
        invested += baseline_dca_amount
        logs.append(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")
    
    # Check triggers
    for trigger, threshold in TRIGGERS.items():
        condition = False
        if trigger == "RSI":
            condition = row["rsi"] < threshold
        elif trigger == "SPY_DROP_PCT":
            condition = row["spy_drop_pct"] > threshold
        elif trigger == "SMA_CROSS":
            condition = row["sma_cross"]
        elif trigger == "MACD_CROSS":
            condition = row["macd_cross"]

        if condition and cooldown_expired(last_triggered[trigger], date, COOLDOWN_DAYS[trigger]):
            amount = ADDITIONAL_INVEST[trigger]
            price = row["close"]
            portfolio += amount / price
            invested += amount
            last_triggered[trigger] = date
            logs.append(f"[{date.date()}] {trigger} Trigger: ${amount} at ${price:.2f}")

# --- Results ---
final_price = data["close"].iloc[-1]
final_value = portfolio * final_price
roi = (final_value - invested) / invested * 100

print("\n--- Smart DCA Strategy Summary ---")
print(f"Total Invested: ${invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${final_value - invested:,.2f}")
print(f"ROI: {roi:.2f}%\n")

# --- Buy & Hold Benchmark ---
print("--- DCA Benchmark ---")
dca_units = 0
dca_invested = 0
for date, row in data.iterrows():
    if date.day == 1:
        price = row["close"]
        dca_units += baseline_dca_amount / price
        dca_invested += baseline_dca_amount

dca_value = dca_units * final_price
dca_roi = (dca_value - dca_invested) / dca_invested * 100

print(f"Total Invested: ${dca_invested:,.2f}")
print(f"Final Portfolio Value: ${dca_value:,.2f}")
print(f"Net Gain/Loss: ${dca_value - dca_invested:,.2f}")
print(f"ROI: {dca_roi:.2f}%\n")

# Optional: print logs
# for log in logs:
#     print(log)
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import timedelta
from config import *

def flatten_columns(df):
    df.columns = [' '.join(col).strip().lower() if isinstance(col, tuple) else col.lower() for col in df.columns]
    return df

def calculate_rsi(series, window):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def calculate_macd(series):
    ema12 = series.ewm(span=12, adjust=False).mean()
    ema26 = series.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()
    return macd, signal

def cooldown_expired(last_trigger, current_date, cooldown):
    return (current_date - last_trigger).days >= cooldown if last_trigger else True

# --- Fetch and prepare data ---
print("Fetching historical VOO data...")
data = yf.download(ticker, start=start_date, end=end_date, progress=False)
data = flatten_columns(data)
close_col = [col for col in data.columns if "close" in col][0]
data = data.rename(columns={close_col: "close"})

# --- Indicators ---
data["rsi"] = calculate_rsi(data["close"], rsi_window)
data["sma_50"] = data["close"].rolling(50).mean()
data["sma_200"] = data["close"].rolling(200).mean()
data["sma_cross"] = data["sma_50"] < data["sma_200"]
data["spy_drop_pct"] = data["close"].pct_change(periods=5) * -100
data["macd"], data["macd_signal"] = calculate_macd(data["close"])
data["macd_cross"] = data["macd"] < data["macd_signal"]

# --- Simulation ---
portfolio = 0
invested = 0
last_triggered = {key: None for key in TRIGGERS}
logs = []

for date, row in data.iterrows():
    # Baseline DCA on 1st of month
    if date.day == 1:
        price = row["close"]
        portfolio += baseline_dca_amount / price
        invested += baseline_dca_amount
        logs.append(f"[{date.date()}] Baseline DCA: ${baseline_dca_amount} at ${price:.2f}")
    
    # Check triggers
    for trigger, threshold in TRIGGERS.items():
        condition = False
        if trigger == "RSI":
            condition = row["rsi"] < threshold
        elif trigger == "SPY_DROP_PCT":
            condition = row["spy_drop_pct"] > threshold
        elif trigger == "SMA_CROSS":
            condition = row["sma_cross"]
        elif trigger == "MACD_CROSS":
            condition = row["macd_cross"]

        if condition and cooldown_expired(last_triggered[trigger], date, COOLDOWN_DAYS[trigger]):
            amount = ADDITIONAL_INVEST[trigger]
            price = row["close"]
            portfolio += amount / price
            invested += amount
            last_triggered[trigger] = date
            logs.append(f"[{date.date()}] {trigger} Trigger: ${amount} at ${price:.2f}")

# --- Results ---
final_price = data["close"].iloc[-1]
final_value = portfolio * final_price
roi = (final_value - invested) / invested * 100

print("\n--- Smart DCA Strategy Summary ---")
print(f"Total Invested: ${invested:,.2f}")
print(f"Final Portfolio Value: ${final_value:,.2f}")
print(f"Net Gain/Loss: ${final_value - invested:,.2f}")
print(f"ROI: {roi:.2f}%\n")

# --- Buy & Hold Benchmark ---
print("--- DCA Benchmark ---")
dca_units = 0
dca_invested = 0
for date, row in data.iterrows():
    if date.day == 1:
        price = row["close"]
        dca_units += baseline_dca_amount / price
        dca_invested += baseline_dca_amount

dca_value = dca_units * final_price
dca_roi = (dca_value - dca_invested) / dca_invested * 100

print(f"Total Invested: ${dca_invested:,.2f}")
print(f"Final Portfolio Value: ${dca_value:,.2f}")
print(f"Net Gain/Loss: ${dca_value - dca_invested:,.2f}")
print(f"ROI: {dca_roi:.2f}%\n")

# Optional: print logs
# for log in logs:
#     print(log)
