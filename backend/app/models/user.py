from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class User(Base):
    """User model for storing user data and device tokens."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    expo_push_token = Column(String, unique=True, index=True, nullable=True)
    platform = Column(String, nullable=True)  # "ios" or "android"
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    preferences = relationship(
        "UserPreferences", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )


class UserPreferences(Base):
    """User preferences for alerts and notifications."""

    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True)

    # Timeframe preferences (which ones to receive alerts for)
    timeframes = Column(JSON, default=["1h", "4h", "1d"])

    # Alert sensitivity
    alert_strong_only = Column(Boolean, default=False)  # Only strong buy/sell
    alert_confidence_threshold = Column(Integer, default=60)  # Minimum confidence %

    # Notification preferences
    push_enabled = Column(Boolean, default=True)
    quiet_hours_start = Column(Integer, nullable=True)  # Hour (0-23)
    quiet_hours_end = Column(Integer, nullable=True)

    user = relationship("User", back_populates="preferences")
