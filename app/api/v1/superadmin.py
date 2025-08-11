# app/api/v1/superadmin.py (async versiyasi)
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import UserRead, UserCreate, UserRole
from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.core.security import get_password_hash
from app.crud.user import crud_user

router = APIRouter(prefix="/superadmin", tags=["Superadmin"])

@router.post("/create-admin", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_admin(
    user_in: UserCreate, 
    db: AsyncSession = Depends(get_db), 
    current_user=Depends(get_current_active_user)
):
    if current_user.role != UserRole.superadmin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only superadmins can create admins")

    existing = await crud_user.get_by_email(db, user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = get_password_hash(user_in.password)
    user_data = user_in.dict()
    user_data.update({
        "hashed_password": hashed_password,
        "role": UserRole.admin,
        "is_active": True,
    })
    new_user = await crud_user.create(db, user_in=user_data)  # CRUD create method ni moslashtiring dict qabul qilishi uchun
    return new_user
