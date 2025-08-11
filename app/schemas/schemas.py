from pydantic import BaseModel, EmailStr, condecimal
from typing import Optional
from enum import Enum
from app.models.models import UserRole

# -------------------------------
# Enums
# -------------------------------
# class UserRole(str, Enum):
#     ROOT_ADMIN = "root_admin"
#     ADMIN = "admin"
#     BRAND_MANAGER = "brand_manager"
#     CLIENT = "client"
#     SUPERADMIN = "superadmin"
    

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# Asosiy bazaviy schema (yaratish va o‘qishda ishlatiladi)
class UserBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    role: UserRole = UserRole.CLIENT

# Foydalanuvchi yaratish uchun
class UserCreate(UserBase):
    password: str

# Foydalanuvchini yangilash uchun
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: Optional[UserRole] = None
    password: Optional[str] = None

    class Config:
        orm_mode = True

# Foydalanuvchi o‘qishda qaytariladigan model
class UserRead(UserBase):
    id: int
    is_active: bool
    is_superuser: bool

    class Config:
        orm_mode = True

# -------------------------------
# Brand Schemas
# -------------------------------
class BrandBase(BaseModel):
    name: str
    description: Optional[str] = None
    billz_id: Optional[str] = None

class BrandCreate(BrandBase):
    pass

class BrandRead(BrandBase):
    id: int

    class Config:
        orm_mode = True

class BrandUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    billz_id: Optional[str] = None

    class Config:
        orm_mode = True

# -------------------------------
# Branch Schemas
# -------------------------------
class BranchBase(BaseModel):
    brand_id: int
    address: str
    phone: str

class BranchCreate(BranchBase):
    pass

class BranchRead(BranchBase):
    id: int

    class Config:
        orm_mode = True

class BranchUpdate(BaseModel):
    brand_id: Optional[int] = None
    address: Optional[str] = None
    phone: Optional[str] = None

    class Config:
        orm_mode = True

# -------------------------------
# Category Schemas
# -------------------------------
class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryRead(CategoryBase):
    id: int

    class Config:
        orm_mode = True

class CategoryUpdate(BaseModel):
    name: Optional[str] = None

    class Config:
        orm_mode = True

# -------------------------------
# Product Schemas
# -------------------------------
class ProductBase(BaseModel):
    brand_id: int
    category_id: int
    name: str
    description: Optional[str] = None
    price: condecimal(max_digits=10, decimal_places=2)

class ProductCreate(ProductBase):
    pass

class ProductRead(ProductBase):
    id: int

    class Config:
        orm_mode = True

class ProductUpdate(BaseModel):
    brand_id: Optional[int] = None
    category_id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[condecimal(max_digits=10, decimal_places=2)] = None

    class Config:
        orm_mode = True

# -------------------------------
# ProductSize Schemas
# -------------------------------
class ProductSizeBase(BaseModel):
    product_id: int
    size: str
    stock: int

class ProductSizeCreate(ProductSizeBase):
    pass

class ProductSizeRead(ProductSizeBase):
    id: int

    class Config:
        orm_mode = True

class ProductSizeUpdate(BaseModel):
    product_id: Optional[int] = None
    size: Optional[str] = None
    stock: Optional[int] = None

    class Config:
        orm_mode = True

# -------------------------------
# Order Schemas
# -------------------------------
class OrderBase(BaseModel):
    user_id: int
    status: Optional[str] = "pending"
    total_price: condecimal(max_digits=10, decimal_places=2)

class OrderCreate(OrderBase):
    pass

class OrderRead(OrderBase):
    id: int

    class Config:
        orm_mode = True

class OrderUpdate(BaseModel):
    user_id: Optional[int] = None
    status: Optional[str] = None
    total_price: Optional[condecimal(max_digits=10, decimal_places=2)] = None

    class Config:
        orm_mode = True

