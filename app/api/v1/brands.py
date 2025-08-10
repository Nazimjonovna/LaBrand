from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import BrandRead as Brand, BrandCreate,BrandUpdate, BranchRead as Branch, BranchCreate, CategoryRead as Category, CategoryCreate, ProductRead as Product, ProductCreate, ProductSizeRead as ProductSize, ProductSizeCreate, OrderRead as Order, OrderCreate, OrderItemRead as OrderItem, OrderItemCreate, DeliveryRead as Delivery, DeliveryCreate
from app.crud.brand import crud_brand
from app.core.dependencies import get_db, get_current_active_superuser

router = APIRouter(prefix="/brands", tags=["brands"])

@router.get("/", response_model=List[Brand])
async def read_brands(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    brands = await crud_brand.get_all(db, skip=skip, limit=limit)
    return brands

@router.get("/{brand_id}", response_model=Brand)
async def read_brand(brand_id: int, db: AsyncSession = Depends(get_db)):
    brand = await crud_brand.get(db, brand_id)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    return brand

@router.post("/", response_model=Brand, status_code=status.HTTP_201_CREATED)
async def create_brand(
    brand_in: BrandCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_active_superuser),
):
    brand = await crud_brand.create(db, brand_in)
    return brand

@router.put("/{brand_id}", response_model=Brand)
async def update_brand(
    brand_id: int,
    brand_in: BrandUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_active_superuser),
):
    brand = await crud_brand.get(db, brand_id)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    updated_brand = await crud_brand.update(db, brand, brand_in)
    return updated_brand

@router.delete("/{brand_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_brand(
    brand_id: int,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_active_superuser),
):
    brand = await crud_brand.get(db, brand_id)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    await crud_brand.delete(db, brand_id)
    return None
