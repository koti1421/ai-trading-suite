from __future__ import annotations

import hashlib


# Placeholder sentiment: deterministic in [-1, 1] so API is stable during demos.
def mock_sentiment_score(ticker: str) -> float:
    digest = hashlib.sha256(ticker.upper().encode("utf-8")).hexdigest()
    bucket = int(digest[:8], 16) / 0xFFFFFFFF
    return round((bucket * 2.0) - 1.0, 3)
