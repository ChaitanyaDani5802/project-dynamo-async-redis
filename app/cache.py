import redis.asyncio as aioredis
from app.database import read_from_db, write_to_db

# Initialize async Redis client connection
redis_client = aioredis.from_url("redis://localhost:6379", decode_responses=True)


async def fetch_user_profile(user_id: str) -> str:
    """Fetch user profile from Redis cache first; fall back to database on cache miss."""
    cache_key = f"user:{user_id}"
    cached_data = await redis_client.get(cache_key)

    if cached_data is not None:
        return cached_data

    # Read from database on cache miss
    db_record = await read_from_db(user_id)
    if db_record:
        await redis_client.set(cache_key, db_record)
    return db_record


async def modify_user_profile(user_id: str, new_value: str) -> None:
    """Update user profile in database and invalidate cache after commit."""
    # Step 1: Write updated record to database
    await write_to_db(user_id, new_value)

    # Step 2: Invalidate cache key after database write completes
    cache_key = f"user:{user_id}"
    await redis_client.delete(cache_key)