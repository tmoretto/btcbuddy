import pandas as pd
import numpy as np
from dataclasses import dataclass
from ta.momentum import RSIIndicator
from ta.trend import MACD, SMAIndicator, EMAIndicator
from ta.volatility import BollingerBands


@dataclass
class IndicatorResult:
    """Container for indicator values with interpretation."""

    name: str
    value: float
    signal: str  # 'bullish', 'bearish', 'neutral'
    strength: float  # 0.0 to 1.0
    explanation: str  # Plain English explanation for non-experts


class TechnicalIndicators:
    """Calculate technical indicators for Bitcoin price data."""

    @staticmethod
    def calculate_rsi(df: pd.DataFrame, period: int = 14) -> IndicatorResult:
        """
        RSI (Relative Strength Index)

        What it measures: Momentum - whether price is moving up or down quickly.

        Interpretation:
        - Above 70: Overbought (price went up too fast, might pull back)
        - Below 30: Oversold (price went down too fast, might bounce)
        - 30-70: Neutral zone
        """
        rsi = RSIIndicator(close=df["close"], window=period)
        current_rsi = rsi.rsi().iloc[-1]

        if pd.isna(current_rsi):
            return IndicatorResult(
                name="RSI",
                value=50.0,
                signal="neutral",
                strength=0.0,
                explanation="Not enough data to calculate RSI.",
            )

        if current_rsi >= 70:
            signal = "bearish"
            strength = min((current_rsi - 70) / 30, 1.0)
            if current_rsi >= 80:
                explanation = f"RSI is very high at {current_rsi:.0f}. Bitcoin looks overbought - a pullback may be coming."
            else:
                explanation = f"RSI is {current_rsi:.0f} (above 70). Bitcoin may be getting overbought."
        elif current_rsi <= 30:
            signal = "bullish"
            strength = min((30 - current_rsi) / 30, 1.0)
            if current_rsi <= 20:
                explanation = f"RSI is very low at {current_rsi:.0f}. Bitcoin looks oversold - a bounce may be coming."
            else:
                explanation = f"RSI is {current_rsi:.0f} (below 30). Bitcoin may be getting oversold."
        else:
            signal = "neutral"
            strength = 0.0
            if current_rsi > 50:
                explanation = f"RSI is {current_rsi:.0f} - slightly bullish momentum, but nothing extreme."
            else:
                explanation = f"RSI is {current_rsi:.0f} - slightly bearish momentum, but nothing extreme."

        return IndicatorResult(
            name="RSI",
            value=round(current_rsi, 1),
            signal=signal,
            strength=round(strength, 2),
            explanation=explanation,
        )

    @staticmethod
    def calculate_macd(
        df: pd.DataFrame, fast: int = 12, slow: int = 26, signal_period: int = 9
    ) -> IndicatorResult:
        """
        MACD (Moving Average Convergence Divergence)

        What it measures: Trend direction and momentum.

        Interpretation:
        - MACD line crosses above signal line: Bullish (upward momentum)
        - MACD line crosses below signal line: Bearish (downward momentum)
        - Histogram shows strength of momentum
        """
        macd = MACD(
            close=df["close"],
            window_slow=slow,
            window_fast=fast,
            window_sign=signal_period,
        )

        macd_line = macd.macd().iloc[-1]
        signal_line = macd.macd_signal().iloc[-1]
        histogram = macd.macd_diff().iloc[-1]

        if pd.isna(histogram):
            return IndicatorResult(
                name="MACD",
                value=0.0,
                signal="neutral",
                strength=0.0,
                explanation="Not enough data to calculate MACD.",
            )

        # Check for recent crossover (more significant)
        prev_macd = macd.macd().iloc[-2]
        prev_signal = macd.macd_signal().iloc[-2]

        bullish_crossover = macd_line > signal_line and prev_macd <= prev_signal
        bearish_crossover = macd_line < signal_line and prev_macd >= prev_signal

        # Normalize strength based on histogram magnitude
        hist_std = macd.macd_diff().std()
        if hist_std > 0:
            strength = min(abs(histogram) / (hist_std * 2), 1.0)
        else:
            strength = 0.5

        if bullish_crossover:
            signal = "bullish"
            strength = min(strength + 0.3, 1.0)
            explanation = "MACD just crossed above its signal line - bullish momentum is building!"
        elif bearish_crossover:
            signal = "bearish"
            strength = min(strength + 0.3, 1.0)
            explanation = "MACD just crossed below its signal line - bearish momentum is building."
        elif histogram > 0:
            signal = "bullish"
            explanation = f"MACD is positive - upward momentum is present."
        else:
            signal = "bearish"
            explanation = f"MACD is negative - downward momentum is present."

        return IndicatorResult(
            name="MACD",
            value=round(histogram, 2),
            signal=signal,
            strength=round(strength, 2),
            explanation=explanation,
        )

    @staticmethod
    def calculate_bollinger_bands(
        df: pd.DataFrame, period: int = 20, std_dev: float = 2.0
    ) -> IndicatorResult:
        """
        Bollinger Bands

        What it measures: Volatility and potential reversal zones.

        Interpretation:
        - Price near upper band: Potentially overextended (overbought)
        - Price near lower band: Potentially oversold
        - Bands squeezing: Low volatility, breakout may be coming
        """
        bb = BollingerBands(close=df["close"], window=period, window_dev=std_dev)

        upper = bb.bollinger_hband().iloc[-1]
        middle = bb.bollinger_mavg().iloc[-1]
        lower = bb.bollinger_lband().iloc[-1]
        current_price = df["close"].iloc[-1]

        if pd.isna(upper) or pd.isna(lower):
            return IndicatorResult(
                name="Bollinger Bands",
                value=0.5,
                signal="neutral",
                strength=0.0,
                explanation="Not enough data to calculate Bollinger Bands.",
            )

        # Calculate position within bands (0 = lower, 0.5 = middle, 1 = upper)
        band_width = upper - lower
        if band_width > 0:
            band_position = (current_price - lower) / band_width
        else:
            band_position = 0.5

        # Detect band squeeze
        band_width_pct = band_width / middle * 100
        avg_width = bb.bollinger_wband().rolling(50).mean().iloc[-1]
        is_squeeze = band_width_pct < avg_width * 0.7 if not pd.isna(avg_width) else False

        squeeze_note = " The bands are squeezing - expect increased volatility soon!" if is_squeeze else ""

        if band_position >= 0.95:
            signal = "bearish"
            strength = min((band_position - 0.8) / 0.2, 1.0)
            explanation = f"Price is touching the upper Bollinger Band - it may be overextended.{squeeze_note}"
        elif band_position <= 0.05:
            signal = "bullish"
            strength = min((0.2 - band_position) / 0.2, 1.0)
            explanation = f"Price is touching the lower Bollinger Band - potential bounce zone.{squeeze_note}"
        elif band_position >= 0.8:
            signal = "bearish"
            strength = 0.3
            explanation = f"Price is near the upper Bollinger Band.{squeeze_note}"
        elif band_position <= 0.2:
            signal = "bullish"
            strength = 0.3
            explanation = f"Price is near the lower Bollinger Band.{squeeze_note}"
        else:
            signal = "neutral"
            strength = 0.0
            explanation = f"Price is within normal Bollinger Band range.{squeeze_note}"

        return IndicatorResult(
            name="Bollinger Bands",
            value=round(band_position, 2),
            signal=signal,
            strength=round(strength, 2),
            explanation=explanation,
        )

    @staticmethod
    def calculate_moving_averages(df: pd.DataFrame) -> IndicatorResult:
        """
        Moving Averages (SMA 20, 50, 200)

        What it measures: Overall trend direction.

        Interpretation:
        - Price above all MAs: Strong uptrend
        - Price below all MAs: Strong downtrend
        - Golden Cross (50 crosses above 200): Bullish long-term signal
        - Death Cross (50 crosses below 200): Bearish long-term signal
        """
        sma_20 = SMAIndicator(close=df["close"], window=20).sma_indicator().iloc[-1]
        sma_50 = SMAIndicator(close=df["close"], window=50).sma_indicator().iloc[-1]

        current_price = df["close"].iloc[-1]

        # Calculate 200 SMA only if we have enough data
        has_200_sma = len(df) >= 200
        sma_200 = None
        if has_200_sma:
            sma_200 = SMAIndicator(close=df["close"], window=200).sma_indicator().iloc[-1]

        if pd.isna(sma_20) or pd.isna(sma_50):
            return IndicatorResult(
                name="Moving Averages",
                value=0.5,
                signal="neutral",
                strength=0.0,
                explanation="Not enough data to calculate moving averages.",
            )

        bullish_count = 0
        total_checks = 2  # Base: 20 and 50 SMA
        points = []

        if current_price > sma_20:
            bullish_count += 1
            points.append("above 20-period MA")
        else:
            points.append("below 20-period MA")

        if current_price > sma_50:
            bullish_count += 1
            points.append("above 50-period MA")
        else:
            points.append("below 50-period MA")

        cross_note = ""
        if sma_200 is not None and not pd.isna(sma_200):
            total_checks += 1
            if current_price > sma_200:
                bullish_count += 1
                points.append("above 200-period MA")
            else:
                points.append("below 200-period MA")

            # Check for golden/death cross
            if sma_50 > sma_200:
                cross_note = " Golden Cross is active (bullish long-term)."
                bullish_count += 0.5
            else:
                cross_note = " Death Cross is active (bearish long-term)."

        strength = bullish_count / total_checks

        if strength >= 0.8:
            signal = "bullish"
            explanation = f"Strong uptrend: Price is {points[0]} and {points[1]}.{cross_note}"
        elif strength >= 0.6:
            signal = "bullish"
            explanation = f"Uptrend: Price is {points[0]} and {points[1]}.{cross_note}"
        elif strength <= 0.2:
            signal = "bearish"
            explanation = f"Strong downtrend: Price is {points[0]} and {points[1]}.{cross_note}"
        elif strength <= 0.4:
            signal = "bearish"
            explanation = f"Downtrend: Price is {points[0]} and {points[1]}.{cross_note}"
        else:
            signal = "neutral"
            explanation = f"Mixed trend: Price is {points[0]} and {points[1]}.{cross_note}"

        return IndicatorResult(
            name="Moving Averages",
            value=round(strength, 2),
            signal=signal,
            strength=round(abs(strength - 0.5) * 2, 2),
            explanation=explanation,
        )


# Singleton instance
indicators = TechnicalIndicators()
