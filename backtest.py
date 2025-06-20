import backtrader as bt
import datetime

# === 1. Custom Strategy ===
class SmartDCAStrategy(bt.Strategy):
    def __init__(self):
        self.rsi = bt.ind.RSI_SMA(self.data.close, period=14)
        self.order = None
        self.last_investment = None  # Track when we last invested

    def next(self):
        # Get today's date
        current_date = self.data.datetime.date(0)

        # Monthly DCA investment on the first trading day of each month
        if self.last_investment is None or current_date.month != self.last_investment.month:
            self.buy(size=1)  # Simulate DCA buy
            print(f"[{current_date}] Monthly DCA triggered.")
            self.last_investment = current_date

        # Example: Buy if RSI is below 30 (signal-based logic)
        if self.rsi < 30 and self.order is None:
            self.order = self.buy(size=1)
            print(f"[{current_date}] Signal-based buy (RSI < 30).")

# === 2. Data Load ===
data = bt.feeds.YahooFinanceData(
    dataname='VOO',
    fromdate=datetime.datetime(2020, 1, 1),
    todate=datetime.datetime(2024, 12, 31)
)

# === 3. Backtest Engine ===
cerebro = bt.Cerebro()
cerebro.addstrategy(SmartDCAStrategy)
cerebro.adddata(data)
cerebro.broker.setcash(10000)
cerebro.broker.setcommission(commission=0.001)  # Simulate fees

# === 4. Run & Plot ===
print('Starting Portfolio Value:', cerebro.broker.getvalue())
cerebro.run()
print('Final Portfolio Value:', cerebro.broker.getvalue())
cerebro.plot()
