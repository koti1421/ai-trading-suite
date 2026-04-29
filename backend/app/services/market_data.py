from __future__ import annotations

import time
from dataclasses import dataclass

import pandas as pd
import yfinance as yf


@dataclass
class FetchConfig:
    max_retries: int = 3
    base_delay_seconds: float = 0.75


def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    df = df.rename(
        columns={
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume",
        }
    )
    keep = [c for c in ["open", "high", "low", "close", "volume"] if c in df.columns]
    out = df[keep].copy()
    out = out.dropna()
    return out


def _fetch_with_retries(symbol: str, period: str, interval: str, cfg: FetchConfig) -> pd.DataFrame:
    for attempt in range(cfg.max_retries):
        try:
            ticker = yf.Ticker(symbol)
            raw = ticker.history(period=period, interval=interval, auto_adjust=False, prepost=False)
            clean = _normalize(raw)
            if not clean.empty:
                return clean
        except Exception:
            pass

        if attempt < cfg.max_retries - 1:
            backoff = cfg.base_delay_seconds * (2**attempt)
            time.sleep(backoff)

    return pd.DataFrame()


def fetch_year_data(symbol: str, cfg: FetchConfig | None = None) -> dict[str, pd.DataFrame]:
    cfg = cfg or FetchConfig()

    # 1y daily candles
    daily = _fetch_with_retries(symbol=symbol, period="1y", interval="1d", cfg=cfg)

    # Intraday approximation for last 60 days at 1h resolution
    hourly = _fetch_with_retries(symbol=symbol, period="60d", interval="60m", cfg=cfg)

    return {"daily": daily, "hourly": hourly}
