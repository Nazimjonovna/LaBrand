import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_register_user():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.post("/api/v1/users/", json={"username": "testuser", "role": "user"})
        assert res.status_code == 200
        assert res.json()["username"] == "testuser"
