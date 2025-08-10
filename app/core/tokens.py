# from itsdangerous import URLSafeTimedSerializer
# from app.core.config import settings

# def generate_confirmation_token(email: str) -> str:
#     serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
#     return serializer.dumps(email, salt="email-confirm-salt")

# def confirm_token(token: str, expiration=3600*24) -> str:  # 24 soat amal qiladi
#     serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
#     try:
#         email = serializer.loads(token, salt="email-confirm-salt", max_age=expiration)
#     except Exception:
#         return None
#     return email


# app/core/tokens.py
from itsdangerous import URLSafeTimedSerializer
from app.core.config import settings
from typing import Optional

def generate_email_token(email: str) -> str:
    s = URLSafeTimedSerializer(settings.SECRET_KEY)
    return s.dumps(email, salt="email-confirm")

def confirm_email_token(token: str, expiration: int = 3600*24) -> Optional[str]:
    s = URLSafeTimedSerializer(settings.SECRET_KEY)
    try:
        email = s.loads(token, salt="email-confirm", max_age=expiration)
        return email
    except Exception:
        return None
