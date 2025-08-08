from app.models.user import User

async def is_admin_user(user: User) -> bool:
    return user.is_admin  # yoki user.role == "admin"
