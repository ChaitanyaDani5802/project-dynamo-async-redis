import asyncio
import pytest
from app.cache import fetch_user_profile, modify_user_profile, redis_client


@pytest.mark.asyncio
async def test_concurrent_read_write_consistency():
    await redis_client.flushall()
    target_user = "user_1"

    operations = [
        modify_user_profile(target_user, "Updated Value"),
        fetch_user_profile(target_user),
        fetch_user_profile(target_user),
    ]
    await asyncio.gather(*operations)

    await asyncio.sleep(0.1)

    final_state = await fetch_user_profile(target_user)
    assert final_state == "Updated Value", f"Expected 'Updated Value', got '{final_state}'"