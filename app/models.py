from sqlalchemy import Column, Integer, String, Float
from app.database import Base, engine

class StockPrice(Base):
    __tablename__ = "stock_prices"

    id = Column(Integer, primary_key=True, index=True)
    Symbol = Column(String, index=True)
    Date = Column(String)
    Open = Column(Float)
    High = Column(Float)
    Low = Column(Float)
    Close = Column(Float)
    Volume = Column(Float)
    Daily_Return = Column(Float)
    MA_7 = Column(Float)
    Week52_High = Column(Float)
    Week52_Low = Column(Float)
    Volatility_7D = Column(Float)

# Create all tables in the database
Base.metadata.create_all(bind=engine)