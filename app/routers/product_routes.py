# 📦 products_router.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete, and_, asc, desc
from sqlalchemy.orm import selectinload
from typing import List

from app.core.database import get_async_session, get_db
from app.core.dependencies import get_current_user, get_current_admin_user
from app.models.models import Product, CartItem, Order, OrderItem, ProductImage
from app.models.models import User, Wishlist
from app.schemas.schemas import (
    ProductOut, CartIn, OrderOut, CartItemCreate, CartItemOut,
    WishlistCreate, WishlistOut, OrderCreate, ProductFilterParams,
    ProductImageCreate, ProductImageRead
)

router = APIRouter(prefix="/products", tags=["Products"])

# -------------------- PRODUCTS --------------------
@router.get("/", response_model=list[ProductOut])
async def get_products(
    name: str = Query(None),
    min_price: float = Query(None),
    max_price: float = Query(None),
    in_stock: bool = Query(None),
    limit: int = Query(10, gt=0),
    offset: int = Query(0, ge=0),
    session: AsyncSession = Depends(get_async_session)
):
    query = select(Product)
    if name:
        query = query.where(Product.name.ilike(f"%{name}%"))
    if min_price:
        query = query.where(Product.price >= min_price)
    if max_price:
        query = query.where(Product.price <= max_price)
    if in_stock is not None:
        query = query.where(Product.in_stock == in_stock)
    query = query.limit(limit).offset(offset)
    result = await session.execute(query)
    return result.scalars().all()

# -------------------- CART --------------------
@router.post("/cart", response_model=CartItemOut)
async def add_to_cart(cart: CartItemCreate, session: AsyncSession = Depends(get_async_session), user=Depends(get_current_user)):
    new_cart = CartItem(user_id=user.id, product_id=cart.product_id, quantity=cart.quantity)
    session.add(new_cart)
    await session.commit()
    await session.refresh(new_cart)
    return new_cart

@router.get("/cart", response_model=List[CartItemOut])
async def get_user_cart(session: AsyncSession = Depends(get_async_session), user=Depends(get_current_user)):
    query = select(CartItem).filter(CartItem.user_id == user.id)
    result = await session.execute(query)
    return result.scalars().all()

@router.delete("/cart/{cart_id}")
async def remove_from_cart(cart_id: int, session: AsyncSession = Depends(get_async_session), user=Depends(get_current_user)):
    cart_item = await session.get(CartItem, cart_id)
    if not cart_item or cart_item.user_id != user.id:
        raise HTTPException(status_code=404, detail="Item not found")
    await session.delete(cart_item)
    await session.commit()
    return {"message": "Item removed from cart"}

# -------------------- ORDERS --------------------
@router.post("/orders", response_model=OrderOut)
async def create_order(order: OrderCreate, session: AsyncSession = Depends(get_async_session), user=Depends(get_current_user)):
    new_order = Order(user_id=user.id, total_price=0)  # Calculate from cart if needed
    session.add(new_order)
    await session.commit()
    await session.refresh(new_order)
    return new_order

@router.get("/orders", response_model=List[OrderOut])
async def list_orders(session: AsyncSession = Depends(get_async_session), user=Depends(get_current_user)):
    result = await session.execute(select(Order).filter(Order.user_id == user.id))
    return result.scalars().all()

@router.get("/admin/orders", response_model=List[OrderOut])
async def list_all_orders(session: AsyncSession = Depends(get_async_session), user=Depends(get_current_admin_user)):
    result = await session.execute(select(Order))
    return result.scalars().all()

