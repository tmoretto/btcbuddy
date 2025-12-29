import httpx
from typing import List, Optional
from datetime import datetime

from app.config import settings
from app.core.signal_generator import TradingSignal, SignalType


class NotificationService:
    """Service for sending push notifications via Expo Push API."""

    def __init__(self):
        self.push_url = settings.expo_push_url
        self.client: Optional[httpx.AsyncClient] = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self.client is None:
            self.client = httpx.AsyncClient(timeout=30.0)
        return self.client

    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None

    async def send_signal_notification(
        self,
        push_tokens: List[str],
        signal: TradingSignal,
    ) -> dict:
        """
        Send push notification for trading signal.

        Args:
            push_tokens: List of Expo push tokens
            signal: Trading signal to notify about

        Returns:
            Response from Expo Push API
        """
        # Skip HOLD signals
        if signal.signal_type == SignalType.HOLD:
            return {"skipped": True, "reason": "HOLD signal"}

        if not push_tokens:
            return {"skipped": True, "reason": "No tokens"}

        # Build notification content
        title = self._get_notification_title(signal)
        body = self._get_notification_body(signal)

        # Build messages for each token
        messages = []
        for token in push_tokens:
            if not token.startswith("ExponentPushToken"):
                continue

            messages.append({
                "to": token,
                "title": title,
                "body": body,
                "data": {
                    "signal_type": signal.signal_type.value,
                    "timeframe": signal.timeframe,
                    "confidence": signal.confidence,
                    "price": signal.price,
                },
                "sound": "default",
                "priority": "high",
                "channelId": "signals",
            })

        if not messages:
            return {"skipped": True, "reason": "No valid tokens"}

        # Send to Expo Push API
        client = await self._get_client()
        response = await client.post(
            self.push_url,
            json=messages,
            headers={"Content-Type": "application/json"},
        )

        return {
            "sent": True,
            "count": len(messages),
            "status_code": response.status_code,
            "response": response.json() if response.status_code == 200 else None,
        }

    def _get_notification_title(self, signal: TradingSignal) -> str:
        """Generate notification title with emoji."""
        emojis = {
            SignalType.STRONG_BUY: "🚀",
            SignalType.BUY: "📈",
            SignalType.WEAK_BUY: "↗️",
            SignalType.WEAK_SELL: "↘️",
            SignalType.SELL: "📉",
            SignalType.STRONG_SELL: "⚠️",
            SignalType.HOLD: "⏸️",
        }
        emoji = emojis.get(signal.signal_type, "📊")

        signal_text = signal.signal_type.value.replace("_", " ").title()
        return f"{emoji} BTC {signal_text} ({signal.timeframe})"

    def _get_notification_body(self, signal: TradingSignal) -> str:
        """Generate notification body."""
        confidence_pct = round(signal.confidence * 100)
        price_formatted = f"${signal.price:,.2f}"

        return f"Bitcoin at {price_formatted}. Confidence: {confidence_pct}%. Tap to see details."


# Singleton instance
notification_service = NotificationService()
