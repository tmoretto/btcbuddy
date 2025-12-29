from dataclasses import dataclass, field
from typing import Dict, List
from enum import Enum
from datetime import datetime
import pandas as pd

from app.core.indicators import TechnicalIndicators, IndicatorResult


class SignalType(str, Enum):
    STRONG_BUY = "strong_buy"
    BUY = "buy"
    WEAK_BUY = "weak_buy"
    HOLD = "hold"
    WEAK_SELL = "weak_sell"
    SELL = "sell"
    STRONG_SELL = "strong_sell"


@dataclass
class TradingSignal:
    """Complete trading signal with all analysis data."""

    signal_type: SignalType
    confidence: float  # 0.0 to 1.0
    price: float
    timeframe: str
    indicators: Dict[str, dict]  # Serializable indicator data
    summary: str  # Plain English summary
    recommendation: str  # Action recommendation
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> dict:
        return {
            "signal_type": self.signal_type.value,
            "confidence": self.confidence,
            "price": self.price,
            "timeframe": self.timeframe,
            "indicators": self.indicators,
            "summary": self.summary,
            "recommendation": self.recommendation,
            "timestamp": self.timestamp,
        }


class SignalGenerator:
    """
    Generate trading signals by combining multiple technical indicators.

    Algorithm:
    1. Calculate all indicators (RSI, MACD, Bollinger Bands, Moving Averages)
    2. Weight each indicator's signal
    3. Combine weighted signals into composite score (-1 to +1)
    4. Apply noise filtering (require multiple confirmations)
    5. Generate final signal with confidence score
    """

    # Indicator weights (sum to 1.0)
    WEIGHTS = {
        "rsi": 0.25,
        "macd": 0.30,
        "bollinger": 0.20,
        "moving_averages": 0.25,
    }

    TIMEFRAME_DESCRIPTIONS = {
        "1m": "1-minute",
        "5m": "5-minute",
        "15m": "15-minute",
        "1h": "hourly",
        "4h": "4-hour",
        "1d": "daily",
        "1w": "weekly",
        "1M": "monthly",
    }

    TIMEFRAME_CONTEXTS = {
        "1m": "very short-term scalping (minutes)",
        "5m": "short-term trading (minutes to an hour)",
        "15m": "short-term trading (hours)",
        "1h": "intraday trading",
        "4h": "swing trading (days)",
        "1d": "swing trading (days to weeks)",
        "1w": "position trading (weeks to months)",
        "1M": "long-term investing (months)",
    }

    def __init__(self):
        self.indicators = TechnicalIndicators()

    def generate_signal(self, df: pd.DataFrame, timeframe: str) -> TradingSignal:
        """
        Generate a trading signal from price data.

        Args:
            df: DataFrame with OHLCV data
            timeframe: Timeframe string (1m, 5m, 15m, 1h, 4h, 1d, 1w, 1M)

        Returns:
            TradingSignal with full analysis
        """
        # Calculate all indicators
        indicator_results = {
            "rsi": self.indicators.calculate_rsi(df),
            "macd": self.indicators.calculate_macd(df),
            "bollinger": self.indicators.calculate_bollinger_bands(df),
            "moving_averages": self.indicators.calculate_moving_averages(df),
        }

        # Calculate composite score
        composite_score = self._calculate_composite_score(indicator_results)

        # Count confirmations
        bullish_count = sum(
            1 for r in indicator_results.values() if r.signal == "bullish"
        )
        bearish_count = sum(
            1 for r in indicator_results.values() if r.signal == "bearish"
        )

        # Determine signal type with noise filtering
        signal_type = self._determine_signal_type(
            composite_score, bullish_count, bearish_count
        )

        # Calculate confidence
        confidence = self._calculate_confidence(
            indicator_results, bullish_count, bearish_count
        )

        # Generate user-friendly explanations
        summary = self._generate_summary(indicator_results, signal_type, timeframe)
        recommendation = self._generate_recommendation(signal_type, timeframe)

        # Convert indicator results to serializable format
        indicators_dict = {
            name: {
                "name": result.name,
                "value": result.value,
                "signal": result.signal,
                "strength": result.strength,
                "explanation": result.explanation,
            }
            for name, result in indicator_results.items()
        }

        return TradingSignal(
            signal_type=signal_type,
            confidence=round(confidence, 2),
            price=round(df["close"].iloc[-1], 2),
            timeframe=timeframe,
            indicators=indicators_dict,
            summary=summary,
            recommendation=recommendation,
        )

    def _calculate_composite_score(
        self, results: Dict[str, IndicatorResult]
    ) -> float:
        """
        Calculate weighted composite score.
        Returns value from -1 (strong sell) to +1 (strong buy).
        """
        score = 0.0

        for indicator_name, result in results.items():
            weight = self.WEIGHTS.get(indicator_name, 0.25)

            if result.signal == "bullish":
                score += weight * (0.5 + result.strength * 0.5)
            elif result.signal == "bearish":
                score -= weight * (0.5 + result.strength * 0.5)

        return score

    def _determine_signal_type(
        self, score: float, bullish: int, bearish: int
    ) -> SignalType:
        """
        Determine signal type with noise filtering.
        Requires multiple confirmations for strong signals.
        """
        # Strong signals require 3+ indicators agreeing
        if bullish >= 3 and score > 0.4:
            return SignalType.STRONG_BUY
        elif bullish >= 2 and score > 0.25:
            return SignalType.BUY
        elif bullish >= 2 and score > 0.1:
            return SignalType.WEAK_BUY
        elif bearish >= 3 and score < -0.4:
            return SignalType.STRONG_SELL
        elif bearish >= 2 and score < -0.25:
            return SignalType.SELL
        elif bearish >= 2 and score < -0.1:
            return SignalType.WEAK_SELL
        else:
            return SignalType.HOLD

    def _calculate_confidence(
        self,
        results: Dict[str, IndicatorResult],
        bullish: int,
        bearish: int,
    ) -> float:
        """
        Calculate confidence score based on indicator agreement.
        Higher confidence when indicators align.
        """
        total_indicators = 4  # RSI, MACD, BB, MA
        max_agreeing = max(bullish, bearish)

        # Consensus ratio (how many indicators agree)
        consensus = max_agreeing / total_indicators

        # Average strength of agreeing indicators
        agreeing_signal = "bullish" if bullish > bearish else "bearish"
        strengths = [
            r.strength for r in results.values() if r.signal == agreeing_signal
        ]
        avg_strength = sum(strengths) / len(strengths) if strengths else 0

        # Combine consensus (60%) and strength (40%)
        confidence = (consensus * 0.6) + (avg_strength * 0.4)

        return min(confidence, 1.0)

    def _generate_summary(
        self,
        results: Dict[str, IndicatorResult],
        signal_type: SignalType,
        timeframe: str,
    ) -> str:
        """Generate plain English summary for non-experts."""
        tf_desc = self.TIMEFRAME_DESCRIPTIONS.get(timeframe, timeframe)

        signal_intros = {
            SignalType.STRONG_BUY: f"Strong buying opportunity detected on the {tf_desc} chart!",
            SignalType.BUY: f"Conditions look favorable for buying on the {tf_desc} chart.",
            SignalType.WEAK_BUY: f"Slight bullish bias on the {tf_desc} chart, but not conclusive.",
            SignalType.HOLD: f"Mixed signals on the {tf_desc} chart - no clear direction.",
            SignalType.WEAK_SELL: f"Slight bearish bias on the {tf_desc} chart, but not conclusive.",
            SignalType.SELL: f"Conditions suggest caution on the {tf_desc} chart.",
            SignalType.STRONG_SELL: f"Strong warning signals on the {tf_desc} chart.",
        }

        summary = signal_intros[signal_type] + "\n\nKey findings:\n"

        # Add top 3 most relevant indicator explanations
        relevant = [
            r for r in results.values() if r.signal != "neutral" or r.strength > 0.3
        ]
        # Sort by strength
        relevant.sort(key=lambda x: x.strength, reverse=True)

        for result in relevant[:3]:
            summary += f"- {result.explanation}\n"

        return summary.strip()

    def _generate_recommendation(
        self, signal_type: SignalType, timeframe: str
    ) -> str:
        """Generate actionable recommendation based on signal and timeframe."""
        context = self.TIMEFRAME_CONTEXTS.get(timeframe, "trading")

        recommendations = {
            SignalType.STRONG_BUY: f"Strong buy signal for {context}. Multiple indicators suggest this could be a good entry point.",
            SignalType.BUY: f"Buy signal for {context}. Conditions favor upward movement - consider entering a position if it fits your strategy.",
            SignalType.WEAK_BUY: f"Slight bullish lean for {context}. Watch for confirmation before acting - not a strong signal yet.",
            SignalType.HOLD: f"No clear signal for {context}. Consider waiting for a better setup with more indicator agreement.",
            SignalType.WEAK_SELL: f"Slight bearish lean for {context}. Be cautious with new long positions.",
            SignalType.SELL: f"Sell signal for {context}. Consider reducing exposure or taking profits if you're in a position.",
            SignalType.STRONG_SELL: f"Strong sell signal for {context}. Exercise caution - multiple indicators suggest downside risk.",
        }

        return recommendations[signal_type]


# Singleton instance
signal_generator = SignalGenerator()
