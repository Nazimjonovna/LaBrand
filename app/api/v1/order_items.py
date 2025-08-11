from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import OrderItemBase as OrderItem, OrderItemCreate, OrderItemUpdate
from app.crud.order_item import crud_order_item
from app.core.dependencies import get_db, get_current_active_user
from app.models.models import User
from fastapi import Response

router = APIRouter(prefix="/order_items", tags=["order_items"])

@router.get("/", response_model=List[OrderItem])
async def read_order_items(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_order_item.get_all(db, skip=skip, limit=limit)

@router.get("/{order_item_id}", response_model=OrderItem)
async def read_order_item(order_item_id: int, db: AsyncSession = Depends(get_db)):
    order_item = await crud_order_item.get(db, order_item_id)
    if not order_item:
        raise HTTPException(status_code=404, detail=f"OrderItem {order_item_id} not found")
    return order_item

@router.post("/", response_model=OrderItem, status_code=status.HTTP_201_CREATED)
async def create_order_item(
    order_item_in: OrderItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    order_item = await crud_order_item.create(db, order_item_in)
    return order_item

@router.put("/{order_item_id}", response_model=OrderItem)
async def update_order_item(
    order_item_id: int,
    order_item_in: OrderItemUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    order_item = await crud_order_item.get(db, order_item_id)
    if not order_item:
        raise HTTPException(status_code=404, detail=f"OrderItem {order_item_id} not found")
    updated_order_item = await crud_order_item.update(db, order_item, order_item_in)
    return updated_order_item

@router.delete("/{order_item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order_item(
    order_item_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    order_item = await crud_order_item.get(db, order_item_id)
    if not order_item:
        raise HTTPException(status_code=404, detail=f"OrderItem {order_item_id} not found")
    await crud_order_item.delete(db, order_item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
