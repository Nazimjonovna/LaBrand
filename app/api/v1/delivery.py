from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import DeliveryBase as Delivery, DeliveryCreate, DeliveryUpdate
from app.crud.delivery import crud_delivery
from app.core.dependencies import get_db, get_current_active_user
from app.models.models import User
from fastapi import Response

router = APIRouter(prefix="/delivery", tags=["delivery"])

@router.get("/", response_model=List[Delivery])
async def read_deliveries(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_delivery.get_all(db, skip=skip, limit=limit)

@router.get("/{delivery_id}", response_model=Delivery)
async def read_delivery(delivery_id: int, db: AsyncSession = Depends(get_db)):
    delivery = await crud_delivery.get(db, delivery_id)
    if not delivery:
        raise HTTPException(status_code=404, detail=f"Delivery {delivery_id} not found")
    return delivery

@router.post("/", response_model=Delivery, status_code=status.HTTP_201_CREATED)
async def create_delivery(
    delivery_in: DeliveryCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    delivery = await crud_delivery.create(db, delivery_in)
    return delivery

@router.put("/{delivery_id}", response_model=Delivery)
async def update_delivery(
    delivery_id: int,
    delivery_in: DeliveryUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    delivery = await crud_delivery.get(db, delivery_id)
    if not delivery:
        raise HTTPException(status_code=404, detail=f"Delivery {delivery_id} not found")
    updated_delivery = await crud_delivery.update(db, delivery, delivery_in)
    return updated_delivery

@router.delete("/{delivery_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_delivery(
    delivery_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    delivery = await crud_delivery.get(db, delivery_id)
    if not delivery:
        raise HTTPException(status_code=404, detail=f"Delivery {delivery_id} not found")
    await crud_delivery.delete(db, delivery_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
