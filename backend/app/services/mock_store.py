from __future__ import annotations

from app.models import PortfolioResponse, Position, TradeHistoryItem, WatchlistItem


def get_mock_portfolio() -> PortfolioResponse:
    positions = [
        Position(symbol="AAPL", asset_type="stock", quantity=12, avg_price=188.3, current_price=193.7, pnl=64.8),
        Position(symbol="MSFT", asset_type="stock", quantity=5, avg_price=413.2, current_price=421.0, pnl=39.0),
        Position(symbol="SPY_530C", asset_type="option", quantity=2, avg_price=4.25, current_price=4.9, pnl=130.0),
    ]
    cash = 12150.0
    holdings_value = sum(p.current_price * p.quantity * (100 if p.asset_type == "option" else 1) for p in positions)
    return PortfolioResponse(
        total_balance=round(cash + holdings_value, 2),
        cash=cash,
        active_positions=positions,
    )


def get_mock_history() -> list[TradeHistoryItem]:
    return [
        TradeHistoryItem(
            id="t-1001",
            symbol="AAPL",
            side="BUY",
            asset_type="stock",
            quantity=12,
            price=188.3,
            timestamp="2026-04-26T14:18:00Z",
            reason="Bullish engulfing + RSI support",
        ),
        TradeHistoryItem(
            id="t-1002",
            symbol="SPY_530C",
            side="BUY",
            asset_type="option",
            quantity=2,
            price=4.25,
            timestamp="2026-04-26T15:10:00Z",
            reason="Momentum continuation with positive sentiment",
        ),
        TradeHistoryItem(
            id="t-1003",
            symbol="NVDA",
            side="SELL",
            asset_type="stock",
            quantity=3,
            price=914.0,
            timestamp="2026-04-27T16:00:00Z",
            reason="Take-profit target reached",
        ),
    ]


def get_mock_watchlist() -> list[WatchlistItem]:
    return [
        WatchlistItem(symbol="AAPL", company="Apple", score=0.54, action="BUY"),
        WatchlistItem(symbol="TSLA", company="Tesla", score=0.11, action="HOLD"),
        WatchlistItem(symbol="AMD", company="Advanced Micro Devices", score=0.39, action="BUY"),
        WatchlistItem(symbol="META", company="Meta Platforms", score=-0.28, action="HOLD"),
        WatchlistItem(symbol="NFLX", company="Netflix", score=-0.42, action="SELL"),
    ]
