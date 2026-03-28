# 📈 Stock Data Intelligence Dashboard

A mini financial data platform built with **FastAPI + SQLite + Chart.js**.

## 🚀 Features
- Fetches 1 year of real stock data for 5 NSE-listed companies (TCS, INFY, RELIANCE, HDFCBANK, WIPRO)
- REST API with auto-generated Swagger documentation
- Interactive dashboard with price chart and 7-day moving average
- Custom metric: 7-day Volatility Score
- 52-week High/Low and Daily Return calculations

## 🛠️ Tech Stack
- **Backend:** Python, FastAPI, SQLAlchemy, yfinance, Pandas
- **Database:** SQLite
- **Frontend:** HTML, Chart.js

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/stock-dashboard.git
cd stock-dashboard
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed the database
```bash
python -m app.utils.data_prep
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

### 6. Open in browser
- Dashboard: http://127.0.0.1:8000/ui
- Swagger API Docs: http://127.0.0.1:8000/docs

## 📊 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /companies | GET | List all companies |
| /data/{symbol} | GET | Last 30 days of stock data |
| /summary/{symbol} | GET | 52W high, low, avg close |
| /compare?symbol1=X&symbol2=Y | GET | Compare two stocks |

## 📐 Custom Metric: Volatility Score
A 7-day rolling standard deviation of daily returns.
Higher score = more volatile/risky stock.