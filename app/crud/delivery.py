from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from app.models.models import Delivery
from app.schemas.schemas import DeliveryCreate, DeliveryUpdate


class CRUDDelivery:
    async def get(self, db: AsyncSession, delivery_id: int) -> Optional[Delivery]:
        result = await db.execute(select(Delivery).where(Delivery.id == delivery_id))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Delivery]:
        result = await db.execute(select(Delivery).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: DeliveryCreate) -> Delivery:
        db_obj = Delivery(**obj_in.dict())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: Delivery, obj_in: DeliveryUpdate) -> Delivery:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, delivery_id: int) -> None:
        await db.execute(delete(Delivery).where(Delivery.id == delivery_id))
        await db.commit()


crud_delivery = CRUDDelivery()
