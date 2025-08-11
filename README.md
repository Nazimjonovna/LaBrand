# 🛍 LaModa Backend

LaModa — bu O‘zbekiston ichidagi ko‘p brendli kiyim do‘koni platformasining backend qismi. Ushbu loyiha **FastAPI**, **PostgreSQL** va **JWT autentifikatsiya** asosida yaratilgan.

---

## 📌 Texnologiyalar

- Python 3.11+
- FastAPI (async)
- SQLAlchemy (async ORM)
- PostgreSQL
- Alembic (migratsiyalar)
- JWT autentifikatsiya
- Docker (optional)

---

## 🚀 O‘rnatish va ishga tushirish

### 1. Repozitoriyani clone qilish
```bash
git clone https://github.com/<username>/labrand-backend.git
cd labrand-backend
```


### 2. Venv yaratish
```bash 
python3.11 -m venv venv
source venv/bin/activate  # MacOS/Linux
venv\Scripts\activate     # Windows
```

### 3. Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. .env file ni yaratish
```bash
cp .env.example .env
```
Quyidagi ma'lumotlarni file ichiga yozing:
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/lamoda
SECRET_KEY=super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

### 5. Ma'lumotlarni table va migratsiyalarni yaratish kerak
```bash
alembic revision --autogenerate -m "your message"
alembic upgrade head
```

### 6. Projectni run qilish
```bash
uvicorn app.main:app --reload
```


🚀 Docker orqali ishga tushirish

# 1. .env faylini yaratish
```bash
cp .env.example .env
```


# 2. Docker konteynerlarni ishga tushirish
```bash
docker-compose up --build
```


