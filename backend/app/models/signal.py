from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.sql import func

from app.database import Base


class SignalHistory(Base):
    """Historical record of generated signals."""

    __tablename__ = "signal_history"

    id = Column(Integer, primary_key=True, index=True)
    timeframe = Column(String, index=True)
    signal_type = Column(String, index=True)
    confidence = Column(Float)
    price = Column(Float)
    summary = Column(String)
    recommendation = Column(String)
    indicators_data = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)


class NotificationLog(Base):
    """Log of sent notifications."""

    __tablename__ = "notification_log"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    signal_id = Column(Integer, index=True, nullable=True)
    timeframe = Column(String)
    signal_type = Column(String)
    status = Column(String)  # "sent", "failed", "skipped"
    error_message = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
