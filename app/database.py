import asyncio

# In-memory mock database state
MOCK_DATABASE = {
    "user_1": "Initial Value",
    "user_2": "Secondary User Data"
}


async def read_from_db(user_id: str) -> str:
    """Simulates reading a user record from the database."""
    await asyncio.sleep(0.02)  # Simulate I/O latency
    return MOCK_DATABASE.get(user_id, "")


async def write_to_db(user_id: str, new_value: str) -> None:
    """Simulates updating a user record in the database."""
    await asyncio.sleep(0.05)  # Simulate slow write transaction
    MOCK_DATABASE[user_id] = new_value