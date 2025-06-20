from calculate import calculate_investment
from config import BASELINE_MONTHLY_DCA
from trade import place_order
from datetime import datetime
import pytz

eastern = pytz.timezone("US/Eastern")
now = datetime.now(eastern)
date_str = now.strftime("%Y-%m-%d %H:%M:%S")

def main():
    print(f"\n🟢 Running Smart DCA Bot at {date_str}...")

    # Get smart signal amount
    smart_amount, triggers = calculate_investment()

    total_invest = smart_amount

    # Check if it's the first trading day of the month (very basic)
    if now.day == 1:  # You could refine this later to check for first market open
        print(f"📅 Monthly DCA - Adding baseline ${BASELINE_MONTHLY_DCA}")
        total_invest += BASELINE_MONTHLY_DCA
        triggers.append("Monthly Scheduled DCA")

    if total_invest > 0:
        print(f"📈 Investing ${total_invest}")
        place_order("VOO", total_invest)
    else:
        print("📉 No trade placed today.")

    if triggers:
        print("🚨 Triggers:")
        for t in triggers:
            print(f" - {t}")
    else:
        print("No triggers fired.")

if __name__ == "__main__":
    main()
