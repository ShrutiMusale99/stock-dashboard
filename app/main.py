from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes import companies, data, summary, compare

app = FastAPI(
    title="Stock Data Intelligence Dashboard API",
    description="A mini financial data platform providing stock market insights.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(companies.router)
app.include_router(data.router)
app.include_router(summary.router)
app.include_router(compare.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to the Stock Data Intelligence Dashboard API 🚀"}

app.mount("/ui", StaticFiles(directory="frontend", html=True), name="frontend")