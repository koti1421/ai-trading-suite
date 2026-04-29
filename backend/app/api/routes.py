from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query

from app.models import AnalysisResult, PortfolioResponse, TradeHistoryItem, WatchlistItem
from app.services.analysis import evaluate_ticker
from app.services.mock_store import get_mock_history, get_mock_portfolio, get_mock_watchlist

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/analysis", response_model=AnalysisResult)
def analysis(ticker: str = Query(..., min_length=1, max_length=10)) -> AnalysisResult:
    try:
        return evaluate_ticker(ticker)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {exc}") from exc


@router.get("/portfolio", response_model=PortfolioResponse)
def portfolio() -> PortfolioResponse:
    return get_mock_portfolio()


@router.get("/history", response_model=list[TradeHistoryItem])
def history() -> list[TradeHistoryItem]:
    return get_mock_history()


@router.get("/watchlist", response_model=list[WatchlistItem])
def watchlist() -> list[WatchlistItem]:
    return get_mock_watchlist()
