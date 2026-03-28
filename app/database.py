from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database stored in the data/ folder
DATABASE_URL = "sqlite:///./data/stocks.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to be used in route handlers
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()