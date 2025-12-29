from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from datetime import datetime

from app.services.price_service import price_service
from app.core.signal_generator import signal_generator, SignalType

# Scheduler instance
scheduler = AsyncIOScheduler()

# Analysis intervals for each timeframe (in seconds)
TIMEFRAME_INTERVALS = {
    "1m": 60,        # Every 1 minute
    "5m": 300,       # Every 5 minutes
    "15m": 900,      # Every 15 minutes
    "1h": 3600,      # Every 1 hour
    "4h": 14400,     # Every 4 hours
    "1d": 86400,     # Every 24 hours
}

# Store last signals to detect changes
last_signals: dict = {}


async def run_analysis_job(timeframe: str):
    """
    Run analysis for a specific timeframe and check for signal changes.

    This job:
    1. Fetches latest price data
    2. Generates a signal
    3. Compares to previous signal
    4. If significant change, triggers notification
    """
    try:
        # Fetch price data
        df = await price_service.get_klines(interval=timeframe, limit=500)

        if len(df) < 50:
            print(f"[{timeframe}] Not enough data for analysis")
            return

        # Generate signal
        signal = signal_generator.generate_signal(df, timeframe)

        # Check if signal changed significantly
        prev_signal = last_signals.get(timeframe)

        should_notify = False
        if prev_signal is None:
            # First signal for this timeframe
            should_notify = signal.signal_type != SignalType.HOLD
        else:
            # Check for significant change
            should_notify = _is_significant_change(prev_signal, signal)

        # Update last signal
        last_signals[timeframe] = signal

        # Log the analysis
        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] {timeframe}: "
            f"{signal.signal_type.value} (confidence: {signal.confidence:.0%}, "
            f"notify: {should_notify})"
        )

        # TODO: If should_notify, send notifications to subscribed users
        # This will be implemented when we add user management

    except Exception as e:
        print(f"[{timeframe}] Analysis error: {e}")


def _is_significant_change(prev_signal, new_signal) -> bool:
    """
    Determine if signal change is significant enough to notify.

    Significant changes:
    - Any signal -> Strong Buy/Sell
    - Hold -> Buy/Sell
    - Buy -> Sell (or vice versa)
    """
    prev_type = prev_signal.signal_type
    new_type = new_signal.signal_type

    # Same signal, no notification
    if prev_type == new_type:
        return False

    # Strong signals always notify
    if new_type in (SignalType.STRONG_BUY, SignalType.STRONG_SELL):
        return True

    # Transitioning from Hold to action signal
    if prev_type == SignalType.HOLD and new_type in (
        SignalType.BUY,
        SignalType.SELL,
        SignalType.WEAK_BUY,
        SignalType.WEAK_SELL,
    ):
        return True

    # Direction reversal (bullish to bearish or vice versa)
    bullish = (SignalType.STRONG_BUY, SignalType.BUY, SignalType.WEAK_BUY)
    bearish = (SignalType.STRONG_SELL, SignalType.SELL, SignalType.WEAK_SELL)

    if prev_type in bullish and new_type in bearish:
        return True
    if prev_type in bearish and new_type in bullish:
        return True

    return False


def start_scheduler(timeframes: list = None):
    """
    Start the scheduler with analysis jobs for specified timeframes.

    Args:
        timeframes: List of timeframes to monitor. Default: ["1h", "4h", "1d"]
    """
    if timeframes is None:
        timeframes = ["1h", "4h", "1d"]

    for timeframe in timeframes:
        if timeframe not in TIMEFRAME_INTERVALS:
            print(f"Unknown timeframe: {timeframe}")
            continue

        interval = TIMEFRAME_INTERVALS[timeframe]

        scheduler.add_job(
            run_analysis_job,
            trigger=IntervalTrigger(seconds=interval),
            args=[timeframe],
            id=f"analysis_{timeframe}",
            name=f"Bitcoin Analysis ({timeframe})",
            replace_existing=True,
        )

        print(f"Scheduled {timeframe} analysis every {interval}s")

    scheduler.start()
    print("Scheduler started")


def shutdown_scheduler():
    """Gracefully shutdown the scheduler."""
    if scheduler.running:
        scheduler.shutdown(wait=False)
        print("Scheduler stopped")
