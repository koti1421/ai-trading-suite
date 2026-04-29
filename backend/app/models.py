from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class AnalysisResult(BaseModel):
    ticker: str
    action: Literal["BUY", "SELL", "HOLD"]
    score: float
    confidence: float
    rsi: float | None = None
    macd_hist: float | None = None
    moving_average_signal: float | None = None
    candlestick_signal: float | None = None
    sentiment_score: float | None = None
    notes: list[str] = Field(default_factory=list)


class Position(BaseModel):
    symbol: str
    asset_type: Literal["stock", "option"]
    quantity: int
    avg_price: float
    current_price: float
    pnl: float


class PortfolioResponse(BaseModel):
    total_balance: float
    cash: float
    active_positions: list[Position]


class TradeHistoryItem(BaseModel):
    id: str
    symbol: str
    side: Literal["BUY", "SELL"]
    asset_type: Literal["stock", "option"]
    quantity: int
    price: float
    timestamp: str
    reason: str


class WatchlistItem(BaseModel):
    symbol: str
    company: str
    score: float
    action: Literal["BUY", "SELL", "HOLD"]
