"""
Clinical Guardian - Clinical Decision Support System (CDSS)
Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.core.config import settings
from app.core.database import mongodb
from app.api.routes import api_router
from app.monitoring.event_engine import event_monitor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle management"""
    logger.info("🏥 Starting Clinical Guardian CDSS...")
    # Connect to MongoDB Cloud
    await mongodb.connect()
    # Start event-driven monitoring
    await event_monitor.start()
    logger.info("🚀 Clinical Guardian CDSS is ready!")
    yield
    # Shutdown
    await event_monitor.stop()
    await mongodb.disconnect()
    logger.info("🛑 Clinical Guardian CDSS shut down.")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Clinical Decision Support System - Real-time patient monitoring, "
                "clinical alerts, drug interaction checks, sepsis detection, and workflow optimization.",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL,
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://localhost:3003",
        "http://localhost:3004",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check
@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


# Include all API routes
app.include_router(api_router, prefix="/api/v1")
