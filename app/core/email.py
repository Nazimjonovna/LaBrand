# app/core/email.py
import ssl
import certifi
import logging
from email.message import EmailMessage
from typing import Optional

import aiosmtplib
from pydantic import EmailStr

from app.core.config import settings

logger = logging.getLogger(__name__)

# SSL context that uses certifi's CA bundle (trusted CAs)
ssl_context = ssl.create_default_context(cafile=certifi.where())

async def send_confirmation_email(
    email: EmailStr,
    username: str,
    token: str,
    timeout: Optional[float] = 15.0,
) -> None:
    """
    Send an HTML confirmation email using aiosmtplib with a proper SSL context.

    - email: recipient
    - username: recipient name (for personalization)
    - token: confirmation token to attach to the confirmation link
    - timeout: network timeout in seconds
    """

    link = f"http://localhost:8000/api/v1/auth/confirm?token={token}"
    html = f"""
    <html>
      <body>
        <h3>Salom, {username}!</h3>
        <p>Ro‘yxatdan o‘tganingiz uchun rahmat. Iltimos, hisobingizni tasdiqlash uchun quyidagi havolani bosing:</p>
        <p><a href="{link}">Hisobni tasdiqlash</a></p>
        <p>Agar bu siz bo‘lmasangiz, ushbu xabarni e'tiborsiz qoldiring.</p>
      </body>
    </html>
    """

    # Build the email (multipart: plain + html)
    msg = EmailMessage()
    msg["From"] = str(settings.MAIL_FROM)
    msg["To"] = str(email)
    msg["Subject"] = "LaModa: Hisobni tasdiqlash"

    # Plain text fallback
    text_fallback = f"Salom {username}, hisobingizni tasdiqlash: {link}"
    msg.set_content(text_fallback)
    msg.add_alternative(html, subtype="html")

    # Connection params for aiosmtplib
    smtp_kwargs = dict(
        hostname=str(settings.MAIL_SERVER),
        port=int(settings.MAIL_PORT),
        username=str(settings.MAIL_USERNAME),
        password=str(settings.MAIL_PASSWORD),
        start_tls=bool(getattr(settings, "MAIL_STARTTLS", True)),
        use_tls=bool(getattr(settings, "MAIL_SSL_TLS", False)),
        tls_context=ssl_context,
        validate_certs=True,
    )

    try:
        await aiosmtplib.send(msg, timeout=timeout, **smtp_kwargs)
        logger.info("Confirmation email sent to %s", email)
    except Exception as exc:
        # don't crash registration if mail fails; log detailed info
        logger.exception("Failed to send confirmation email to %s: %s", email, exc)
        # optionally re-raise if you want the registration to fail on mail error
        # raise
