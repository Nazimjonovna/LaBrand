# app/api/v1/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import UserRead, UserUpdate, UserCreate
from app.crud.user import crud_user
from app.core.database import get_db
from app.core.dependencies import get_current_active_admin, get_current_active_superuser

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=List[UserRead])
async def list_users(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_admin)):
    # use ORM select in real code; here crud can have list method
    result = await db.execute("SELECT * FROM users")
    rows = result.fetchall()
    # map rows -> ORM objects if needed; simpler: use crud in production
    users = []
    for r in rows:
        # r is asyncpg record; better to use ORM select(User)
        users.append(r)
    return users

@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_admin)):
    user = await crud_user.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

@router.put("/{user_id}", response_model=UserRead)
async def update_user(user_id: int, payload: UserUpdate, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_admin)):
    user = await crud_user.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    updated = await crud_user.update(db, user, payload)
    return updated

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_active_superuser)):
    user = await crud_user.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    await crud_user.delete(db, user_id)
    return None



























# async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
#     hashed_password = get_password_hash(obj_in.password)
#     db_obj = User(
#         email=obj_in.email,
#         full_name=obj_in.full_name,
#         hashed_password=hashed_password,
#         is_active=False,  # dastlab nofaol
#         is_superuser=False,
#         role="client"
#     )
#     db.add(db_obj)
#     await db.commit()
#     await db.refresh(db_obj)
#     return db_obj

# @router.get("/me", response_model=User)
# async def read_own_profile(current_user=Depends(get_current_active_user)):
#     return current_user

# @router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
# async def create_user(
#     user_in: UserCreate,
#     db: AsyncSession = Depends(get_db),
#     # current_user=Depends(get_current_active_superuser),  # faqat admin yaratishi mumkin
# ):
#     existing_user = await crud_user.get_by_email(db, user_in.email)
#     if existing_user:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Email allaqachon ro'yxatdan o'tgan",
#         )
#     user = await crud_user.create(db, user_in)
#     return user

# @router.get("/me", response_model=User)
# async def read_own_profile(current_user=Depends(get_current_active_user)):
#     return current_user

# @router.get("/{user_id}", response_model=User)
# async def read_user(
#     user_id: int,
#     db: AsyncSession = Depends(get_db),
#     current_user=Depends(get_current_active_superuser),
# ):
#     user = await crud_user.get_by_id(db, user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
#     return user

# @router.put("/{user_id}", response_model=User)
# async def update_user(
#     user_id: int,
#     user_in: UserUpdate,
#     db: AsyncSession = Depends(get_db),
#     current_user=Depends(get_current_active_superuser),
# ):
#     user = await crud_user.get_by_id(db, user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
#     updated_user = await crud_user.update(db, user, user_in)
#     return updated_user

# @router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
# async def delete_user(
#     user_id: int,
#     db: AsyncSession = Depends(get_db),
#     current_user=Depends(get_current_active_superuser),
# ):
#     user = await crud_user.get_by_id(db, user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
#     await crud_user.delete(db, user_id)
#     return None
