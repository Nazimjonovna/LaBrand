# LaModa — Ko'p Brendli Kiyim Do'koni Backend Platformasi

LaModa — O'zbekiston bozori uchun mo'ljallangan **ko'p brendli (multi-brand) onlayn kiyim do'koni** platformasining backend qismi. Loyiha zamonaviy **async Python** stack'ida — **FastAPI + SQLAlchemy (async) + PostgreSQL** asosida qurilgan bo'lib, brendlar, filiallar, mahsulotlar, buyurtmalar va yetkazib berishni boshqarish uchun to'liq REST API taqdim etadi.

## Mundarija

- [Asosiy imkoniyatlar](#asosiy-imkoniyatlar)
- [Texnologiyalar](#texnologiyalar)
- [Arxitektura](#arxitektura)
- [Ma'lumotlar modeli](#malumotlar-modeli)
- [Loyiha tuzilishi](#loyiha-tuzilishi)
- [O'rnatish](#ornatish)
- [Muhit o'zgaruvchilari](#muhit-ozgaruvchilari)
- [API hujjatlari](#api-hujjatlari)
- [Rollar va ruxsatlar](#rollar-va-ruxsatlar)
- [⚠️ Xavfsizlik bo'yicha JIDDIY ogohlantirish](#-xavfsizlik-boyicha-jiddiy-ogohlantirish)
- [Muallif haqida](#muallif-haqida)

## Asosiy imkoniyatlar

- **Autentifikatsiya** — email/parol orqali ro'yxatdan o'tish, JWT access token bilan login, email tasdiqlash (confirmation link) oqimi
- **Rolga asoslangan ruxsatlar (RBAC)** — `client`, `brand_manager`, `admin`, `root_admin`, `superadmin` rollari
- **Brendlar va filiallar** — har bir brend uchun bir nechta do'kon filiali (manzil, telefon) bilan CRUD
- **Kategoriyalar** — mahsulotlarni kategoriyalarga ajratish
- **Mahsulotlar va o'lchamlar** — har bir mahsulot uchun bir nechta o'lcham (size) va shu o'lchamdagi ombordagi qoldiq (stock)
- **Buyurtmalar** — foydalanuvchi buyurtmasi, buyurtma tarkibidagi mahsulotlar (order items), umumiy narx va holat (status)
- **Yetkazib berish (Delivery)** — buyurtmaga bog'langan yetkazib berish provayderi, holati va tracking ID
- **Admin panel API'lari** — foydalanuvchilarni boshqarish, superadmin orqali yangi admin yaratish

## Texnologiyalar

| Qatlam | Texnologiya |
|---|---|
| Backend framework | FastAPI 0.100 (async) |
| ORM | SQLAlchemy 2.0 (async) |
| Ma'lumotlar bazasi | PostgreSQL (`asyncpg` — ilova uchun, `psycopg2` — Alembic uchun) |
| Migratsiyalar | Alembic |
| Autentifikatsiya | JWT (`python-jose`), parolni xeshlash (`passlib` + `bcrypt`) |
| Validatsiya | Pydantic v2, `pydantic-settings` |
| Email | `fastapi-mail` / `aiosmtplib` — ro'yxatdan o'tishda tasdiqlash xati yuborish |
| Konteynerlashtirish | Docker, Docker Compose |
| Test | pytest |

## Arxitektura

Loyiha **layered (qatlamli) arxitektura**da qurilgan — har bir qatlam aniq mas'uliyatga ega:

```
app/
├── api/v1/        ← HTTP endpointlar (router'lar): so'rovni qabul qiladi, validatsiya va javob
├── crud/          ← Ma'lumotlar bazasi bilan ishlash logikasi (Create/Read/Update/Delete)
├── models/        ← SQLAlchemy ORM modellari (baza jadvallari)
├── schemas/       ← Pydantic sxemalari (request/response validatsiyasi)
└── core/          ← Konfiguratsiya, xavfsizlik (JWT, parol xeshlash), DB ulanish, email
```

So'rov oqimi: **Router (`api/v1`) → CRUD qatlami → SQLAlchemy model → PostgreSQL**, javob esa Pydantic `schemas` orqali serializatsiya qilinadi. Bu qatlamlarni ajratish HTTP logikasi, biznes logika va ma'lumotlar bazasi kodini bir-biridan mustaqil qiladi va testlashni osonlashtiradi.

**Autentifikatsiya oqimi**: foydalanuvchi `POST /api/v1/auth/register` orqali ro'yxatdan o'tadi → tasdiqlash havolasi email orqali yuboriladi (`GET /api/v1/auth/confirm`) → `POST /api/v1/auth/login` orqali JWT access token olinadi → keyingi barcha himoyalangan so'rovlarda `Authorization: Bearer <token>` header ishlatiladi.

## Ma'lumotlar modeli

```
User ──< Order ──< OrderItem >── Product >── ProductSize
                │                    │
                └──< Delivery        └── Category, Brand ──< Branch
```

| Model | Asosiy maydonlar |
|---|---|
| **User** | full_name, email, phone, hashed_password, role, is_active, is_superuser |
| **Brand** | name, description, billz_id (tashqi tizim bilan integratsiya uchun) |
| **Branch** | brand_id, address, phone |
| **Category** | name |
| **Product** | brand_id, category_id, name, description, price |
| **ProductSize** | product_id, size, stock |
| **Order** | user_id, status, total_price |
| **OrderItem** | order_id, product_id, quantity, price |
| **Delivery** | order_id, provider, status, tracking_id |

## Loyiha tuzilishi

```
LaBrand/
├── app/
│   ├── main.py              # FastAPI ilovasi va router'larni ulash
│   ├── api/v1/
│   │   ├── auth.py           # Ro'yxatdan o'tish, login, email tasdiqlash
│   │   ├── users.py          # Foydalanuvchi CRUD
│   │   ├── admin.py          # Admin: foydalanuvchilarni boshqarish
│   │   ├── superadmin.py     # Superadmin: yangi admin yaratish
│   │   ├── brands.py         # Brend CRUD
│   │   ├── branches.py       # Filial CRUD
│   │   ├── categories.py     # Kategoriya CRUD
│   │   ├── products.py       # Mahsulot CRUD
│   │   ├── product_sizes.py  # Mahsulot o'lchamlari CRUD
│   │   ├── orders.py         # Buyurtma CRUD
│   │   ├── order_items.py    # Buyurtma tarkibi CRUD
│   │   └── delivery.py       # Yetkazib berish CRUD
│   ├── crud/                 # Har bir model uchun DB operatsiyalari
│   ├── models/models.py       # SQLAlchemy ORM modellari
│   ├── schemas/schemas.py     # Pydantic sxemalari
│   └── core/
│       ├── config.py           # Muhit sozlamalari (pydantic-settings)
│       ├── database.py         # Async DB session
│       ├── security.py         # JWT yaratish/tekshirish, autentifikatsiya
│       ├── tokens.py           # Email tasdiqlash tokenlari
│       ├── email.py            # SMTP orqali xat yuborish
│       └── dependencies.py     # FastAPI Depends (get_db, rol tekshiruvlari)
├── alembic/                 # Baza migratsiyalari
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## O'rnatish

### Docker orqali (tavsiya etiladi)

```bash
git clone <repository-url>
cd LaBrand

# .env faylini yarating (pastdagi bo'limga qarang)

docker compose up --build
```

Ishga tushgach:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **PostgreSQL** (Docker ichida): `localhost:5433`

### Local development (Docker'siz)

```bash
python3.11 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

# PostgreSQL'da "LaModa" nomli baza yarating, .env faylini sozlang

alembic upgrade head
uvicorn app.main:app --reload
```

## Muhit o'zgaruvchilari

`.env.example` asosida `.env` fayl yarating:

```env
DATABASE_URL=postgresql+asyncpg://<DB_USER>:<DB_PASSWORD>@<DB_HOST>/<DB_NAME>

MAIL_USERNAME=<your_email@gmail.com>
MAIL_PASSWORD=<your_email_password>
MAIL_FROM=<sender_email@gmail.com>
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
MAIL_STARTTLS=True
MAIL_SSL_TLS=False

ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
SECRET_KEY=<your_secret_key>
ALGORITHM=HS256
```

> `app/core/config.py` faylida bu qiymatlar uchun standart (fallback) qiymatlar ham bor (masalan `SECRET_KEY: str = "changeme"`, baza paroli `password123`). Bular faqat local test uchun; production'da albatta `.env` orqali kuchli va noyob qiymatlar bilan almashtirilishi shart.

## API hujjatlari

Barcha endpointlar `api/v1/` prefiksi ostida. To'liq va batafsil ro'yxat: **`API_DOCUMENTATION.md`**

Interaktiv hujjatlar: `/docs` (Swagger) va `/redoc` (ReDoc) — FastAPI tomonidan avtomatik generatsiya qilinadi.

Qisqacha:

| Modul | Prefiks | Nima uchun |
|---|---|---|
| Auth | `/api/v1/auth` | Ro'yxatdan o'tish, login, email tasdiqlash |
| Users | `/api/v1/users` | Foydalanuvchi CRUD |
| Admin | `/api/v1/admin` | Foydalanuvchilarni ro'yxat qilish/o'chirish (admin/superadmin) |
| Superadmin | `/api/v1/superadmin` | Yangi admin yaratish (faqat superadmin) |
| Brands | `/api/v1/brands` | Brend CRUD |
| Branches | `/api/v1/branches` | Filial CRUD |
| Categories | `/api/v1/categories` | Kategoriya CRUD |
| Products | `/api/v1/products` | Mahsulot CRUD |
| Product Sizes | `/api/v1/product_sizes` | Mahsulot o'lchami/qoldiq CRUD |
| Orders | `/api/v1/orders` | Buyurtma CRUD |
| Order Items | `/api/v1/order_items` | Buyurtma tarkibi CRUD |
| Delivery | `/api/v1/delivery` | Yetkazib berish CRUD |

## Rollar va ruxsatlar

| Rol | Tavsif |
|---|---|
| `client` | Oddiy xaridor — ro'yxatdan o'tgan standart foydalanuvchi |
| `brand_manager` | Brend/mahsulotlarni boshqarish huquqiga ega |
| `admin`, `root_admin` | Foydalanuvchilar ro'yxatini ko'rish, boshqaruv huquqlari |
| `superadmin` | Eng yuqori daraja — yangi admin yaratish va foydalanuvchini o'chirish huquqi |

Ruxsatlar `app/core/dependencies.py` dagi `get_current_active_user`, `get_current_active_admin`, `get_current_active_superuser`, `get_current_active_brand_manager` FastAPI dependency'lari orqali tekshiriladi.



## Muallif haqida

Ushbu loyiha men tomonimdan zamonaviy async Python backend arxitekturasini amalda qo'llash tajribasi sifatida ishlab chiqilgan bo'lib, quyidagi ko'nikmalarni namoyish etadi:

- FastAPI va SQLAlchemy (async) asosida yuqori unumdorlikka ega REST API qurish
- Qatlamli arxitektura (router → CRUD → model → schema) bo'yicha kodni tuzish
- JWT autentifikatsiya va rolga asoslangan ruxsatlar tizimini (RBAC) loyihalash
- Alembic orqali ma'lumotlar bazasi migratsiyalarini boshqarish
- Email orqali hisobni tasdiqlash oqimini amalga oshirish
- Docker va Docker Compose yordamida ilovani konteynerlashtirish