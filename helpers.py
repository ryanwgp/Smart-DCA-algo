from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetCalendarRequest
from datetime import datetime
import pytz
from config import ALPACA_API_KEY, ALPACA_SECRET_KEY, PAPER

def is_first_market_day():
    """Returns True if today is the first market-open day of the current month."""
    eastern = pytz.timezone("US/Eastern")
    today = datetime.now(eastern).date()

    # Alpaca client setup
    client = TradingClient(ALPACA_API_KEY, ALPACA_SECRET_KEY, paper=PAPER)

    # Get calendar range for this month
    month_start = today.replace(day=1)
    month_end = today.replace(day=28)
    while True:
        try:
            month_end = month_end.replace(day=month_end.day + 1)
        except:
            break

    cal_request = GetCalendarRequest(start=month_start.isoformat(), end=month_end.isoformat())
    calendar = client.get_calendar(cal_request)

    if not calendar:
        return False

    first_trading_day = calendar[0].date
    return today == first_trading_day
