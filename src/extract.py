import yfinance as yf
import pandas as pd

tickers = ["NVDA", "AAPL", "MSFT"]
frames = []

for t in tickers:
    data = yf.download(t, period="1mo")
    data.columns = data.columns.droplevel("Ticker")
    data = data.reset_index()
    data["ticker"] = t
    data.columns = data.columns.str.lower()
    data = data[["date", "ticker", "open", "high", "low", "close", "volume"]]
    frames.append(data)

prices = pd.concat(frames, ignore_index=True)
prices.to_csv("data/prices.csv", index=False)
print(prices["ticker"].value_counts())