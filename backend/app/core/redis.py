"""
Redis client configuration and utilities
"""
import json
from typing import Any, Optional
from redis import asyncio as aioredis
from app.core.config import settings


class RedisClient:
    """Async Redis client wrapper"""

    def __init__(self):
        self.redis: Optional[aioredis.Redis] = None

    async def connect(self):
        """Connect to Redis"""
        self.redis = await aioredis.from_url(
            settings.redis_url,
            encoding="utf-8",
            decode_responses=True,
            max_connections=settings.redis_pool_size,
        )

    async def close(self):
        """Close Redis connection"""
        if self.redis:
            await self.redis.close()

    async def get(self, key: str) -> Optional[str]:
        """Get value by key"""
        if not self.redis:
            return None
        return await self.redis.get(key)

    async def set(
        self,
        key: str,
        value: Any,
        expire: Optional[int] = None
    ) -> bool:
        """
        Set key-value pair

        Args:
            key: Cache key
            value: Value to cache (will be JSON serialized if not string)
            expire: Expiration time in seconds
        """
        if not self.redis:
            return False

        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False)

        if expire:
            return await self.redis.setex(key, expire, value)
        return await self.redis.set(key, value)

    async def delete(self, key: str) -> bool:
        """Delete key"""
        if not self.redis:
            return False
        return await self.redis.delete(key) > 0

    async def exists(self, key: str) -> bool:
        """Check if key exists"""
        if not self.redis:
            return False
        return await self.redis.exists(key) > 0

    async def get_json(self, key: str) -> Optional[Any]:
        """Get and deserialize JSON value"""
        value = await self.get(key)
        if value:
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return value
        return None

    async def set_json(
        self,
        key: str,
        value: Any,
        expire: Optional[int] = None
    ) -> bool:
        """Serialize and cache JSON value"""
        json_value = json.dumps(value, ensure_ascii=False)
        return await self.set(key, json_value, expire)

    async def incr(self, key: str) -> int:
        """Increment key value"""
        if not self.redis:
            return 0
        return await self.redis.incr(key)

    async def expire(self, key: str, seconds: int) -> bool:
        """Set key expiration"""
        if not self.redis:
            return False
        return await self.redis.expire(key, seconds)


# Global Redis client instance
redis_client = RedisClient()


async def get_redis() -> RedisClient:
    """
    Dependency for getting Redis client

    Usage:
        @app.get("/cache")
        async def get_cache(redis: RedisClient = Depends(get_redis)):
            ...
    """
    return redis_client
