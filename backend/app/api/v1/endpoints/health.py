from fastapi import APIRouter
from datetime import datetime

router = APIRouter()


@router.get("/")
async def health_check() -> dict:
    """
    Health check endpoint.

    Returns:
        Status and timestamp
    """
    return {
        "status": "healthy",
        "service": "BTCBuddy API",
        "timestamp": datetime.utcnow().isoformat(),
    }
