import backtrader as bt
import yfinance as yf
from datetime import datetime
from config import MAX_PRINCIPAL, BASELINE_MONTHLY_DCA
from strategy import SmartDCAStrategy  # Make sure your strategy is in strategy.py

# --- Baseline Buy-and-Hold Strategy ---
class BaselineBuyAndHoldStrategy(bt.Strategy):
    def __init__(self):
        self.invested = False

    def next(self):
        if not self.invested:
            price = self.datas[0].close[0]
            size = MAX_PRINCIPAL / price
            self.buy(size=size)
            self.invested = True

# --- Backtest Runner ---
def run_backtest():
    # Smart DCA strategy backtest
    print("\n--- Running Smart DCA Strategy ---")
    cerebro_dca = bt.Cerebro()
    cerebro_dca.addstrategy(SmartDCAStrategy)
    cerebro_dca.broker.set_cash(MAX_PRINCIPAL)
    data1 = bt.feeds.YahooFinanceData(dataname='VOO',
                                      fromdate=datetime(2020, 1, 1),
                                      todate=datetime(2024, 12, 31))
    cerebro_dca.adddata(data1)
    cerebro_dca.run()
    dca_final = cerebro_dca.broker.getvalue()
    print(f"Smart DCA Final Value: ${dca_final:,.2f}")

    # Baseline Buy and Hold backtest
    print("\n--- Running Baseline Buy and Hold Strategy ---")
    cerebro_base = bt.Cerebro()
    cerebro_base.addstrategy(BaselineBuyAndHoldStrategy)
    cerebro_base.broker.set_cash(MAX_PRINCIPAL)
    data2 = bt.feeds.YahooFinanceData(dataname='VOO',
                                      fromdate=datetime(2020, 1, 1),
                                      todate=datetime(2024, 12, 31))
    cerebro_base.adddata(data2)
    cerebro_base.run()
    base_final = cerebro_base.broker.getvalue()
    print(f"Buy and Hold Final Value: ${base_final:,.2f}")

    # Comparison
    print("\n--- Comparison ---")
    diff = dca_final - base_final
    if diff > 0:
        print(f"Smart DCA outperformed by ${diff:,.2f}")
    else:
        print(f"Smart DCA underperformed by ${-diff:,.2f}")

# --- Entry Point ---
if __name__ == "__main__":
    run_backtest()
