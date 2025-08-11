from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.schemas import BranchRead as Branch, BranchCreate, BranchUpdate
from app.crud.branch import crud_branch
from app.core.dependencies import get_db, get_current_active_superuser, get_current_active_user
from app.models.models import User  # for typing
from fastapi import Response

router = APIRouter(prefix="/branches", tags=["branches"])

@router.get("/", response_model=List[Branch])
async def read_branches(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    return await crud_branch.get_all(db, skip=skip, limit=limit)

@router.get("/{branch_id}", response_model=Branch)
async def read_branch(branch_id: int, db: AsyncSession = Depends(get_db)):
    branch = await crud_branch.get(db, branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail=f"Branch {branch_id} not found")
    return branch

@router.post("/", response_model=Branch, status_code=status.HTTP_201_CREATED)
async def create_branch(
    branch_in: BranchCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    branch = await crud_branch.create(db, branch_in)
    return branch

@router.put("/{branch_id}", response_model=Branch)
async def update_branch(
    branch_id: int,
    branch_in: BranchUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    branch = await crud_branch.get(db, branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail=f"Branch {branch_id} not found")
    updated_branch = await crud_branch.update(db, branch, branch_in)
    return updated_branch

@router.delete("/{branch_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_branch(
    branch_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser),
):
    branch = await crud_branch.get(db, branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail=f"Branch {branch_id} not found")
    await crud_branch.delete(db, branch_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
