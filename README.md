# AI Trading Suite (Separate Project)

A fresh standalone project with:
- Python FastAPI backend for market data, scoring, and mock portfolio APIs
- React + Tailwind frontend for a non-trader-friendly dashboard

## Stack
- Backend: FastAPI, yfinance, pandas
- Frontend: React (Vite), Tailwind CSS

## Backend Run
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Frontend Run
```bash
cd frontend
npm install
npm run dev
```

Set API base if needed:
```bash
export VITE_API_BASE=http://localhost:8000/api
```

## API Endpoints
- `GET /api/portfolio`
- `GET /api/history`
- `GET /api/watchlist`
- `GET /api/analysis?ticker=AAPL`

## Pattern Followed
This repo uses the same workflow pattern:
1. GitHub Issue
2. Feature Branch
3. Pull Request to `main`
