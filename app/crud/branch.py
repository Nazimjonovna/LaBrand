from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from app.models.models import Branch
from app.schemas.schemas import BranchCreate, BranchUpdate


class CRUDBranch:
    async def get(self, db: AsyncSession, branch_id: int) -> Optional[Branch]:
        result = await db.execute(select(Branch).where(Branch.id == branch_id))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Branch]:
        result = await db.execute(select(Branch).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, obj_in: BranchCreate) -> Branch:
        db_obj = Branch(**obj_in.dict())
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: Branch, obj_in: BranchUpdate) -> Branch:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(self, db: AsyncSession, branch_id: int) -> None:
        await db.execute(delete(Branch).where(Branch.id == branch_id))
        await db.commit()


crud_branch = CRUDBranch()
