import yfinance as yf
import pandas as pd

tickers = ["NVDA", "AAPL", "MSFT"]


def extract(ticker):
    data = yf.download(ticker, period="1mo")
    return data


def transform(data, ticker):
    data.columns = data.columns.droplevel("Ticker")
    data = data.reset_index()
    data["ticker"] = ticker
    data.columns = data.columns.str.lower()
    data = data[["date", "ticker", "open", "high", "low", "close", "volume"]]
    return data


def main():
    frames = []
    for t in tickers:
        raw = extract(t)
        clean = transform(raw, t)
        frames.append(clean)

    prices = pd.concat(frames, ignore_index=True)
    prices.to_csv("data/prices.csv", index=False)
    print(prices["ticker"].value_counts())


if __name__ == "__main__":
    main()