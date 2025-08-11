from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from app.models.models import ProductSize
from app.schemas.schemas import ProductSizeCreate, ProductSizeUpdate


class CRUDProductSize:
    async def get(self, db: AsyncSession, product_size_id: int) -> Optional[ProductSize]:
        result = await db.execute(select(ProductSize).where(ProductSize.id == product_size_id))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[ProductSize]:
        result = await db.execute(select(ProductSize).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: ProductSizeCreate) -> ProductSize:
        db_obj = ProductSize(**obj_in.dict())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: ProductSize, obj_in: ProductSizeUpdate) -> ProductSize:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, product_size_id: int) -> None:
        await db.execute(delete(ProductSize).where(ProductSize.id == product_size_id))
        await db.commit()


crud_product_size = CRUDProductSize()
