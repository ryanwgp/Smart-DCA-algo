import backtrader as bt
import yfinance as yf
from strategy import SmartDCAStrategy

# --- Step 1: Download VOO daily data and reset column format ---
print("Fetching historical VOO data...")
raw_data = yf.download("VOO", start="2015-01-01", end="2024-12-31", auto_adjust=True)

# Ensure columns are correctly named for Backtrader (must be: Open, High, Low, Close, Volume, Adj Close)
data = raw_data[["Open", "High", "Low", "Close", "Volume"]].copy()
data.dropna(inplace=True)

# --- Step 2: Convert to Backtrader-compatible data feed ---
data_feed = bt.feeds.PandasData(dataname=data)

# --- Step 3: Set up Backtrader engine ---
cerebro = bt.Cerebro()
cerebro.addstrategy(SmartDCAStrategy)
cerebro.adddata(data_feed)

# Optional: Set initial capital and commissions for realism
cerebro.broker.set_cash(50000)
cerebro.broker.setcommission(commission=0.001)  # 0.1% commission

# --- Step 4: Run the strategy ---
print("\n--- Running Smart DCA Strategy ---\n")
cerebro.run()

# --- Step 5: Final portfolio summary ---
final_value = cerebro.broker.getvalue()
print(f"\n--- Final Portfolio Value: ${final_value:,.2f} ---")
