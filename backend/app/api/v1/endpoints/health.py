"""
Health check endpoints
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.redis import get_redis, RedisClient
from app.core.config import settings
import time

router = APIRouter()


@router.get("/")
async def health_check():
    """Basic health check"""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
        "timestamp": time.time()
    }


@router.get("/db")
async def health_check_db(db: AsyncSession = Depends(get_db)):
    """Database health check"""
    try:
        # Execute a simple query
        await db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "database_name": settings.database_name,
            "timestamp": time.time()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e),
            "timestamp": time.time()
        }


@router.get("/redis")
async def health_check_redis(redis: RedisClient = Depends(get_redis)):
    """Redis health check"""
    try:
        # Test Redis connection
        await redis.set("health_check", "ok", expire=10)
        value = await redis.get("health_check")

        return {
            "status": "healthy",
            "redis": "connected",
            "test_result": value,
            "timestamp": time.time()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "redis": "disconnected",
            "error": str(e),
            "timestamp": time.time()
        }


@router.get("/full")
async def health_check_full(
    db: AsyncSession = Depends(get_db),
    redis: RedisClient = Depends(get_redis)
):
    """Full system health check"""
    status = {
        "status": "healthy",
        "app_name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
        "components": {},
        "timestamp": time.time()
    }

    # Check database
    try:
        await db.execute("SELECT 1")
        status["components"]["database"] = {
            "status": "connected",
            "name": settings.database_name
        }
    except Exception as e:
        status["status"] = "unhealthy"
        status["components"]["database"] = {
            "status": "disconnected",
            "error": str(e)
        }

    # Check Redis
    try:
        await redis.set("health_check", "ok", expire=10)
        await redis.get("health_check")
        status["components"]["redis"] = {
            "status": "connected"
        }
    except Exception as e:
        status["status"] = "unhealthy"
        status["components"]["redis"] = {
            "status": "disconnected",
            "error": str(e)
        }

    return status
