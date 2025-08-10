# app/core/email.py
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from app.core.config import settings
from pydantic import EmailStr

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)

async def send_confirmation_email(email: EmailStr, username: str, token: str):
    link = f"http://localhost:8000/api/v1/auth/confirm?token={token}"
    html = f"""
    <h3>Salom, {username}!</h3>
    <p>Ro‘yxatdan o‘tganingiz uchun rahmat. Iltimos, hisobingizni tasdiqlash uchun quyidagi havolani bosing:</p>
    <a href="{link}">Hisobni tasdiqlash</a>
    <p>Agar bu siz bo‘lmasangiz, ushbu xabarni e'tiborsiz qoldiring.</p>
    """
    message = MessageSchema(subject="LaModa: Hisobni tasdiqlash", recipients=[email], body=html, subtype="html")
    fm = FastMail(conf)
    await fm.send_message(message)
