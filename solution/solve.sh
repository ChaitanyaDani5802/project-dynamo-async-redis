#!/bin/bash
cat << 'EOF' > /app/cache.py
import asyncio
import redis.asyncio as aioredis

redis_client = aioredis.from_url("redis://localhost:6379", decode_responses=True)
database = {"user_1": "Initial Value"}

async def fetch_user_profile(user_id: str) -> str:
    cache_key = f"user:{user_id}"
    cached_data = await redis_client.get(cache_key)
    if cached_data is not None:
        return cached_data
    db_record = database.get(user_id, "")
    await redis_client.set(cache_key, db_record)
    return db_record

async def modify_user_profile(user_id: str, new_value: str) -> None:
    await asyncio.sleep(0.05)
    database[user_id] = new_value
    cache_key = f"user:{user_id}"
    await redis_client.delete(cache_key)
EOF