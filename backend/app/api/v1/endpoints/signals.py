from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from app.services.price_service import price_service, VALID_TIMEFRAMES
from app.core.signal_generator import signal_generator, TradingSignal

router = APIRouter()


@router.get("/{timeframe}")
async def get_signal(timeframe: str) -> dict:
    """
    Get the current trading signal for a specific timeframe.

    Args:
        timeframe: One of 1m, 5m, 15m, 1h, 4h, 1d, 1w, 1M

    Returns:
        Trading signal with recommendation and indicator details
    """
    if timeframe not in VALID_TIMEFRAMES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid timeframe. Must be one of: {', '.join(VALID_TIMEFRAMES)}",
        )

    try:
        # Fetch price data
        df = await price_service.get_klines(interval=timeframe, limit=500)

        if len(df) < 50:
            raise HTTPException(
                status_code=400,
                detail="Not enough price data to generate signal",
            )

        # Generate signal
        signal = signal_generator.generate_signal(df, timeframe)

        return signal.to_dict()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
async def get_all_signals(
    timeframes: Optional[str] = Query(
        default="1h,4h,1d",
        description="Comma-separated list of timeframes",
    )
) -> dict:
    """
    Get trading signals for multiple timeframes.

    Args:
        timeframes: Comma-separated timeframes (default: 1h,4h,1d)

    Returns:
        Dictionary of signals keyed by timeframe
    """
    requested = [tf.strip() for tf in timeframes.split(",")]

    # Validate timeframes
    invalid = [tf for tf in requested if tf not in VALID_TIMEFRAMES]
    if invalid:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid timeframes: {', '.join(invalid)}. Must be one of: {', '.join(VALID_TIMEFRAMES)}",
        )

    signals = {}
    errors = {}

    for timeframe in requested:
        try:
            df = await price_service.get_klines(interval=timeframe, limit=500)

            if len(df) >= 50:
                signal = signal_generator.generate_signal(df, timeframe)
                signals[timeframe] = signal.to_dict()
            else:
                errors[timeframe] = "Not enough data"

        except Exception as e:
            errors[timeframe] = str(e)

    return {
        "signals": signals,
        "errors": errors if errors else None,
    }
