import backtrader as bt
import yfinance as yf
import pandas as pd
from strategy import SmartDCAStrategy

print("Fetching historical VOO data...")

# Download data with single-level columns
raw_data = yf.download("VOO", start="2015-01-01", end="2024-12-31", auto_adjust=True)

# DEBUG: Check for multi-index columns and flatten if needed
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [' '.join(col).strip() for col in raw_data.columns.values]

# Rename columns to match what Backtrader expects
data = raw_data.rename(columns={
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Volume": "volume"
})[["open", "high", "low", "close", "volume"]].copy()

data.dropna(inplace=True)

# Convert to Backtrader Data Feed
data_feed = bt.feeds.PandasData(dataname=data)

# Initialize Backtrader engine
cerebro = bt.Cerebro()
cerebro.adddata(data_feed)
cerebro.addstrategy(SmartDCAStrategy)

print("\n--- Running Smart DCA Strategy ---")
cerebro.run()

# --- Step 5: Final portfolio summary ---
final_value = cerebro.broker.getvalue()
print(f"\n--- Final Portfolio Value: ${final_value:,.2f} ---")
