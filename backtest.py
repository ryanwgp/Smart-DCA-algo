import yfinance as yf
import backtrader as bt
import pandas as pd

from strategy import SmartDCAStrategy  # make sure this exists

# Fetch data
print("Fetching historical VOO data...")
raw_data = yf.download("VOO", start="2018-01-01", end="2024-01-01", auto_adjust=False, progress=True)

# Check and fix columns
raw_data = raw_data.rename(columns={
    'Open': 'open',
    'High': 'high',
    'Low': 'low',
    'Close': 'close',
    'Adj Close': 'adj_close',
    'Volume': 'volume'
})

# Confirm structure
print(raw_data.head())

# Drop any rows with NaNs in required columns
raw_data.dropna(subset=['open', 'high', 'low', 'close', 'volume'], inplace=True)

# Set up backtrader
cerebro = bt.Cerebro()
cerebro.broker.set_cash(50000.0)

data = bt.feeds.PandasData(dataname=raw_data)
cerebro.adddata(data)
cerebro.addstrategy(SmartDCAStrategy)

# Run strategy
print("\n--- Running Smart DCA Strategy ---")
results = cerebro.run()
portfolio_value = cerebro.broker.getvalue()

# Calculate invested capital
strategy = results[0]
invested = getattr(strategy, "total_invested", 0)

print("\n--- Strategy Summary ---")
print(f"Total Invested: ${invested:,.2f}")
print(f"Final Portfolio Value: ${portfolio_value:,.2f}")
print(f"Net Gain/Loss: ${portfolio_value - invested:,.2f}")
print(f"ROI: {((portfolio_value - invested) / invested) * 100:.2f}%")

# Buy & Hold comparison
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