# -------------------------------
# OrderItem Schemas
# -------------------------------
class OrderItemBase(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    price: condecimal(max_digits=10, decimal_places=2)

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemRead(OrderItemBase):
    id: int

    class Config:
        orm_mode = True

class OrderItemUpdate(BaseModel):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None
    price: Optional[condecimal(max_digits=10, decimal_places=2)] = None

    class Config:
        orm_mode = True

# -------------------------------
# Delivery Schemas
# -------------------------------
class DeliveryBase(BaseModel):
    order_id: int
    provider: str
    status: str
    tracking_id: Optional[str] = None

class DeliveryCreate(DeliveryBase):
    pass

class DeliveryRead(DeliveryBase):
    id: int

    class Config:
        orm_mode = True

class DeliveryUpdate(BaseModel):
    order_id: Optional[int] = None
    provider: Optional[str] = None
    status: Optional[str] = None
    tracking_id: Optional[str] = None

    class Config:
        orm_mode = True

# -------------------------------
# Token Schemas
# -------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"




































































































# from pydantic import BaseModel, EmailStr, condecimal
# from typing import List, Optional
# from enum import Enum

# # UserRole uchun Enum
# class UserRole(str, Enum):
#     ROOT_ADMIN = "root_admin"
#     ADMIN = "admin"
#     BRAND_MANAGER = "brand_manager"
#     CLIENT = "client"

# # User schemas
# class UserBase(BaseModel):
#     full_name: str
#     email: EmailStr
#     phone: str
#     role: UserRole = UserRole.CLIENT

# class UserCreate(UserBase):
#     hashed_password: str

# class UserRead(UserBase):
#     id: int

# class UserUpdate(BaseModel):
#     email: Optional[EmailStr] = None
#     full_name: Optional[str] = None
#     password: Optional[str] = None

#     class Config:
#         orm_mode = True

# # Token schemas
# class Token(BaseModel):
#     access_token: str
#     token_type: str = "bearer"

# class TokenData(BaseModel):
#     user_id: Optional[int] = None

# # Brand schemas
# class BrandBase(BaseModel):
#     name: str
#     description: Optional[str] = None
#     billz_id: Optional[str] = None

# class BrandCreate(BrandBase):
#     pass

# class BrandRead(BrandBase):
#     id: int

# class BrandUpdate(BrandCreate):
#     name: Optional[str] = None
#     description: Optional[str] = None
#     billz_id: Optional[str] = None

#     class Config:
#         orm_mode = True

# # Branch schemas
# class BranchBase(BaseModel):
#     brand_id: int
#     address: str
#     phone: str

# class BranchCreate(BranchBase):
#     pass

# class BranchRead(BranchBase):
#     id: int

# class BranchUpdate(BranchCreate):
#     address: Optional[str] = None
#     phone: Optional[str] = None

#     class Config:
#         orm_mode = True

# # Category schemas
# class CategoryBase(BaseModel):
#     name: str

# class CategoryCreate(CategoryBase):
#     pass

# class CategoryRead(CategoryBase):
#     id: int

#     class Config:
#         orm_mode = True

# # Product schemas
# class ProductBase(BaseModel):
#     brand_id: int
#     category_id: int
#     name: str
#     description: Optional[str] = None
#     price: condecimal(max_digits=10, decimal_places=2)

# class ProductCreate(ProductBase):
#     pass

# class ProductRead(ProductBase):
#     id: int

#     class Config:
#         orm_mode = True

# # ProductSize schemas
# class ProductSizeBase(BaseModel):
#     product_id: int
#     size: str
#     stock: int

# class ProductSizeCreate(ProductSizeBase):
#     pass

# class ProductSizeRead(ProductSizeBase):
#     id: int

#     class Config:
#         orm_mode = True

# # Order schemas
# class OrderBase(BaseModel):
#     user_id: int
#     status: Optional[str] = "pending"
#     total_price: condecimal(max_digits=10, decimal_places=2)

# class OrderCreate(OrderBase):
#     pass

# class OrderRead(OrderBase):
#     id: int

#     class Config:
#         orm_mode = True

# # OrderItem schemas
# class OrderItemBase(BaseModel):
#     order_id: int
#     product_id: int
#     quantity: int
#     price: condecimal(max_digits=10, decimal_places=2)

# class OrderItemCreate(OrderItemBase):
#     pass

# class OrderItemRead(OrderItemBase):
#     id: int

#     class Config:
#         orm_mode = True

# # Delivery schemas
# class DeliveryBase(BaseModel):
#     order_id: int
#     provider: str
#     status: str
#     tracking_id: Optional[str] = None

# class DeliveryCreate(DeliveryBase):
#     pass

# class DeliveryRead(DeliveryBase):
#     id: int

#     class Config:
#         orm_mode = True
