from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.product_review import ProductReview
from schemas.review import ReviewCreate, ReviewUpdate

async def create_review(db: AsyncSession, user_id: int, review_data: ReviewCreate):
    review = ProductReview(
        user_id=user_id,
        product_id=review_data.product_id,
        rating=review_data.rating,
        comment=review_data.comment
    )
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review

async def get_reviews_by_product(db: AsyncSession, product_id: int):
    result = await db.execute(select(ProductReview).where(ProductReview.product_id == product_id))
    return result.scalars().all()

async def update_review(db: AsyncSession, review_id: int, review_data: ReviewUpdate):
    result = await db.execute(select(ProductReview).where(ProductReview.id == review_id))
    review = result.scalar_one_or_none()
    if review:
        review.rating = review_data.rating
        review.comment = review_data.comment
        await db.commit()
        await db.refresh(review)
    return review

async def delete_review(db: AsyncSession, review_id: int):
    result = await db.execute(select(ProductReview).where(ProductReview.id == review_id))
    review = result.scalar_one_or_none()
    if review:
        await db.delete(review)
        await db.commit()
    return review
