import yfinance as yf

data = yf.download("NVDA", period="1mo")

print(data.head(5))

print(len(data))

data.columns = data.columns.droplevel("Ticker")

data = data.reset_index()

data["ticker"] = "NVDA"

data.columns = data.columns.str.lower()

data = data[["date", "ticker", "open", "high", "low", "close", "volume"]]
data.to_csv("data/nvda.csv", index=False)


