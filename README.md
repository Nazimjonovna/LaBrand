# 🛍 LaModa Backend

LaModa — bu O'zbekiston ichidagi ko'p brendli kiyim do'koni platformasining backend qismi. Ushbu loyiha **FastAPI**, **PostgreSQL** va **JWT autentifikatsiya** asosida yaratilgan.

---

## 📌 Texnologiyalar

- Python 3.11+
- FastAPI (async)
- SQLAlchemy (async ORM)
- PostgreSQL
- Alembic (migratsiyalar)
- JWT autentifikatsiya
- Docker & Docker Compose

---

## 🚀 O'rnatish va ishga tushirish

### Docker orqali ishga tushirish (Tavsiya etiladi)

#### 1. Repozitoriyani clone qilish
```bash
git clone https://github.com/<username>/labrand-backend.git
cd labrand-backend
```

#### 2. Docker va Docker Compose o'rnatish
Docker va Docker Compose o'rnatilganligiga ishonch hosil qiling:
```bash
docker --version
docker-compose --version
```

#### 3. Docker konteynerlarni ishga tushirish
```bash
# Konteynerlarni build qilish va ishga tushirish
docker compose up --build

# Yoki background da ishga tushirish
docker compose up -d --build
```

#### 4. Status tekshirish
```bash
# Konteynerlar holatini ko'rish
docker compose ps

# Loglarni ko'rish
docker compose logs

# Faqat backend loglarini ko'rish
docker compose logs backend
```

#### 5. API dokumentatsiyasiga kirish
Brauzerda quyidagi manzilga o'ting:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### 6. Konteynerlarni to'xtatish
```bash
# Konteynerlarni to'xtatish
docker compose down

# Konteynerlarni va volumelarni o'chirish
docker compose down -v
```

---

### Local development (Docker siz)

#### 1. Repozitoriyani clone qilish
```bash
git clone https://github.com/<username>/labrand-backend.git
cd labrand-backend
```

#### 2. Venv yaratish
```bash 
python3.11 -m venv venv
source venv/bin/activate  # MacOS/Linux
venv\Scripts\activate     # Windows
```

#### 3. Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

#### 4. PostgreSQL o'rnatish va sozlash
PostgreSQL o'rnatib, quyidagi ma'lumotlar bilan database yarating:
- Database: `LaModa`
- User: `postgres`
- Password: `password123`

#### 5. Environment variables sozlash
`.env` faylini yarating va quyidagi ma'lumotlarni kiriting:
```env
DATABASE_URL=postgresql+asyncpg://postgres:password123@localhost:5432/LaModa
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_FROM=your-email@gmail.com
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
MAIL_STARTTLS=true
MAIL_SSL_TLS=false
USE_CREDENTIALS=true
```

#### 6. Migratsiyalarni ishga tushirish
```bash
alembic upgrade head
```

#### 7. Projectni ishga tushirish
```bash
uvicorn app.main:app --reload
```

---

## 📊 API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Tizimga kirish
- `POST /api/v1/auth/register` - Ro'yxatdan o'tish
- `POST /api/v1/auth/refresh` - Token yangilash

### Users
- `GET /api/v1/users/me` - Joriy foydalanuvchi ma'lumotlari
- `PUT /api/v1/users/me` - Foydalanuvchi ma'lumotlarini yangilash

### Brands
- `GET /api/v1/brands/` - Barcha brendlar
- `POST /api/v1/brands/` - Yangi brend qo'shish
- `GET /api/v1/brands/{id}` - Brend ma'lumotlari
- `PUT /api/v1/brands/{id}` - Brend ma'lumotlarini yangilash
- `DELETE /api/v1/brands/{id}` - Brendni o'chirish

### Products
- `GET /api/v1/products/` - Barcha mahsulotlar
- `POST /api/v1/products/` - Yangi mahsulot qo'shish
- `GET /api/v1/products/{id}` - Mahsulot ma'lumotlari
- `PUT /api/v1/products/{id}` - Mahsulot ma'lumotlarini yangilash
- `DELETE /api/v1/products/{id}` - Mahsulotni o'chirish

### Orders
- `GET /api/v1/orders/` - Barcha buyurtmalar
- `POST /api/v1/orders/` - Yangi buyurtma yaratish
- `GET /api/v1/orders/{id}` - Buyurtma ma'lumotlari
- `PUT /api/v1/orders/{id}` - Buyurtma holatini yangilash

---

## 🔧 Docker komandalari

```bash
# Konteynerlarni ishga tushirish
docker compose up -d

# Konteynerlarni to'xtatish
docker compose down

# Loglarni ko'rish
docker compose logs -f

# Konteyner ichiga kirish
docker compose exec backend bash
docker compose exec db psql -U postgres -d LaModa

# Konteynerlarni qayta build qilish
docker compose up --build

# Barcha konteynerlar va volumelarni o'chirish
docker compose down -v
```

---

## 🗄️ Database

### Docker orqali
- **Host**: localhost
- **Port**: 5433
- **Database**: LaModa
- **Username**: postgres
- **Password**: password123

### Local PostgreSQL
- **Host**: localhost
- **Port**: 5432
- **Database**: LaModa
- **Username**: postgres
- **Password**: password123

---

## 🚨 Muhim eslatmalar

1. **Docker tavsiya etiladi** - Eng oson va ishonchli usul
2. **Environment variables** - `.env` faylini to'g'ri sozlash muhim
3. **Database migrations** - Docker orqali avtomatik ishga tushadi
4. **API Documentation** - http://localhost:8000/docs manzilida mavjud

---

## 📝 License

Bu loyiha MIT litsenziyasi ostida tarqatiladi.


