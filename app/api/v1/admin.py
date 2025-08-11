# app/api/v1/admin.py (async versiyasi)
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import UserRead, UserRole
from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.crud.user import crud_user

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/users", response_model=list[UserRead])
async def list_users(
    db: AsyncSession = Depends(get_db), 
    current_user=Depends(get_current_active_user)
):
    if current_user.role not in [UserRole.admin, UserRole.superadmin]:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    users = await crud_user.get_all(db)
    return users

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int, 
    db: AsyncSession = Depends(get_db), 
    current_user=Depends(get_current_active_user)
):
    if current_user.role != UserRole.superadmin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only superadmins can delete users")
    user = await crud_user.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    await crud_user.delete(db, user_id)
    return None
