from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import CategoryRead as Category, CategoryCreate, CategoryUpdate
from app.crud.category import crud_category
from app.core.dependencies import get_db, get_current_active_superuser
from app.models.models import User
from fastapi import Response

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=List[Category])
async def read_categories(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await crud_category.get_all(db, skip=skip, limit=limit)

@router.get("/{category_id}", response_model=Category)
async def read_category(category_id: int, db: AsyncSession = Depends(get_db)):
    category = await crud_category.get(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    return category

@router.post("/", response_model=Category, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_in: CategoryCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser),
):
    category = await crud_category.create(db, category_in)
    return category

@router.put("/{category_id}", response_model=Category)
async def update_category(
    category_id: int,
    category_in: CategoryUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser),
):
    category = await crud_category.get(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    updated_category = await crud_category.update(db, category, category_in)
    return updated_category

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser),
):
    category = await crud_category.get(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    await crud_category.delete(db, category_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
