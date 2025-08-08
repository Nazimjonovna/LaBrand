from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_async_session
from schemas.review import ReviewCreate, ReviewOut, ReviewUpdate
from crud import review as crud_review
from utils.auth import get_current_user
from models.user import User
from typing import List

router = APIRouter(prefix="/reviews", tags=["Reviews"])

@router.post("/", response_model=ReviewOut)
async def create_review(
    review_data: ReviewCreate,
    db: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_user)
):
    return await crud_review.create_review(db, current_user.id, review_data)

@router.get("/product/{product_id}", response_model=List[ReviewOut])
async def get_product_reviews(product_id: int, db: AsyncSession = Depends(get_async_session)):
    return await crud_review.get_reviews_by_product(db, product_id)

@router.put("/{review_id}", response_model=ReviewOut)
async def update_review(
    review_id: int,
    review_data: ReviewUpdate,
    db: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_user)
):
    review = await crud_review.update_review(db, review_id, review_data)
    if not review or review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can't update this review.")
    return review

@router.delete("/{review_id}")
async def delete_review(
    review_id: int,
    db: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_user)
):
    review = await crud_review.delete_review(db, review_id)
    if not review or review.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can't delete this review.")
    return {"message": "Review deleted."}
