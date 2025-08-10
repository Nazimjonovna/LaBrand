# app/core/config.py
from pydantic_settings import BaseSettings
from pydantic import EmailStr


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:0200@localhost/LaModa"

    # JWT
    SECRET_KEY: str = "changeme"
    ALGORITHM: str = "HS256"
    TOKEN_EXPIRE_MINUTES: int = 1440  # minutes

    # SMTP / Email (fastapi-mail 2.x expectations)
    MAIL_USERNAME: EmailStr
    MAIL_PASSWORD: str
    MAIL_FROM: EmailStr
    MAIL_PORT: int = 587
    MAIL_SERVER: str = "smtp.gmail.com"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
