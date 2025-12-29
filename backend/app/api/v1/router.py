from fastapi import APIRouter

from app.api.v1.endpoints import signals, prices, health

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(prices.router, prefix="/prices", tags=["prices"])
api_router.include_router(signals.router, prefix="/signals", tags=["signals"])
