# app/core/config.py
from pydantic_settings import BaseSettings
from pydantic import EmailStr


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password123@db/LaModa"

    # JWT
    SECRET_KEY: str = "changeme"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30   # Access token muddati (minutlarda)
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7      # Refresh token muddati (kunlarda)

    # SMTP / Email
    MAIL_USERNAME: EmailStr = "your-email@gmail.com"
    MAIL_PASSWORD: str = "your-app-password"
    MAIL_FROM: EmailStr = "your-email@gmail.com"
    MAIL_PORT: int = 587
    MAIL_SERVER: str = "smtp.gmail.com"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False
    USE_CREDENTIALS: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
