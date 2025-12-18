# data.py
import yfinance as yf
import pandas as pd

def get_stock_data(symbol: str, period="6mo"):
    """
    Fetch historical stock data using yfinance.
    NSE symbols example: RELIANCE.NS, TCS.NS
    """
    ticker = yf.Ticker(symbol)
    df = ticker.history(period=period)
    if df.empty:
        return None
    df = df.reset_index()
    return df

def add_moving_averages(df: pd.DataFrame):
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()
    return df
