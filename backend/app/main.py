from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api.v1.router import api_router
from app.config import settings
from app.services.price_service import price_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    # Startup
    print("BTCBuddy API starting up...")
    yield
    # Shutdown
    print("BTCBuddy API shutting down...")
    await price_service.close()


app = FastAPI(
    title="BTCBuddy API",
    description="Bitcoin Trading Analysis for Everyone - Get simple, actionable trading signals",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS middleware for mobile app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint with API info."""
    return {
        "name": settings.app_name,
        "description": "Bitcoin Trading Analysis API",
        "docs": "/docs",
        "version": "1.0.0",
    }
