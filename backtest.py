import yfinance as yf
import backtrader as bt
import pandas as pd

from strategy import SmartDCAStrategy  # Make sure this file exists

# --- Fetch and prepare data ---
print("Fetching historical VOO data...")
raw_data = yf.download("VOO", start="2018-01-01", end="2024-01-01", auto_adjust=False)

# Flatten MultiIndex if present
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [col[1].lower() for col in raw_data.columns]
else:
    raw_data.columns = raw_data.columns.str.lower()

print("\nColumn names after flattening and lowercasing:")
print(raw_data.columns.tolist())

# Drop rows with missing essential data
required_cols = ['open', 'high', 'low', 'close', 'volume']
missing_cols = [col for col in required_cols if col not in raw_data.columns]
if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

raw_data.dropna(subset=required_cols, inplace=True)

# Confirm structure
print(raw_data.head())

# --- Set up backtrader ---
cerebro = bt.Cerebro()
cerebro.broker.set_cash(50000.0)

data = bt.feeds.PandasData(dataname=raw_data)
cerebro.adddata(data)
cerebro.addstrategy(SmartDCAStrategy)

# --- Run strategy ---
print("\n--- Running Smart DCA Strategy ---")
results = cerebro.run()
portfolio_value = cerebro.broker.getvalue()

# Calculate total invested capital from strategy instance
strategy = results[0]
invested = getattr(strategy, "total_invested", 0)

# --- Report Results ---
print("\n--- Strategy Summary ---")
print(f"Total Invested: ${invested:,.2f}")
print(f"Final Portfolio Value: ${portfolio_value:,.2f}")
print(f"Net Gain/Loss: ${portfolio_value - invested:,.2f}")
print(f"ROI: {((portfolio_value - invested) / invested) * 100:.2f}%" if invested > 0 else "ROI: N/A")

# --- Benchmark: Buy & Hold ---
print("\n--- Running Buy & Hold Strategy ---")
initial_price = raw_data.iloc[0]['close']
final_price = raw_data.iloc[-1]['close']
shares = 50000 / initial_price
final_value_bh = shares * final_price

print("\n--- Buy & Hold Summary ---")
print(f"Total Invested: $50,000.00")
print(f"Final Portfolio Value: ${final_value_bh:,.2f}")
print(f"Net Gain/Loss: ${final_value_bh - 50000:,.2f}")
print(f"ROI: {((final_value_bh - 50000) / 50000) * 100:.2f}%")
