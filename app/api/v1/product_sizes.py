from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import ProductSizeBase as ProductSize, ProductSizeCreate, ProductSizeUpdate
from app.crud.product_size import crud_product_size
from app.core.dependencies import get_db, get_current_active_user, get_current_active_superuser
from app.models.models import User
from fastapi import Response

router = APIRouter(prefix="/product_sizes", tags=["product_sizes"])

@router.get("/", response_model=List[ProductSize])
async def read_product_sizes(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_product_size.get_all(db, skip=skip, limit=limit)

@router.get("/{product_size_id}", response_model=ProductSize)
async def read_product_size(product_size_id: int, db: AsyncSession = Depends(get_db)):
    product_size = await crud_product_size.get(db, product_size_id)
    if not product_size:
        raise HTTPException(status_code=404, detail=f"ProductSize {product_size_id} not found")
    return product_size

@router.post("/", response_model=ProductSize, status_code=status.HTTP_201_CREATED)
async def create_product_size(
    product_size_in: ProductSizeCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    product_size = await crud_product_size.create(db, product_size_in)
    return product_size

@router.put("/{product_size_id}", response_model=ProductSize)
async def update_product_size(
    product_size_id: int,
    product_size_in: ProductSizeUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    product_size = await crud_product_size.get(db, product_size_id)
    if not product_size:
        raise HTTPException(status_code=404, detail=f"ProductSize {product_size_id} not found")
    updated_product_size = await crud_product_size.update(db, product_size, product_size_in)
    return updated_product_size

@router.delete("/{product_size_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_size(
    product_size_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser),
):
    product_size = await crud_product_size.get(db, product_size_id)
    if not product_size:
        raise HTTPException(status_code=404, detail=f"ProductSize {product_size_id} not found")
    await crud_product_size.delete(db, product_size_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
