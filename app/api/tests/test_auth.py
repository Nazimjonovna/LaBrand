import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_login_user():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        await ac.post("/api/v1/users/", json={"username": "authuser", "role": "user"})

