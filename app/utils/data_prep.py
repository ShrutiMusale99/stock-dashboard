import yfinance as yf
import pandas as pd
from app.database import engine, SessionLocal
from app.models import Base, StockPrice

STOCK_SYMBOLS = {
    "TCS": "TCS.NS",
    "INFY": "INFY.NS",
    "RELIANCE": "RELIANCE.NS",
    "HDFCBANK": "HDFCBANK.NS",
    "WIPRO": "WIPRO.NS"
}

def fetch_stock_data(symbol: str, period: str = "1y") -> pd.DataFrame:
    ticker_symbol = STOCK_SYMBOLS.get(symbol.upper(), symbol + ".NS")
    ticker = yf.Ticker(ticker_symbol)
    df = ticker.history(period=period)
    if df.empty:
        raise ValueError(f"No data found for symbol: {symbol}")
    return df

def clean_and_transform(df: pd.DataFrame, symbol: str) -> pd.DataFrame:
    df = df.reset_index()
    df = df[["Date", "Open", "High", "Low", "Close", "Volume"]]
    df.ffill(inplace=True)
    df.dropna(inplace=True)
    df["Date"] = pd.to_datetime(df["Date"]).dt.tz_localize(None)
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
    df["Daily_Return"] = ((df["Close"] - df["Open"]) / df["Open"] * 100).round(4)
    df["MA_7"] = df["Close"].rolling(window=7).mean().round(2)
    df["52W_High"] = df["Close"].rolling(window=252, min_periods=1).max().round(2)
    df["52W_Low"] = df["Close"].rolling(window=252, min_periods=1).min().round(2)
    df["Volatility_7D"] = df["Daily_Return"].rolling(window=7).std().round(4)
    df["Symbol"] = symbol.upper()
    return df

def seed_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    for symbol in STOCK_SYMBOLS:
        print(f"Fetching data for {symbol}...")
        try:
            raw_df = fetch_stock_data(symbol, period="1y")
            clean_df = clean_and_transform(raw_df, symbol)
            db.query(StockPrice).filter(StockPrice.Symbol == symbol).delete()
            for _, row in clean_df.iterrows():
                record = StockPrice(
                    Symbol=row["Symbol"],
                    Date=row["Date"],
                    Open=round(row["Open"], 2),
                    High=round(row["High"], 2),
                    Low=round(row["Low"], 2),
                    Close=round(row["Close"], 2),
                    Volume=row["Volume"],
                    Daily_Return=row["Daily_Return"],
                    MA_7=row["MA_7"],
                    Week52_High=row["52W_High"],
                    Week52_Low=row["52W_Low"],
                    Volatility_7D=row["Volatility_7D"]
                )
                db.add(record)
            db.commit()
            print(f"  ✅ {symbol}: {len(clean_df)} records saved.")
        except Exception as e:
            print(f"  ❌ Error for {symbol}: {e}")
    db.close()
    print("\nDatabase seeding complete!")

if __name__ == "__main__":
    seed_database()