from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from app.models.models import Brand
from app.schemas.schemas import BrandRead as Brand, BrandCreate, BrandUpdate, BranchRead as Branch, BranchCreate, CategoryRead as Category, CategoryCreate, ProductRead as Product, ProductCreate, ProductSizeRead as ProductSize, ProductSizeCreate, OrderRead as Order, OrderCreate, OrderItemRead as OrderItem, OrderItemCreate, DeliveryRead as Delivery, DeliveryCreate


class CRUDBrand:
    async def get(self, db: AsyncSession, brand_id: int) -> Optional[Brand]:
        result = await db.execute(select(Brand).where(Brand.id == brand_id))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Brand]:
        result = await db.execute(select(Brand).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: BrandCreate) -> Brand:
        db_obj = Brand(**obj_in.dict())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: Brand, obj_in: BrandUpdate) -> Brand:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, brand_id: int) -> None:
        await db.execute(delete(Brand).where(Brand.id == brand_id))
        await db.commit()

crud_brand = CRUDBrand()