# -------------------- WISHLIST --------------------
@router.post("/wishlist", response_model=WishlistOut)
async def add_to_wishlist(wishlist: WishlistCreate, session: AsyncSession = Depends(get_async_session), user: User = Depends(get_current_user)):
    result = await session.execute(select(Wishlist).where(Wishlist.user_id == user.id, Wishlist.product_id == wishlist.product_id))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    product = await session.get(Product, wishlist.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Mahsulot topilmadi")

    new_item = Wishlist(user_id=user.id, product_id=wishlist.product_id)
    session.add(new_item)
    await session.commit()
    await session.refresh(new_item)
    return new_item

@router.delete("/wishlist/{product_id}")
async def delete_from_wishlist(product_id: int, session: AsyncSession = Depends(get_async_session), user: User = Depends(get_current_user)):
    result = await session.execute(select(Wishlist).where(Wishlist.user_id == user.id, Wishlist.product_id == product_id))
    wishlist_item = result.scalar_one_or_none()
    if not wishlist_item:
        raise HTTPException(status_code=404, detail="Wishlist elementi topilmadi")
    await session.delete(wishlist_item)
    await session.commit()
    return {"detail": "Wishlistdan o‘chirildi"}

@router.get("/wishlist", response_model=List[WishlistOut])
async def get_user_wishlist(session: AsyncSession = Depends(get_async_session), user: User = Depends(get_current_user)):
    result = await session.execute(select(Wishlist).options(selectinload(Wishlist.product)).where(Wishlist.user_id == user.id))
    return result.scalars().all()

# -------------------- FILTER --------------------
@router.post("/filter", response_model=List[ProductOut])
async def filter_products(filters: ProductFilterParams, db: AsyncSession = Depends(get_db)):
    query = select(Product)
    conditions = []

    if filters.min_price is not None:
        conditions.append(Product.price >= filters.min_price)
    if filters.max_price is not None:
        conditions.append(Product.price <= filters.max_price)
    if filters.min_rating is not None:
        conditions.append(Product.rating >= filters.min_rating)
    if filters.category_id is not None:
        conditions.append(Product.category_id == filters.category_id)
    if filters.brand_id is not None:
        conditions.append(Product.brand_id == filters.brand_id)

    if conditions:
        query = query.where(and_(*conditions))

    if filters.sort_by == 'price_asc':
        query = query.order_by(asc(Product.price))
    elif filters.sort_by == 'price_desc':
        query = query.order_by(desc(Product.price))
    elif filters.sort_by == 'rating_desc':
        query = query.order_by(desc(Product.rating))
    else:
        query = query.order_by(desc(Product.created_at))

    offset = (filters.page - 1) * filters.per_page
    query = query.offset(offset).limit(filters.per_page)

    result = await db.execute(query)
    return result.scalars().all()

# -------------------- PRODUCT IMAGES --------------------
@router.post("/product-images/", response_model=ProductImageRead)
async def create_product_image(image: ProductImageCreate, session: AsyncSession = Depends(get_async_session)):
    new_image = ProductImage(**image.dict())
    session.add(new_image)
    await session.commit()
    await session.refresh(new_image)
    return new_image

@router.get("/product-images/{product_id}/", response_model=List[ProductImageRead])
async def get_product_images(product_id: int, session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(ProductImage.__table__.select().where(ProductImage.product_id == product_id))
    return result.all()





















































































































































# from fastapi import APIRouter, Depends, HTTPException, Query
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.future import select
# from sqlalchemy import update, delete, and_, asc, desc
# from uuid import UUID
# from app.models.user import User, Wishlist
# from sqlalchemy.orm import selectinload
# from typing import List, Optional
# from app.core.database import get_async_session, get_db
# # from app.models.user import get_current_admin_user, get_current_user
# from app.core.dependencies import get_current_user, get_current_admin_user
# from app.models.product import Product, CartItem, Order, OrderItem, ProductImage
# from app.schemas.product import ProductOut, CartIn, OrderOut, CartItemCreate, CartItemOut, WishlistCreate, WishlistOut, OrderCreate, OrderUpdate, ProductFilterParams, ProductImageCreate, ProductImageRead

# router = APIRouter(prefix="/products", tags=["Products"])

# # -------------------- PRODUCTS --------------------
# # 🔎 Filtirlash + Pagination
# @router.get("/", response_model=list[ProductOut])
# async def get_products(
#     name: str = Query(None),
#     min_price: float = Query(None),
#     max_price: float = Query(None),
#     in_stock: bool = Query(None),
#     limit: int = Query(10, gt=0),
#     offset: int = Query(0, ge=0),
#     session: AsyncSession = Depends(get_async_session)
# ):
#     query = select(Product)

#     if name:
#         query = query.where(Product.name.ilike(f"%{name}%"))
#     if min_price:
#         query = query.where(Product.price >= min_price)
#     if max_price:
#         query = query.where(Product.price <= max_price)
#     if in_stock is not None:
#         query = query.where(Product.in_stock == in_stock)

#     query = query.limit(limit).offset(offset)
#     result = await session.execute(query)
#     return result.scalars().all()

# # 🛒 Savatga mahsulot qo‘shish
# @router.post("/cart/add")
# async def add_to_cart(
#     data: CartIn,
#     session: AsyncSession = Depends(get_async_session),
#     user_id: int = 1  # TODO: JWT dan olish
# ):
#     # mahsulot borligini tekshir
#     product = await session.get(Product, data.product_id)
#     if not product:
#         raise HTTPException(status_code=404, detail="Mahsulot topilmadi")

#     cart_item = CartItem(user_id=user_id, product_id=data.product_id, quantity=data.quantity)
#     session.add(cart_item)
#     await session.commit()
#     return {"msg": "Mahsulot savatga qo‘shildi"}

# # ✅ Buyurtma qilish
# @router.post("/order", response_model=OrderOut)
# async def place_order(
#     session: AsyncSession = Depends(get_async_session),
#     user_id: int = 1  # TODO: JWT dan olish
# ):
#     query = select(CartItem).where(CartItem.user_id == user_id)
#     result = await session.execute(query)
#     cart_items = result.scalars().all()

#     if not cart_items:
#         raise HTTPException(status_code=400, detail="Savat bo‘sh")

#     total = 0
#     for item in cart_items:
#         product = await session.get(Product, item.product_id)
#         total += product.price * item.quantity

#     order = Order(user_id=user_id, total_price=total)
#     session.add(order)

#     # Savatni tozalash
#     for item in cart_items:
#         await session.delete(item)

#     await session.commit()
#     return order

# # @router.post("/", response_model=Product)
# # async def create_product(product: ProductCreate, session: AsyncSession = Depends(get_async_session),
# #                          user=Depends(get_current_admin_user)):
# #     new_product = Product(**product.dict())
# #     session.add(new_product)
# #     await session.commit()
# #     await session.refresh(new_product)
# #     return new_product


# # @router.get("/", response_model=List[Product])
# # async def list_products(
# #     session: AsyncSession = Depends(get_async_session),
# #     search: Optional[str] = Query(None),
# #     min_price: Optional[float] = Query(None),
# #     max_price: Optional[float] = Query(None),
# #     skip: int = 0,
# #     limit: int = 10
# # ):
# #     query = select(Product)

# #     if search:
# #         query = query.filter(Product.name.ilike(f"%{search}%"))
# #     if min_price is not None:
# #         query = query.filter(Product.price >= min_price)
# #     if max_price is not None:
# #         query = query.filter(Product.price <= max_price)

# #     query = query.offset(skip).limit(limit)
# #     result = await session.execute(query)
# #     return result.scalars().all()


# # @router.get("/{product_id}", response_model=Product)
# # async def get_product(product_id: UUID, session: AsyncSession = Depends(get_async_session)):
# #     result = await session.get(Product, product_id)
# #     if not result:
# #         raise HTTPException(status_code=404, detail="Product not found")
# #     return result


# # @router.put("/{product_id}", response_model=Product)
# # async def update_product(product_id: UUID, product: ProductUpdate,
# #                          session: AsyncSession = Depends(get_async_session),
# #                          user=Depends(get_current_admin_user)):
# #     db_product = await session.get(Product, product_id)
# #     if not db_product:
# #         raise HTTPException(status_code=404, detail="Product not found")

# #     for key, value in product.dict(exclude_unset=True).items():
# #         setattr(db_product, key, value)
# #     await session.commit()
# #     await session.refresh(db_product)
# #     return db_product


# # @router.delete("/{product_id}")
# # async def delete_product(product_id: UUID, session: AsyncSession = Depends(get_async_session),
# #                          user=Depends(get_current_admin_user)):
# #     db_product = await session.get(Product, product_id)
# #     if not db_product:
# #         raise HTTPException(status_code=404, detail="Product not found")
# #     await session.delete(db_product)
# #     await session.commit()
# #     return {"message": "Product deleted successfully"}

# # -------------------- CART --------------------

# @router.post("/cart", response_model=CartItemOut)
# async def add_to_cart(cart: CartItemCreate, session: AsyncSession = Depends(get_async_session),
#                       user=Depends(get_current_user)):
#     new_cart = CartItem(user_id=user.id, product_id=cart.product_id, quantity=cart.quantity)
#     session.add(new_cart)
#     await session.commit()
#     await session.refresh(new_cart)
#     return new_cart


# @router.get("/cart", response_model=List[CartItemOut])
# async def get_user_cart(session: AsyncSession = Depends(get_async_session),
#                         user=Depends(get_current_user)):
#     query = select(CartItem).filter(CartItem.user_id == user.id)
#     result = await session.execute(query)
#     return result.scalars().all()


# @router.delete("/cart/{cart_id}")
# async def remove_from_cart(cart_id: int, session: AsyncSession = Depends(get_async_session),
#                            user=Depends(get_current_user)):
#     cart_item = await session.get(CartItem, cart_id)
#     if not cart_item or cart_item.user_id != user.id:
#         raise HTTPException(status_code=404, detail="Item not found")
#     await session.delete(cart_item)
#     await session.commit()
#     return {"message": "Item removed from cart"}

# # -------------------- ORDERS --------------------

# @router.post("/orders", response_model=OrderOut)
# async def create_order(order: OrderCreate, session: AsyncSession = Depends(get_async_session),
#                        user=Depends(get_current_user)):
#     new_order = Order(user_id=user.id, total_price=0)  # TODO: Calculate total from cart items
#     session.add(new_order)
#     await session.commit()
#     await session.refresh(new_order)
#     return new_order


# @router.get("/orders", response_model=List[OrderOut])
# async def list_orders(session: AsyncSession = Depends(get_async_session),
#                       user=Depends(get_current_user)):
#     query = select(Order).filter(Order.user_id == user.id)
#     result = await session.execute(query)
#     return result.scalars().all()


# @router.get("/admin/orders", response_model=List[OrderOut])
# async def list_all_orders(session: AsyncSession = Depends(get_async_session),
#                           user=Depends(get_current_admin_user)):
#     query = select(Order)
#     result = await session.execute(query)
#     return result.scalars().all()

# # -------------------- WISHLIST --------------------

# # ✅ Add product to wishlist
# @router.post("/wishlist", response_model=WishlistOut)
# async def add_to_wishlist(
#     wishlist: WishlistCreate,
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(get_current_user)
# ):
#     # Oldindan mavjudligini tekshirish
#     result = await session.execute(
#         select(Wishlist).where(
#             Wishlist.user_id == user.id,
#             Wishlist.product_id == wishlist.product_id
#         )
#     )
#     existing = result.scalar_one_or_none()
#     if existing:
#         return existing  # Allaqachon bor bo‘lsa, shuni qaytaradi

#     # Mahsulot mavjudligini tekshirish
#     product = await session.get(Product, wishlist.product_id)
#     if not product:
#         raise HTTPException(status_code=404, detail="Mahsulot topilmadi")

#     new_item = Wishlist(user_id=user.id, product_id=wishlist.product_id)
#     session.add(new_item)
#     await session.commit()
#     await session.refresh(new_item)
#     return new_item


# # ❌ Remove product from wishlist
# @router.delete("/wishlist/{product_id}")
# async def delete_from_wishlist(
#     product_id: int,
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(get_current_user)
# ):
#     result = await session.execute(
#         select(Wishlist).where(Wishlist.user_id == user.id, Wishlist.product_id == product_id)
#     )
#     wishlist_item = result.scalar_one_or_none()
#     if not wishlist_item:
#         raise HTTPException(status_code=404, detail="Wishlist elementi topilmadi")

#     await session.delete(wishlist_item)
#     await session.commit()
#     return {"detail": "Wishlistdan o‘chirildi"}


# # 📦 Get user's wishlist
# @router.get("/wishlist", response_model=List[WishlistOut])
# async def get_user_wishlist(
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(get_current_user)
# ):
#     result = await session.execute(
#         select(Wishlist)
#         .options(selectinload(Wishlist.product))
#         .where(Wishlist.user_id == user.id)
#     )
#     return result.scalars().all()


# # -------------------- FILTER --------------------
# @router.post("/filter", response_model=List[ProductOut])
# async def filter_products(
#     filters: ProductFilterParams,
#     db: AsyncSession = Depends(get_db)
# ):
#     query = select(Product)

#     # Filterlar
#     conditions = []

#     if filters.min_price is not None:
#         conditions.append(Product.price >= filters.min_price)
#     if filters.max_price is not None:
#         conditions.append(Product.price <= filters.max_price)
#     if filters.min_rating is not None:
#         conditions.append(Product.rating >= filters.min_rating)
#     if filters.category_id is not None:
#         conditions.append(Product.category_id == filters.category_id)
#     if filters.brand_id is not None:
#         conditions.append(Product.brand_id == filters.brand_id)

#     if conditions:
#         query = query.where(and_(*conditions))

#     # Sortlash
#     if filters.sort_by == 'price_asc':
#         query = query.order_by(asc(Product.price))
#     elif filters.sort_by == 'price_desc':
#         query = query.order_by(desc(Product.price))
#     elif filters.sort_by == 'rating_desc':
#         query = query.order_by(desc(Product.rating))
#     elif filters.sort_by == 'latest':
#         query = query.order_by(desc(Product.created_at))
#     else:
#         query = query.order_by(desc(Product.created_at))

#     # Pagination
#     offset = (filters.page - 1) * filters.per_page
#     query = query.offset(offset).limit(filters.per_page)

#     result = await db.execute(query)
#     return result.scalars().all()


# @router.post("/product-images/", response_model=ProductImageRead)
# async def create_product_image(
#     image: ProductImageCreate, session: AsyncSession = Depends(get_async_session)
# ):
#     new_image = ProductImage(**image.dict())
#     session.add(new_image)
#     await session.commit()
#     await session.refresh(new_image)
#     return new_image

# @router.get("/product-images/{product_id}/", response_model=List[ProductImageRead])
# async def get_product_images(product_id: int, session: AsyncSession = Depends(get_async_session)):
#     result = await session.execute(
#         ProductImage.__table__.select().where(ProductImage.product_id == product_id)
#     )
#     return result.all()
