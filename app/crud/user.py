# app/crud/user.py
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from app.models.models import User
from app.schemas.schemas import UserCreate, UserUpdate, UserRole
from app.core.security import get_password_hash

class CRUDUser:
    async def get_by_id(self, db: AsyncSession, user_id: int) -> Optional[User]:
        res = await db.execute(select(User).where(User.id == user_id))
        return res.scalars().first()

    async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        res = await db.execute(select(User).where(User.email == email))
        return res.scalars().first()

    async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
        hashed = get_password_hash(obj_in.password)
        role_value = obj_in.role.value if isinstance(obj_in.role, UserRole) else obj_in.role
        db_obj = User(
            full_name=obj_in.full_name,
            email=obj_in.email,
            phone=obj_in.phone,
            hashed_password=hashed,
            role=role_value,
            is_active=False,  # newly created users must confirm email
            is_superuser=(role_value == "superadmin")
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: User, obj_in: UserUpdate) -> User:
        data = obj_in.dict(exclude_unset=True)
        if "password" in data:
            data["hashed_password"] = get_password_hash(data.pop("password"))
        for k, v in data.items():
            setattr(db_obj, k, v)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, user_id: int) -> None:
        await db.execute(delete(User).where(User.id == user_id))
        await db.commit()

crud_user = CRUDUser()




































































































# from typing import Optional
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.future import select
# from sqlalchemy import update, delete
# from app.models.models import User
# from app.schemas.schemas import UserCreate, UserUpdate
# from app.core.security import get_password_hash

# class CRUDUser:
#     async def get_by_id(self, db: AsyncSession, user_id: int) -> Optional[User]:
#         result = await db.execute(select(User).where(User.id == user_id))
#         return result.scalars().first()

#     async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
#         result = await db.execute(select(User).where(User.email == email))
#         return result.scalars().first()

#     async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
#         hashed_password = get_password_hash(obj_in.password)
#         db_obj = User(
#             email=obj_in.email,
#             full_name=obj_in.full_name,
#             hashed_password=hashed_password,
#             is_active=True,
#             is_superuser=False,
#             role="client"  # default role
#         )
#         db.add(db_obj)
#         await db.commit()
#         await db.refresh(db_obj)
#         return db_obj

#     async def update(self, db: AsyncSession, db_obj: User, obj_in: UserUpdate) -> User:
#         obj_data = db_obj.__dict__
#         update_data = obj_in.dict(exclude_unset=True)
#         if "password" in update_data:
#             update_data["hashed_password"] = get_password_hash(update_data.pop("password"))

#         for field in update_data:
#             setattr(db_obj, field, update_data[field])
#         db.add(db_obj)
#         await db.commit()
#         await db.refresh(db_obj)
#         return db_obj

#     async def delete(self, db: AsyncSession, user_id: int) -> None:
#         await db.execute(delete(User).where(User.id == user_id))
#         await db.commit()

# crud_user = CRUDUser()

# class CRUDUser:
#     async def get_by_id(self, db: AsyncSession, user_id: int) -> Optional[User]:
#         result = await db.execute(select(User).where(User.id == user_id))
#         return result.scalars().first()

#     async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
#         result = await db.execute(select(User).where(User.email == email))
#         return result.scalars().first()

#     async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
#         hashed_password = get_password_hash(obj_in.password)
#         db_obj = User(
#             email=obj_in.email,
#             full_name=obj_in.full_name,
#             hashed_password=hashed_password,
#             is_active=True,
#             is_superuser=False,
#             role="client"
#         )
#         db.add(db_obj)
#         await db.commit()
#         await db.refresh(db_obj)
#         return db_obj

#     async def update(self, db: AsyncSession, db_obj: User, obj_in: UserUpdate) -> User:
#         update_data = obj_in.dict(exclude_unset=True)
#         if "password" in update_data:
#             update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
#         for field in update_data:
#             setattr(db_obj, field, update_data[field])
#         db.add(db_obj)
#         await db.commit()
#         await db.refresh(db_obj)
#         return db_obj

#     async def delete(self, db: AsyncSession, user_id: int) -> None:
#         await db.execute(delete(User).where(User.id == user_id))
#         await db.commit()

# crud_user = CRUDUser()