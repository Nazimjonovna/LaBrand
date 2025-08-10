# app/api/v1/auth.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.schemas import UserCreate, Token
from app.crud.user import crud_user
from app.core.database import get_db
from app.core.security import create_access_token, verify_password
from app.core.tokens import generate_email_token, confirm_email_token
from app.core.email import send_confirmation_email
from app.schemas.schemas import UserRead

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    if await crud_user.get_by_email(db, user_in.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await crud_user.create(db, user_in)
    token = generate_email_token(user.email)
    # send email (fire-and-forget)
    await send_confirmation_email(user.email, user.full_name, token)
    return user

@router.get("/confirm")
async def confirm_email(token: str = Query(...), db: AsyncSession = Depends(get_db)):
    email = confirm_email_token(token)
    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    user = await crud_user.get_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.is_active:
        return {"message": "Already active"}
    user.is_active = True
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return {"message": "Email confirmed"}

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    user = await crud_user.get_by_email(db, form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Please confirm your email first")
    access_token = create_access_token(subject=user.id)
    return {"access_token": access_token, "token_type": "bearer"}
