from fastapi import FastAPI, HTTPException
from app.cache import fetch_user_profile, modify_user_profile

app = FastAPI(title="User Profile Service")


@app.get("/")
async def health_check():
    return {"status": "online"}


@app.get("/user/{user_id}")
async def get_user(user_id: str):
    data = await fetch_user_profile(user_id)
    if not data:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, "data": data}


@app.post("/user/{user_id}")
async def update_user(user_id: str, value: str):
    await modify_user_profile(user_id, value)
    return {"status": "success", "user_id": user_id, "updated_value": value}