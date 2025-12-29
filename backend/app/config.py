from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql+asyncpg://btcbuddy:btcbuddy@localhost:5432/btcbuddy"

    # Binance API
    binance_base_url: str = "https://api.binance.com"

    # Expo Push Notifications
    expo_push_url: str = "https://exp.host/--/api/v2/push/send"

    # App Settings
    app_name: str = "BTCBuddy"
    debug: bool = True

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
