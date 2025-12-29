import httpx
import pandas as pd
from typing import Optional
from datetime import datetime

from app.config import settings


TIMEFRAME_MAP = {
    "1m": "1m",
    "5m": "5m",
    "15m": "15m",
    "1h": "1h",
    "4h": "4h",
    "1d": "1d",
    "1w": "1w",
    "1M": "1M",
}

VALID_TIMEFRAMES = list(TIMEFRAME_MAP.keys())


class PriceService:
    """Service for fetching Bitcoin price data from Binance API."""

    def __init__(self):
        self.base_url = settings.binance_base_url
        self.client: Optional[httpx.AsyncClient] = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self.client is None:
            self.client = httpx.AsyncClient(timeout=30.0)
        return self.client

    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None

    async def get_klines(
        self,
        symbol: str = "BTCUSDT",
        interval: str = "1h",
        limit: int = 500,
    ) -> pd.DataFrame:
        """
        Fetch OHLCV (candlestick) data from Binance API.

        Args:
            symbol: Trading pair (default: BTCUSDT)
            interval: Timeframe (1m, 5m, 15m, 1h, 4h, 1d, 1w, 1M)
            limit: Number of candles to fetch (max 1000)

        Returns:
            DataFrame with columns: timestamp, open, high, low, close, volume
        """
        client = await self._get_client()
        url = f"{self.base_url}/api/v3/klines"

        params = {
            "symbol": symbol,
            "interval": TIMEFRAME_MAP.get(interval, interval),
            "limit": min(limit, 1000),
        }

        response = await client.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        df = pd.DataFrame(
            data,
            columns=[
                "timestamp",
                "open",
                "high",
                "low",
                "close",
                "volume",
                "close_time",
                "quote_volume",
                "trades",
                "taker_buy_base",
                "taker_buy_quote",
                "ignore",
            ],
        )

        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        for col in ["open", "high", "low", "close", "volume"]:
            df[col] = df[col].astype(float)

        return df[["timestamp", "open", "high", "low", "close", "volume"]]

    async def get_current_price(self, symbol: str = "BTCUSDT") -> dict:
        """
        Get current Bitcoin price.

        Returns:
            Dict with price and 24h change info
        """
        client = await self._get_client()

        # Get current price
        price_url = f"{self.base_url}/api/v3/ticker/price"
        price_response = await client.get(price_url, params={"symbol": symbol})
        price_response.raise_for_status()
        current_price = float(price_response.json()["price"])

        # Get 24h stats for change percentage
        stats_url = f"{self.base_url}/api/v3/ticker/24hr"
        stats_response = await client.get(stats_url, params={"symbol": symbol})
        stats_response.raise_for_status()
        stats = stats_response.json()

        return {
            "symbol": symbol,
            "price": current_price,
            "price_change_24h": float(stats["priceChange"]),
            "price_change_percent_24h": float(stats["priceChangePercent"]),
            "high_24h": float(stats["highPrice"]),
            "low_24h": float(stats["lowPrice"]),
            "volume_24h": float(stats["volume"]),
            "timestamp": datetime.utcnow().isoformat(),
        }


# Singleton instance
price_service = PriceService()
