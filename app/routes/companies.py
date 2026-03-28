from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import StockPrice

router = APIRouter()

@router.get("/companies", tags=["Companies"])
def get_companies(db: Session = Depends(get_db)):
    symbols = db.query(StockPrice.Symbol).distinct().all()
    company_list = [s[0] for s in symbols]
    return {
        "total": len(company_list),
        "companies": company_list
    }