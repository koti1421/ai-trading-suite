from __future__ import annotations

import pandas as pd

from app.models import AnalysisResult
from app.services.market_data import fetch_year_data
from app.services.sentiment import mock_sentiment_score


def _calc_rsi(close: pd.Series, period: int = 14) -> float | None:
    if close.empty or len(close) < period + 2:
        return None
    delta = close.diff()
    gain = delta.clip(lower=0).rolling(period).mean()
    loss = -delta.clip(upper=0).rolling(period).mean()
    rs = gain / loss.replace(0, 1e-9)
    rsi = 100 - (100 / (1 + rs))
    return float(rsi.iloc[-1]) if not rsi.empty else None


def _calc_macd_hist(close: pd.Series) -> float | None:
    if close.empty or len(close) < 35:
        return None
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()
    hist = macd - signal
    return float(hist.iloc[-1]) if not hist.empty else None


def _moving_average_signal(close: pd.Series) -> float | None:
    if close.empty or len(close) < 55:
        return None
    sma20 = close.rolling(20).mean().iloc[-1]
    sma50 = close.rolling(50).mean().iloc[-1]
    price = close.iloc[-1]

    score = 0.0
    if price > sma20:
        score += 0.5
    if sma20 > sma50:
        score += 0.5
    return score


def _candlestick_signal(df: pd.DataFrame) -> float | None:
    if df.empty or len(df) < 3:
        return None

    c = df.iloc[-1]
    p = df.iloc[-2]

    body = abs(c["close"] - c["open"])
    candle_range = c["high"] - c["low"]
    if candle_range <= 0:
        return 0.0

    upper_wick = c["high"] - max(c["open"], c["close"])
    lower_wick = min(c["open"], c["close"]) - c["low"]

    score = 0.0

    # Bullish engulfing
    if p["close"] < p["open"] and c["close"] > c["open"] and c["close"] > p["open"] and c["open"] < p["close"]:
        score += 1.0

    # Bearish engulfing
    if p["close"] > p["open"] and c["close"] < c["open"] and c["open"] > p["close"] and c["close"] < p["open"]:
        score -= 1.0

    # Hammer-like candle
    if lower_wick > body * 2 and upper_wick < body * 0.7 and c["close"] > c["open"]:
        score += 0.6

    # Shooting-star-like candle
    if upper_wick > body * 2 and lower_wick < body * 0.7 and c["close"] < c["open"]:
        score -= 0.6

    return score


def evaluate_ticker(ticker: str) -> AnalysisResult:
    data = fetch_year_data(ticker)
    daily = data["daily"]
    hourly = data["hourly"]

    if daily.empty or hourly.empty:
        return AnalysisResult(
            ticker=ticker.upper(),
            action="HOLD",
            score=0.0,
            confidence=0.0,
            notes=["Insufficient market data (API limitation or symbol unavailable)."],
        )

    close = daily["close"].astype(float)

    rsi = _calc_rsi(close)
    macd_hist = _calc_macd_hist(close)
    ma_signal = _moving_average_signal(close)
    candle_signal = _candlestick_signal(hourly)
    sentiment = mock_sentiment_score(ticker)

    # Normalize sub-scores into roughly [-1, 1]
    rsi_signal = 0.0
    if rsi is not None:
        if rsi < 35:
            rsi_signal = 1.0
        elif rsi > 70:
            rsi_signal = -1.0
        else:
            rsi_signal = (50 - rsi) / 20

    macd_signal = 0.0 if macd_hist is None else max(min(macd_hist * 3, 1.0), -1.0)
    ma_signal_norm = 0.0 if ma_signal is None else (ma_signal * 2 - 1)
    candle_signal_norm = 0.0 if candle_signal is None else max(min(candle_signal, 1.0), -1.0)

    # Weighted ensemble
    weights = {
        "candles": 0.35,
        "rsi": 0.20,
        "macd": 0.20,
        "ma": 0.15,
        "sentiment": 0.10,
    }

    score = (
        candle_signal_norm * weights["candles"]
        + rsi_signal * weights["rsi"]
        + macd_signal * weights["macd"]
        + ma_signal_norm * weights["ma"]
        + sentiment * weights["sentiment"]
    )

    # Execution rules
    buy_threshold = 0.35
    sell_threshold = -0.35

    if score >= buy_threshold:
        action = "BUY"
    elif score <= sell_threshold:
        action = "SELL"
    else:
        action = "HOLD"

    confidence = min(abs(score) / 0.8, 1.0)

    notes: list[str] = []
    if rsi is not None:
        notes.append(f"RSI={rsi:.2f}")
    if macd_hist is not None:
        notes.append(f"MACD hist={macd_hist:.4f}")
    notes.append("Candlestick + indicators + sentiment weighted ensemble")

    return AnalysisResult(
        ticker=ticker.upper(),
        action=action,
        score=round(score, 4),
        confidence=round(confidence, 4),
        rsi=None if rsi is None else round(rsi, 3),
        macd_hist=None if macd_hist is None else round(macd_hist, 5),
        moving_average_signal=round(ma_signal_norm, 4),
        candlestick_signal=round(candle_signal_norm, 4),
        sentiment_score=round(sentiment, 4),
        notes=notes,
    )
