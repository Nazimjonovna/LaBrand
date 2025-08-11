# app/api/v1/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from sqlalchemy import select
from app.models.models import User
from app.core.utils import verify_password
from app.core.config import settings
from app.schemas.schemas import UserCreate, Token, UserRead, LoginRequest, TokenResponse
from app.crud.user import crud_user
from app.core.database import get_db
from app.core.security import create_access_token, authenticate_user
from app.core.tokens import generate_email_token, confirm_email_token
from app.core.email import send_confirmation_email

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    # Basic uniqueness checks (crud_user.create also checks)
    if await crud_user.get_by_email(db, user_in.email):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    if user_in.phone and await crud_user.get_by_phone(db, user_in.phone):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Phone already registered")

    user = await crud_user.create(db, user_in)

    # create confirmation token and send email (best effort)
    try:
        token = generate_email_token(user.email)
        # send email asynchronously (if send fails we log inside send_confirmation_email)
        await send_confirmation_email(user.email, user.full_name, token)
    except Exception:
        # don't leak internal errors to client; registration should succeed even if mail fails
        pass

    return user


@router.get("/confirm")
async def confirm_email(token: str, db: AsyncSession = Depends(get_db)):
    email = confirm_email_token(token)
    if not email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired token")
    user = await crud_user.get_by_email(db, email)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user.is_active:
        return {"message": "Already active"}
    user.is_active = True
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return {"message": "Email confirmed"}


@router.post("/login", response_model=TokenResponse)
async def login(request_data: LoginRequest, db: AsyncSession = Depends(get_db)):
    # Foydalanuvchini email bo‘yicha qidirish
    result = await db.execute(select(User).where(User.email == request_data.email))
    user = result.scalars().first()

    if not user or not verify_password(request_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect email or password"
        )

    # TOKEN muddati (settings yoki default 60 daqiqa)
    access_token_expires = timedelta(
        minutes=getattr(settings, "ACCESS_TOKEN_EXPIRE_MINUTES", 60)
    )

    access_token = create_access_token(
        subject=user.email, expires_delta=access_token_expires
    )

    return TokenResponse(access_token=access_token)