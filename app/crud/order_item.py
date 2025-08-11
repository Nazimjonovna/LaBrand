from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from app.models.models import OrderItem
from app.schemas.schemas import OrderItemCreate, OrderItemUpdate


class CRUDOrderItem:
    async def get(self, db: AsyncSession, order_item_id: int) -> Optional[OrderItem]:
        result = await db.execute(select(OrderItem).where(OrderItem.id == order_item_id))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[OrderItem]:
        result = await db.execute(select(OrderItem).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: OrderItemCreate) -> OrderItem:
        db_obj = OrderItem(**obj_in.dict())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: OrderItem, obj_in: OrderItemUpdate) -> OrderItem:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, order_item_id: int) -> None:
        await db.execute(delete(OrderItem).where(OrderItem.id == order_item_id))
        await db.commit()


crud_order_item = CRUDOrderItem()
