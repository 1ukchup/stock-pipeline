import yfinance as yf

data = yf.download("NVDA", period="1mo")

print(data.head())
print(len(data))

data.to_csv("data/nvda.csv")