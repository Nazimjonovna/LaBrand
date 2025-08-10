from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.schemas import UserRead, UserCreate, UserRole
from app.core.database import get_db
from app.models.models import User
from app.core.dependencies import get_current_active_user
from app.core.security import get_password_hash

router = APIRouter(prefix="/superadmin", tags=["Superadmin"])

@router.post("/create-admin", response_model=UserRead)
def create_admin(user_in: UserCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    if current_user.role != UserRole.SUPERADMIN:
        raise HTTPException(status_code=403, detail="Only superadmins can create admins")
    
    hashed_password = get_password_hash(user_in.password)
    new_user = User(
        full_name=user_in.full_name,
        email=user_in.email,
        phone=user_in.phone,
        role=UserRole.ADMIN,
        hashed_password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
