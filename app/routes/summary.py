from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import StockPrice

router = APIRouter()

@router.get("/summary/{symbol}", tags=["Summary"])
def get_summary(symbol: str, db: Session = Depends(get_db)):
    result = (
        db.query(
            func.max(StockPrice.High).label("week52_high"),
            func.min(StockPrice.Low).label("week52_low"),
            func.avg(StockPrice.Close).label("avg_close"),
            func.count(StockPrice.id).label("total_records")
        )
        .filter(StockPrice.Symbol == symbol.upper())
        .first()
    )
    
    if not result or result.total_records == 0:
        raise HTTPException(status_code=404, detail=f"No data found for symbol: {symbol}")
    
    latest = (
        db.query(StockPrice)
        .filter(StockPrice.Symbol == symbol.upper())
        .order_by(StockPrice.Date.desc())
        .first()
    )
    
    return {
        "symbol": symbol.upper(),
        "52_week_high": round(result.week52_high, 2),
        "52_week_low": round(result.week52_low, 2),
        "average_close": round(result.avg_close, 2),
        "latest_close": latest.Close,
        "latest_date": latest.Date
    }