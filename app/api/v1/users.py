# app/api/v1/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.schemas import UserRead, UserUpdate
from app.crud.user import CRUDUser
from app.core.database import get_db
from app.core.security import get_current_active_user
from app.core.dependencies import get_current_active_admin

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=List[UserRead])
async def list_users(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_user)):
    users = await CRUDUser.get_all(db)  # make sure crud_user has get_all implemented
    return users


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_user)):
    user = await CRUDUser.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserRead)
async def update_user(user_id: int, payload: UserUpdate, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_user)):
    db_user = await CRUDUser.get_by_id(db, user_id)
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    updated = await CRUDUser.update(db, db_user, payload)
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_user)):
    db_user = await CRUDUser.get_by_id(db, user_id)
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    await CRUDUser.delete(db, user_id)
    return None
