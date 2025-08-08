from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_async_session
from app.models.models import User
from app.utils.security import verify_password, create_access_token  # bu funksiyalarni to'g'ri import qil
from sqlalchemy.future import select

router = APIRouter()


async def authenticate_user(db: AsyncSession, username: str, password: str):
    result = await db.execute(select(User).where(User.username == username))
    user = result.scalars().first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


@router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_async_session)
):
    user = await authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    access_token = create_access_token({"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}





















































































































































# from fastapi import APIRouter, Depends, HTTPException
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.ext.asyncio import AsyncSession
# from app.core.database import get_async_session
# from app.core.security import create_access_token
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy import select
# from passlib.context import CryptContext
# from app.models.models import User

# router = APIRouter(prefix="/auth", tags=["Auth"])

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# async def authenticate_user(username: str, password: str, session: AsyncSession):
#     query = select(User).where(User.username == username)
#     result = await session.execute(query)
#     user = result.scalar_one_or_none()
    
#     if not user:
#         return None
    
#     if not pwd_context.verify(password, user.hashed_password):
#         return None

#     return user

# @router.post("/login")
# async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_async_session)):
#     user = await authenticate_user(db, form_data.username, form_data.password)
#     if not user:
#         raise HTTPException(status_code=400, detail="Incorrect credentials")
#     token = create_access_token({"sub": user.username})
#     return {"access_token": token, "token_type": "bearer"}
