import backtrader as bt
from datetime import datetime, timedelta
from config import (
    MAX_PRINCIPAL,
    BASELINE_MONTHLY_DCA,
    TRIGGERS,
    ADDITIONAL_INVEST,
    COOLDOWN_DAYS
)

class SmartDCAStrategy(bt.Strategy):
    def __init__(self):
        self.month_start = self.data.datetime.date(0).replace(day=1)
        self.cash_invested = 0
        self.last_signal_dates = {key: None for key in TRIGGERS}

    def next(self):
        current_date = self.data.datetime.date(0)
        current_price = self.data.close[0]

        # Baseline DCA (monthly only)
        if current_date.day == 1 and self.cash_invested + BASELINE_MONTHLY_DCA <= MAX_PRINCIPAL:
            size = BASELINE_MONTHLY_DCA / current_price
            self.buy(size=size)
            self.cash_invested += BASELINE_MONTHLY_DCA
            print(f"[{current_date}] Baseline DCA: ${BASELINE_MONTHLY_DCA} at ${current_price:.2f}")

        # Example signal logic (replace with real indicators later)
        # Simulate RSI dropping below 30
        rsi_value = 29  # Stub: plug in from indicator logic
        if rsi_value < TRIGGERS["RSI"]:
            last = self.last_signal_dates["RSI"]
            cooldown = COOLDOWN_DAYS["RSI"]
            if not last or (current_date - last).days >= cooldown:
                amount = ADDITIONAL_INVEST["RSI"]
                if self.cash_invested + amount <= MAX_PRINCIPAL:
                    size = amount / current_price
                    self.buy(size=size)
                    self.cash_invested += amount
                    self.last_signal_dates["RSI"] = current_date
                    print(f"[{current_date}] RSI Buy Trigger: ${amount} at ${current_price:.2f}")
