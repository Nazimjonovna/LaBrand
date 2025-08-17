from fastapi import FastAPI
from app.api.v1 import brands, branches, categories, products, product_sizes, orders, order_items, delivery, users, admin, superadmin, auth

app = FastAPI(
    title="LaModa API",
    version="1.0.0",
    description="LaModa backend API with JWT Bearer authentication",
    swagger_ui_oauth2_redirect_url=None,
    )

app.include_router(brands.router, prefix="/api/v1")
app.include_router(branches.router, prefix="/api/v1")
app.include_router(categories.router, prefix="/api/v1")
app.include_router(products.router, prefix="/api/v1")
app.include_router(product_sizes.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
app.include_router(order_items.router, prefix="/api/v1")
app.include_router(delivery.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")
app.include_router(superadmin.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")