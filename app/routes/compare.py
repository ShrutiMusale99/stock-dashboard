from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import StockPrice

router = APIRouter()

@router.get("/compare", tags=["Compare"])
def compare_stocks(
    symbol1: str = Query(..., description="First stock symbol e.g. TCS"),
    symbol2: str = Query(..., description="Second stock symbol e.g. INFY"),
    days: int = Query(30, description="Number of days to compare"),
    db: Session = Depends(get_db)
):
    def get_data(symbol):
        records = (
            db.query(StockPrice)
            .filter(StockPrice.Symbol == symbol.upper())
            .order_by(StockPrice.Date.desc())
            .limit(days)
            .all()
        )
        if not records:
            raise HTTPException(status_code=404, detail=f"No data found for: {symbol}")
        return records[::-1]
    
    data1 = get_data(symbol1)
    data2 = get_data(symbol2)
    
    def summarize(records, symbol):
        closes = [r.Close for r in records]
        returns = [r.Daily_Return for r in records if r.Daily_Return is not None]
        return {
            "symbol": symbol.upper(),
            "start_price": closes[0],
            "end_price": closes[-1],
            "total_return_pct": round((closes[-1] - closes[0]) / closes[0] * 100, 2),
            "avg_daily_return": round(sum(returns) / len(returns), 4) if returns else None,
            "max_price": round(max(closes), 2),
            "min_price": round(min(closes), 2),
        }
    
    return {
        "period_days": days,
        "stock1": summarize(data1, symbol1),
        "stock2": summarize(data2, symbol2)
    }