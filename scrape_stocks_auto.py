"""The stocks scraper module"""

from datetime import datetime, timedelta, timezone
import time
import requests
import holidays
from bs4 import BeautifulSoup

# Try to use zoneinfo, but prepare a fallback for Windows
try:
    from zoneinfo import ZoneInfo

    EASTERN_TZ = ZoneInfo("America/New_York")
except Exception:
    # Fallback to fixed offset if tzdata is missing (EST is UTC-5, EDT is UTC-4)
    # This is a basic fallback; 'pip install tzdata' is the better fix.
    EASTERN_TZ = timezone(timedelta(hours=-5))

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
}


def is_business_day(check_date):
    """The is_business_day function"""
    # This is often easier for linters to track
    us_holidays = holidays.country_holidays("US")
    return check_date.weekday() < 5 and check_date not in us_holidays


def is_market_open(now_dt):
    """The is_market_open function"""
    # Check business day using the date in New York
    if not is_business_day(now_dt.date()):
        return False

    # Market hours: 9:30 AM - 4:00 PM
    open_time = now_dt.replace(hour=9, minute=30, second=0, microsecond=0)
    close_time = now_dt.replace(hour=16, minute=0, second=0, microsecond=0)
    return open_time <= now_dt < close_time


def get_index_price(url, symbol):
    """The get_index_price function"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Yahoo Finance primary selector
        price_tag = soup.find(
            "fin-streamer", {"data-symbol": symbol, "data-field": "regularMarketPrice"}
        )
        if price_tag:
            return price_tag.text.strip()

    except Exception as e:
        print(f"\n[!] Error fetching {symbol}: {e}")
    return None


def main():
    """The main function"""
    indices = {
        "Dow Jones": ("https://finance.yahoo.com/quote/%5EDJI", "^DJI"),
        "S&P 500": ("https://finance.yahoo.com/quote/%5EGSPC", "^GSPC"),
        "Nasdaq": ("https://finance.yahoo.com/quote/%5EIXIC", "^IXIC"),
    }

    # Use the timezone-aware 'now'
    now = datetime.now(EASTERN_TZ)

    if not is_market_open(now):
        print(f"[{now.strftime('%H:%M:%S')}] Market is CLOSED (NY Time).")
        # return # Uncomment this to prevent running while closed

    print(f"Monitoring Market (Started at {now.strftime('%H:%M:%S')} EST)...")

    try:
        while True:
            current_now = datetime.now(EASTERN_TZ)

            if is_market_open(current_now):
                print(f"\n--- Update: {current_now.strftime('%H:%M:%S')} ---")
                for name, (url, symbol) in indices.items():
                    price = get_index_price(url, symbol)
                    print(f"{name:<12} : {price if price else 'N/A'}")
            else:
                print(
                    f"\rMarket Closed. Next check at {current_now.strftime('%H:%M:%S')}",
                    end="",
                )

            time.sleep(60)
    except KeyboardInterrupt:
        print("\nStopped by user.")


if __name__ == "__main__":
    main()
