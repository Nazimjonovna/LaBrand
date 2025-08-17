from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import async_session_maker
from app.core.security import get_current_user
from app.models.models import User


async def get_db() -> AsyncSession:
    async with async_session_maker() as session:
        yield session


async def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def get_current_active_superuser(current_user: User = Depends(get_current_active_user)) -> User:
    if not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Insufficient privileges")
    return current_user


async def get_current_active_admin(current_user: User = Depends(get_current_active_user)) -> User:
    if current_user.role not in ("admin", "root_admin"):
        raise HTTPException(status_code=403, detail="Insufficient privileges")
    return current_user


async def get_current_active_brand_manager(current_user: User = Depends(get_current_active_user)) -> User:
    if current_user.role not in ("brand_manager", "admin", "root_admin"):
        raise HTTPException(status_code=403, detail="Insufficient privileges")
    return current_user
