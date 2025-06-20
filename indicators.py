import yfinance as yf
import pandas as pd
import ta

def get_rsi(symbol, period=14):
    try:
        data = yf.download(symbol, period="2mo", interval="1d")
        if data.empty:
            return None
        rsi = ta.momentum.RSIIndicator(data['Close'], window=period)
        return round(rsi.rsi().iloc[-1], 2)
    except Exception as e:
        print(f"[RSI ERROR] {e}")
        return None
      
  
def get_vix():
    try:
        data = yf.download("^VIX", period="5d", interval="1d")
        if data.empty:
            return None
        return round(data['Close'].iloc[-1], 2)
    except Exception as e:
        print(f"[VIX ERROR] {e}")
        return None



import requests
import re

def get_fear_greed_index():
    try:
        response = requests.get("https://money.cnn.com/data/fear-and-greed/")
        match = re.search(r'Fear & Greed Index is at (\d+)', response.text)
        if match:
            return int(match.group(1))
        return None
    except Exception as e:
        print(f"[FG INDEX ERROR] {e}")
        return None
