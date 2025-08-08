from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from uuid import UUID
from datetime import datetime
from app.core.database import Base


# === User ===

class UserBase(BaseModel):
    username: str
    role: str = "user"

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int
    created_at: datetime | None = None

class UserUpdate(UserBase):
    password: Optional[str] = None
    role: Optional[str] = None

class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True


# === Post ===

class PostBase(BaseModel):
    title: str
    body: str
    status: str = "draft"

class PostCreate(PostBase):
    user_id: int

class PostRead(PostBase):
    id: int
    user_id: int
    created_at: datetime | None = None

    class Config:
        from_attributes = True


# === Follow ===

class FollowBase(BaseModel):
    following_user_id: int
    followed_user_id: int

class FollowCreate(FollowBase):
    pass

class FollowRead(FollowBase):
    created_at: datetime | None = None

    class Config:
        from_attributes = True


# === Shipping ===
class ShippingAddressBase(BaseModel):
    full_name: str
    address_line: str
    city: str
    postal_code: str
    country: str

class ShippingAddressCreate(ShippingAddressBase):
    user_id: int

class ShippingAddressRead(ShippingAddressBase):
    id: int

    class Config:
        from_attributes = True



# === Notification ===
class NotificationBase(BaseModel):
    message: str
    is_read: bool = False

class NotificationCreate(NotificationBase):
    user_id: int

class NotificationRead(NotificationBase):
    id: int

    class Config:
        from_attributes = True


# ---------- PRODUCT SCHEMAS ----------

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0)
    image_url: Optional[str] = None
    stock: int = Field(..., ge=0)
    category_id: UUID


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    price: Optional[Decimal] = Field(None, gt=0)
    image_url: Optional[str] = None
    stock: Optional[int] = Field(None, ge=0)
    category_id: Optional[UUID] = None


class ProductOut(ProductBase):
    id: UUID

    class Config:
        from_attributes = True


# ---------- CART SCHEMAS ----------

class CartBase(BaseModel):
    user_id: UUID
    product_id: UUID
    quantity: int = Field(..., gt=0)


class CartItemCreate(CartBase):
    pass


class CartItemUpdate(BaseModel):
    quantity: Optional[int] = Field(None, gt=0)

class CartIn(BaseModel):
    product_id: int
    quantity: int


class CartItemOut(CartBase):
    id: UUID
    product: Optional[ProductOut] = None  # Nested product if needed

    class Config:
        from_attributes = True


# ---------- ORDER SCHEMAS ----------

class OrderBase(BaseModel):
    user_id: UUID
    total_price: Decimal = Field(..., gt=0)
    status: str = Field(..., max_length=50)


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    total_price: Optional[Decimal] = Field(None, gt=0)
    status: Optional[str] = Field(None, max_length=50)


class OrderOut(OrderBase):
    id: UUID

    class Config:
        from_attributes = True


# ---------- WISHLIST SCHEMAS ----------

class WishlistCreate(BaseModel):
    product_id: int

class WishlistOut(BaseModel):
    id: int
    product: ProductOut  

    class Config:
        from_attributes = True

# ---------- ReviewBase SCHEMAS ----------

class ReviewBase(BaseModel):
    rating: float = Field(..., ge=1.0, le=5.0)
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    product_id: int

class ReviewUpdate(ReviewBase):
    pass

class ReviewOut(ReviewBase):
    id: int
    user_id: int
    product_id: int

    class Config:
        from_attributes = True


class ProductFilterParams(BaseModel):
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    min_rating: Optional[float] = None
    category_id: Optional[int] = None
    brand_id: Optional[int] = None
    sort_by: Optional[str] = None  # 'price_asc', 'price_desc', 'rating_desc', 'latest'
    page: Optional[int] = 1
    per_page: Optional[int] = 10


class ProductImageBase(BaseModel):
    image_url: str

class ProductImageCreate(ProductImageBase):
    product_id: int

class ProductImageRead(ProductImageBase):
    id: int

    class Config:
        from_attributes = True

# ------------ ADMIN SCHEMAS ------------

class AdminBase(BaseModel):
    username: str
    email: str
    is_active: bool = True
    is_superuser: bool = True

class AdminCreate(AdminBase):
    password: str

class AdminRead(AdminBase):
    id: int
    created_at: datetime | None = None

    class Config:
        from_attributes = True

class AdminUpdate(AdminBase):
    password: Optional[str] = None
    is_active: Optional[bool] = None

    