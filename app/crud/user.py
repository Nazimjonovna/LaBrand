from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from sqlalchemy.exc import IntegrityError
from app.models.models import User, UserRole
from app.schemas.schemas import UserCreate, UserUpdate
from app.core.utils import get_password_hash


class CRUDUser:
    async def get_by_id(self, db: AsyncSession, user_id: int) -> Optional[User]:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()

    async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        if not email:
            return None
        result = await db.execute(select(User).where(User.email == email))
        return result.scalars().first()

    async def get_by_phone(self, db: AsyncSession, phone: Optional[str]) -> Optional[User]:
        if not phone:
            return None
        result = await db.execute(select(User).where(User.phone == phone))
        return result.scalars().first()

    async def create(self, db: AsyncSession, obj_in: UserCreate) -> User:
        if await self.get_by_email(db, obj_in.email):
            raise ValueError("email_exists")

        if obj_in.phone and await self.get_by_phone(db, obj_in.phone):
            raise ValueError("phone_exists")

        hashed_password = get_password_hash(obj_in.password)

        # Enum ga to'g'ri aylantirish
        try:
            role_enum = UserRole(obj_in.role.lower()) if isinstance(obj_in.role, str) else obj_in.role
        except ValueError:
            role_enum = UserRole.CLIENT  # default

        db_obj = User(
            full_name=obj_in.full_name,
            email=obj_in.email,
            phone=obj_in.phone,
            hashed_password=hashed_password,
            role=role_enum,  # .value emas, Enum obyektini beramiz
            is_active=False,
            is_superuser=(role_enum in {UserRole.ROOT_ADMIN, UserRole.SUPERADMIN}),
        )

        db.add(db_obj)
        try:
            await db.commit()
            await db.refresh(db_obj)
        except IntegrityError as e:
            await db.rollback()
            err_str = str(e.orig).lower() if hasattr(e, 'orig') else str(e).lower()
            if "email" in err_str:
                raise ValueError("email_exists")
            if "phone" in err_str:
                raise ValueError("phone_exists")
            raise
        return db_obj


    async def update(self, db: AsyncSession, db_obj: User, obj_in: UserUpdate) -> User:
        data = obj_in.dict(exclude_unset=True)
        if "password" in data:
            data["hashed_password"] = get_password_hash(data.pop("password"))

        if "role" in data and data["role"] is not None:
            try:
                data["role"] = UserRole(data["role"])
            except Exception:
                data.pop("role")

        for field, value in data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, user_id: int) -> None:
        await db.execute(delete(User).where(User.id == user_id))
        await db.commit()


crud_user = CRUDUser()
