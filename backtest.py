import backtrader as bt
import yfinance as yf
import pandas as pd
from strategy import SmartDCAStrategy

print("Fetching historical VOO data...")
raw_data = yf.download('VOO', start='2018-01-01', end='2024-01-01', auto_adjust=True)

# Flatten MultiIndex if needed
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [col[0].lower() for col in raw_data.columns]
else:
    raw_data.columns = [col.lower() for col in raw_data.columns]

# Rename to match Backtrader's expected format (optional, depending on source)
data = raw_data.rename(columns={
    'open': 'open',
    'high': 'high',
    'low': 'low',
    'close': 'close',
    'volume': 'volume'
})

# Drop rows with missing values
data.dropna(inplace=True)

# Load into Backtrader
bt_data = bt.feeds.PandasData(dataname=data)

# Set up backtest engine
cerebro = bt.Cerebro()
cerebro.addstrategy(SmartDCAStrategy)
cerebro.adddata(bt_data)
cerebro.run()

# --- Step 5: Final portfolio summary ---
final_value = cerebro.broker.getvalue()
print(f"\n--- Final Portfolio Value: ${final_value:,.2f} ---")
