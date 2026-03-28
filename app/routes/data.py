from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import StockPrice

router = APIRouter()

@router.get("/data/{symbol}", tags=["Stock Data"])
def get_stock_data(symbol: str, days: int = 30, db: Session = Depends(get_db)):
    records = (
        db.query(StockPrice)
        .filter(StockPrice.Symbol == symbol.upper())
        .order_by(StockPrice.Date.desc())
        .limit(days)
        .all()
    )
    
    if not records:
        raise HTTPException(status_code=404, detail=f"No data found for symbol: {symbol}")
    
    records = records[::-1]
    
    return {
        "symbol": symbol.upper(),
        "days_returned": len(records),
        "data": [
            {
                "date": r.Date,
                "open": r.Open,
                "high": r.High,
                "low": r.Low,
                "close": r.Close,
                "volume": int(r.Volume),
                "daily_return": r.Daily_Return,
                "ma_7": r.MA_7,
                "volatility_7d": r.Volatility_7D
            }
            for r in records
        ]
    }