import backtrader as bt

class SmartDCAStrategy(bt.Strategy):
    params = dict(
        baseline_dca_amount=1000,
        rsi_buy_amount=250,
        rsi_period=14,
        rsi_threshold=40,
        dca_day=1,  # Day of month for DCA
    )

    def __init__(self):
        self.rsi = bt.indicators.RSI(self.data.close, period=self.params.rsi_period)
        self.total_invested = 0  # New: track invested cash

    def next(self):
        dt = self.data.datetime.date(0)
        price = self.data.close[0]

        # Monthly DCA (1st of month)
        if dt.day == self.params.dca_day:
            shares = self.params.baseline_dca_amount / price
            self.buy(size=shares)
            self.total_invested += self.params.baseline_dca_amount
            print(f"[{dt}] Baseline DCA: ${self.params.baseline_dca_amount} at ${price:.2f}")

        # RSI buy signal
        elif self.rsi[0] < self.params.rsi_threshold:
            shares = self.params.rsi_buy_amount / price
            self.buy(size=shares)
            self.total_invested += self.params.rsi_buy_amount
            print(f"[{dt}] RSI Buy Trigger: ${self.params.rsi_buy_amount} at ${price:.2f}")

    def stop(self):
        final_value = self.broker.getvalue()
        invested = self.total_invested
        net_gain = final_value - invested
        roi = (net_gain / invested) * 100 if invested else 0

        print(f"\n--- Strategy Summary ---")
        print(f"Total Invested: ${invested:,.2f}")
        print(f"Final Portfolio Value: ${final_value:,.2f}")
        print(f"Net Gain/Loss: ${net_gain:,.2f}")
        print(f"ROI: {roi:.2f}%")
