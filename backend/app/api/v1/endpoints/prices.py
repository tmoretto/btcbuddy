from fastapi import APIRouter, HTTPException

from app.services.price_service import price_service, VALID_TIMEFRAMES

router = APIRouter()


@router.get("/current")
async def get_current_price() -> dict:
    """
    Get the current Bitcoin price with 24h statistics.

    Returns:
        Current price, 24h change, high, low, and volume
    """
    try:
        return await price_service.get_current_price()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{timeframe}")
async def get_price_data(timeframe: str, limit: int = 100) -> dict:
    """
    Get OHLCV candlestick data for a specific timeframe.

    Args:
        timeframe: One of 1m, 5m, 15m, 1h, 4h, 1d, 1w, 1M
        limit: Number of candles to return (max 1000)

    Returns:
        List of OHLCV candles
    """
    if timeframe not in VALID_TIMEFRAMES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid timeframe. Must be one of: {', '.join(VALID_TIMEFRAMES)}",
        )

    try:
        df = await price_service.get_klines(interval=timeframe, limit=min(limit, 1000))

        candles = []
        for _, row in df.iterrows():
            candles.append({
                "timestamp": row["timestamp"].isoformat(),
                "open": row["open"],
                "high": row["high"],
                "low": row["low"],
                "close": row["close"],
                "volume": row["volume"],
            })

        return {
            "timeframe": timeframe,
            "count": len(candles),
            "candles": candles,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
