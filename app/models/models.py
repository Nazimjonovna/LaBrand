from sqlalchemy import Column, Integer, String, ForeignKey, Text, Numeric, Enum, Boolean
from sqlalchemy.orm import relationship, declarative_base
import enum

Base = declarative_base()

# Enum for user roles
class UserRole(str, enum.Enum):
    ROOT_ADMIN = "root_admin"
    ADMIN = "admin"
    BRAND_MANAGER = "brand_manager"
    CLIENT = "client"
    SUPERADMIN = "superadmin"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            v = value.lower()
            for member in cls:
                if member.value == v or member.name.lower() == v:
                    return member
        return None


# Models
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(Enum(UserRole, name="userrole", native_enum=True), nullable=False, default=UserRole.CLIENT)
    is_active = Column(Boolean, default=False)
    is_superuser = Column(Boolean, default=False)
    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan", passive_deletes=True)

class Brand(Base):
    __tablename__ = "brands"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    billz_id = Column(String(100), unique=True)
    branches = relationship("Branch", back_populates="brand")
    products = relationship("Product", back_populates="brand")

class Branch(Base):
    __tablename__ = "branches"
    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, ForeignKey("brands.id"), nullable=False)
    address = Column(Text, nullable=False)
    phone = Column(String(20), nullable=False)
    brand = relationship("Brand", back_populates="branches")

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, ForeignKey("brands.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    brand = relationship("Brand", back_populates="products")
    category = relationship("Category", back_populates="products")
    sizes = relationship("ProductSize", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")

class ProductSize(Base):
    __tablename__ = "product_sizes"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    size = Column(String(10), nullable=False)
    stock = Column(Integer, nullable=False)
    product = relationship("Product", back_populates="sizes")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(50), nullable=False, default="pending")
    total_price = Column(Numeric(10, 2), nullable=False)
    user = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")
    delivery = relationship("Delivery", back_populates="order", uselist=False)

class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")

class Delivery(Base):
    __tablename__ = "deliveries"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    provider = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False)
    tracking_id = Column(String(100), nullable=True)
    order = relationship("Order", back_populates="delivery")






































































































# from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, TIMESTAMP, func, Boolean
# from sqlalchemy.orm import relationship, DeclarativeBase
# from datetime import datetime
# import enum

# class Base(DeclarativeBase):
#     pass

# # =========================
# # Admin-related Models
# # =========================

# class Admin(Base):
#     __tablename__ = "admins"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True, index=True, nullable=False)
#     email = Column(String, unique=True, index=True, nullable=False)
#     hashed_password = Column(String, nullable=False)
#     is_active = Column(Boolean, default=True)
#     is_superuser = Column(Boolean, default=True)
#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), onupdate=func.now())

# # =========================
# # User-related Models
# # =========================
# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True, index=True, nullable=False)
#     email = Column(String, unique=True, index=True, nullable=False)  # ✅ email qo‘shildi
#     hashed_password = Column(String, nullable=False)
#     role = Column(String, default="user")
#     created_at = Column(TIMESTAMP, default=func.now())

#     posts = relationship("Post", back_populates="author", cascade="all, delete")
#     wishlist_items = relationship("Wishlist", back_populates="user", cascade="all, delete-orphan")
#     reviews = relationship("ProductReview", back_populates="user", cascade="all, delete-orphan")
#     shipping_addresses = relationship("ShippingAddress", back_populates="user", cascade="all, delete-orphan")
#     notifications = relationship("Notification", back_populates="user", cascade="all, delete-orphan")

#     following = relationship(
#         "Follow",
#         foreign_keys="[Follow.following_user_id]",
#         back_populates="follower",
#         cascade="all, delete"
#     )
#     followers = relationship(
#         "Follow",
#         foreign_keys="[Follow.followed_user_id]",
#         back_populates="followed",
#         cascade="all, delete"
#     )


# class Post(Base):
#     __tablename__ = "posts"

#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, nullable=False)
#     body = Column(Text)
#     status = Column(String, default="draft")
#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
#     created_at = Column(TIMESTAMP, default=func.now())

#     author = relationship("User", back_populates="posts")


# class Follow(Base):
#     __tablename__ = "follows"

#     following_user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
#     followed_user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
#     created_at = Column(TIMESTAMP, default=func.now())

#     follower = relationship("User", foreign_keys=[following_user_id], back_populates="following")
#     followed = relationship("User", foreign_keys=[followed_user_id], back_populates="followers")



# class ShippingAddress(Base):
#     __tablename__ = "shipping_addresses"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"))
#     full_name = Column(String, nullable=False)
#     address_line = Column(String, nullable=False)
#     city = Column(String, nullable=False)
#     country = Column(String, nullable=False)
#     postal_code = Column(String, nullable=False)
#     phone_number = Column(String, nullable=False)

#     user = relationship("User", back_populates="shipping_addresses")


# class Notification(Base):
#     __tablename__ = "notifications"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"))
#     title = Column(String, nullable=False)
#     message = Column(String, nullable=False)
#     is_read = Column(Boolean, default=False)

#     user = relationship("User", back_populates="notifications")


# # =========================
# # Product-related Models
# # =========================
# class Product(Base):
#     __tablename__ = 'products'

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, index=True)
#     description = Column(String)
#     price = Column(Float)
#     quantity = Column(Integer)
#     created_at = Column(DateTime, default=datetime.utcnow)

#     cart_items = relationship("CartItem", back_populates="product")
#     reviews = relationship("ProductReview", back_populates="product", cascade="all, delete-orphan")
#     images = relationship("ProductImage", back_populates="product", cascade="all, delete-orphan")
#     wishlist_items = relationship("Wishlist", back_populates="product", cascade="all, delete-orphan")


# class CartItem(Base):
#     __tablename__ = 'cart_items'

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, index=True)
#     product_id = Column(Integer, ForeignKey("products.id"))
#     quantity = Column(Integer, default=1)

#     product = relationship("Product", back_populates="cart_items")


# class Order(Base):
#     __tablename__ = 'orders'

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, index=True)
#     total_price = Column(Float)
#     created_at = Column(DateTime, default=datetime.utcnow)

#     items = relationship("OrderItem", back_populates="order")


# class OrderItem(Base):
#     __tablename__ = 'order_items'

#     id = Column(Integer, primary_key=True, index=True)
#     order_id = Column(Integer, ForeignKey("orders.id"))
#     product_id = Column(Integer)
#     quantity = Column(Integer)
#     price = Column(Float)

#     order = relationship("Order", back_populates="items")


# class ProductReview(Base):
#     __tablename__ = "product_reviews"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
#     product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
#     rating = Column(Float, nullable=False)  # 1.0 to 5.0
#     comment = Column(String, nullable=True)

#     user = relationship("User", back_populates="reviews")
#     product = relationship("Product", back_populates="reviews")


# class ProductImage(Base):
#     __tablename__ = "product_images"

#     id = Column(Integer, primary_key=True, index=True)
#     product_id = Column(Integer, ForeignKey("products.id"))
#     image_url = Column(String, nullable=False)

#     product = relationship("Product", back_populates="images")


# # =========================
# # Wishlist Model
# # =========================
# class Wishlist(Base):
#     __tablename__ = "wishlist"

#     id = Column(Integer, primary_key=True, index=True)
#     user_id = Column(ForeignKey("users.id", ondelete="CASCADE"))
#     product_id = Column(ForeignKey("products.id", ondelete="CASCADE"))

#     user = relationship("User", back_populates="wishlist_items")
#     product = relationship("Product", back_populates="wishlist_items")
