from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.core.database import get_async_session
from app.models.models import Admin
from app.schemas.schemas import AdminCreate, AdminRead, AdminUpdate
from sqlalchemy import select

router = APIRouter(prefix="/admins", tags=["Admins"])


# === CRUD functions ===

async def get_all_admins(session: AsyncSession) -> List[Admin]:
    result = await session.execute(select(Admin))
    return result.scalars().all()

async def get_admin_by_id(admin_id: int, session: AsyncSession) -> Admin:
    admin = await session.get(Admin, admin_id)
    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")
    return admin

async def create_admin(admin_data: AdminCreate, session: AsyncSession) -> Admin:
    admin = Admin(**admin_data.dict())
    session.add(admin)
    await session.commit()
    await session.refresh(admin)
    return admin

async def update_admin(admin_id: int, admin_data: AdminUpdate, session: AsyncSession) -> Admin:
    admin = await get_admin_by_id(admin_id, session)
    for field, value in admin_data.dict(exclude_unset=True).items():
        setattr(admin, field, value)
    await session.commit()
    await session.refresh(admin)
    return admin

async def delete_admin(admin_id: int, session: AsyncSession):
    admin = await get_admin_by_id(admin_id, session)
    await session.delete(admin)
    await session.commit()


# === ROUTES ===

@router.get("/", response_model=List[AdminRead])
async def read_admins(session: AsyncSession = Depends(get_async_session)):
    return await get_all_admins(session)


@router.get("/{admin_id}", response_model=AdminRead)
async def read_admin(admin_id: int, session: AsyncSession = Depends(get_async_session)):
    return await get_admin_by_id(admin_id, session)


@router.post("/", response_model=AdminRead, status_code=status.HTTP_201_CREATED)
async def create_new_admin(admin: AdminCreate, session: AsyncSession = Depends(get_async_session)):
    return await create_admin(admin, session)


@router.put("/{admin_id}", response_model=AdminRead)
async def update_existing_admin(admin_id: int, admin: AdminUpdate, session: AsyncSession = Depends(get_async_session)):
    return await update_admin(admin_id, admin, session)


@router.delete("/{admin_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_admin(admin_id: int, session: AsyncSession = Depends(get_async_session)):
    await delete_admin(admin_id, session)





















































































































































# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.ext.asyncio import AsyncSession
# from app.core.database import get_async_session, get_db
# from app.models.product import Product, Order
# from app.models.user import User
# from app.schemas.product import ProductCreate, ProductUpdate, ProductOut, OrderOut
# from app.schemas.user import UserOut
# from app.core.dependencies import get_current_user
# from app.utils.permissions import is_admin_user
# from sqlalchemy.future import select

# admin_router = APIRouter(prefix="/admin", tags=["Admin"])

# # --- Admin-only Dependencies ---
# async def get_admin_user(current_user=Depends(get_current_user)):
#     if not await is_admin_user(current_user):
#         raise HTTPException(status_code=403, detail="Admins only")
#     return current_user


# # --- Admin Product Management ---
# @admin_router.post("/products", response_model=ProductOut)
# async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_async_session), _: User = Depends(get_admin_user)):
#     new_product = Product(**product.model_dump())
#     db.add(new_product)
#     await db.commit()
#     await db.refresh(new_product)
#     return new_product


# @admin_router.put("/products/{product_id}", response_model=ProductOut)
# async def update_product(product_id: int, update: ProductUpdate, db: AsyncSession = Depends(get_async_session), _: User = Depends(get_admin_user)):
#     result = await db.execute(select(Product).where(Product.id == product_id))
#     product = result.scalar_one_or_none()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")

#     for key, value in update.model_dump(exclude_unset=True).items():
#         setattr(product, key, value)

#     await db.commit()
#     await db.refresh(product)
#     return product


# @admin_router.delete("/products/{product_id}")
# async def delete_product(product_id: int, db: AsyncSession = Depends(get_async_session), _: User = Depends(get_admin_user)):
#     result = await db.execute(select(Product).where(Product.id == product_id))
#     product = result.scalar_one_or_none()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")

#     await db.delete(product)
#     await db.commit()
#     return {"detail": "Product deleted"}


# # --- Admin Order Management ---
# @admin_router.get("/orders", response_model=list[OrderOut])
# async def get_all_orders(db: AsyncSession = Depends(get_async_session), _: User = Depends(get_admin_user)):
#     result = await db.execute(select(Order).order_by(Order.created_at.desc()))
#     return result.scalars().all()


# # --- Optional: View All Users ---
# @admin_router.get("/users", response_model=list[UserOut])
# async def get_all_users(db: AsyncSession = Depends(get_async_session), _: User = Depends(get_admin_user)):
#     result = await db.execute(select(User))
#     return result.scalars().all()
