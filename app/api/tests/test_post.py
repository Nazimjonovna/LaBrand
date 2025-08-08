import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_post():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.post("/api/v1/posts/", json={
            "title": "Hello",
            "body": "World",
            "status": "public",
            "user_id": 1
        })
        assert res.status_code == 200 or res.status_code == 201
