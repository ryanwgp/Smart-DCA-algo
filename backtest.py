import backtrader as bt
import yfinance as yf
import pandas as pd
from strategy import SmartDCAStrategy

# Benchmark Strategy
class BuyAndHoldStrategy(bt.Strategy):
    def __init__(self):
        self.invested = False
        self.total_invested = 0

    def next(self):
        if not self.invested:
            cash = self.broker.get_cash()
            price = self.data.close[0]
            size = cash / price
            self.buy(size=size)
            self.total_invested = cash
            self.invested = True
            dt = self.data.datetime.date(0)
            print(f"[{dt}] Buy and Hold: Invested ${cash:.2f} at ${price:.2f}")

    def stop(self):
        final_value = self.broker.getvalue()
        gain = final_value - self.total_invested
        roi = (gain / self.total_invested) * 100 if self.total_invested else 0

        print(f"\n--- Buy & Hold Summary ---")
        print(f"Total Invested: ${self.total_invested:,.2f}")
        print(f"Final Portfolio Value: ${final_value:,.2f}")
        print(f"Net Gain/Loss: ${gain:,.2f}")
        print(f"ROI: {roi:.2f}%")

# Download and prepare VOO data
print("Fetching historical VOO data...")
raw_data = yf.download("VOO", start="2018-01-01", end="2024-01-01", progress=True)

# Ensure correct column names and remove multi-index if necessary
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = raw_data.columns.droplevel()
raw_data = raw_data.rename(columns={
    'Open': 'open', 'High': 'high', 'Low': 'low',
    'Close': 'close', 'Volume': 'volume'
})
data = bt.feeds.PandasData(dataname=raw_data)

# Run Smart DCA Strategy
print("\n--- Running Smart DCA Strategy ---")
cerebro_dca = bt.Cerebro()
cerebro_dca.broker.set_cash(50000)
cerebro_dca.adddata(data)
cerebro_dca.addstrategy(SmartDCAStrategy)
cerebro_dca.run()

# Run Buy and Hold Strategy
print("\n--- Running Buy & Hold Strategy ---")
cerebro_bh = bt.Cerebro()
cerebro_bh.broker.set_cash(50000)
cerebro_bh.adddata(data)
cerebro_bh.addstrategy(BuyAndHoldStrategy)
cerebro_bh.run()
