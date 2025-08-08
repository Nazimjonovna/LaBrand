from fastapi import FastAPI
from app.api.v1 import auth
from app.routers import product_routes, users_router, admin_router

app = FastAPI(title="Lamoda API")

# Include API routers
app.include_router(users_router.router, prefix="/api/v1", tags=["Users"])
app.include_router(auth.router, prefix="/api/v1", tags=["Auth"])
app.include_router(product_routes.router, prefix="/api/v1", tags=["Products"])
app.include_router(admin_router.router, prefix="/api/v1", tags=["Admin"])