# LaModa — API Hujjatlari

Base URL: `http://localhost:8000/api/v1/`
Autentifikatsiya: `Authorization: Bearer <access_token>` (JWT)
Interaktiv hujjatlar: `/docs` (Swagger), `/redoc` (ReDoc)

---

## 1. Auth — `/auth`

| Method | Endpoint | Tavsif |
|---|---|---|
| POST | `/auth/register` | Yangi foydalanuvchini ro'yxatdan o'tkazish (email, telefon, parol). Muvaffaqiyatli bo'lsa, email orqali tasdiqlash havolasi yuboriladi |
| GET | `/auth/confirm?token=<token>` | Email orqali yuborilgan tokenni tasdiqlab, hisobni faollashtirish (`is_active = True`) |
| POST | `/auth/login` | Email + parol orqali login, JWT access token qaytaradi |

## 2. Users — `/users`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/users/` | Barcha foydalanuvchilar ro'yxati |
| GET | `/users/{user_id}` | Foydalanuvchi tafsiloti |
| PUT | `/users/{user_id}` | Foydalanuvchi ma'lumotlarini yangilash |
| DELETE | `/users/{user_id}` | Foydalanuvchini o'chirish |

## 3. Admin — `/admin`

| Method | Endpoint | Tavsif | Ruxsat |
|---|---|---|---|
| GET | `/admin/users` | Barcha foydalanuvchilar ro'yxati | `admin`, `superadmin` |
| DELETE | `/admin/users/{user_id}` | Foydalanuvchini o'chirish | faqat `superadmin` |

## 4. Superadmin — `/superadmin`

| Method | Endpoint | Tavsif | Ruxsat |
|---|---|---|---|
| POST | `/superadmin/create-admin` | Yangi `admin` roli bilan foydalanuvchi yaratish | faqat `superadmin` |

## 5. Brands — `/brands`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/brands/` | Barcha brendlar ro'yxati |
| GET | `/brands/{brand_id}` | Brend tafsiloti |
| POST | `/brands/` | Yangi brend yaratish (name, description, billz_id) |
| PUT | `/brands/{brand_id}` | Brendni tahrirlash |
| DELETE | `/brands/{brand_id}` | Brendni o'chirish |

## 6. Branches — `/branches`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/branches/` | Barcha filiallar ro'yxati |
| GET | `/branches/{branch_id}` | Filial tafsiloti |
| POST | `/branches/` | Yangi filial yaratish (brand_id, address, phone) |
| PUT | `/branches/{branch_id}` | Filialni tahrirlash |
| DELETE | `/branches/{branch_id}` | Filialni o'chirish |

## 7. Categories — `/categories`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/categories/` | Barcha kategoriyalar |
| GET | `/categories/{category_id}` | Kategoriya tafsiloti |
| POST | `/categories/` | Yangi kategoriya yaratish |
| PUT | `/categories/{category_id}` | Kategoriyani tahrirlash |
| DELETE | `/categories/{category_id}` | Kategoriyani o'chirish |

## 8. Products — `/products`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/products/` | Barcha mahsulotlar ro'yxati |
| GET | `/products/{product_id}` | Mahsulot tafsiloti |
| POST | `/products/` | Yangi mahsulot yaratish (brand_id, category_id, name, description, price) |
| PUT | `/products/{product_id}` | Mahsulotni tahrirlash |
| DELETE | `/products/{product_id}` | Mahsulotni o'chirish |

## 9. Product Sizes — `/product_sizes`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/product_sizes/` | Barcha mahsulot o'lchamlari |
| GET | `/product_sizes/{product_size_id}` | O'lcham tafsiloti |
| POST | `/product_sizes/` | Mahsulotga yangi o'lcham/qoldiq qo'shish (product_id, size, stock) |
| PUT | `/product_sizes/{product_size_id}` | O'lcham/qoldiqni yangilash |
| DELETE | `/product_sizes/{product_size_id}` | O'lchamni o'chirish |

## 10. Orders — `/orders`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/orders/` | Barcha buyurtmalar ro'yxati |
| GET | `/orders/{order_id}` | Buyurtma tafsiloti |
| POST | `/orders/` | Yangi buyurtma yaratish (user_id, status, total_price) |
| PUT | `/orders/{order_id}` | Buyurtma holatini/ma'lumotlarini yangilash |
| DELETE | `/orders/{order_id}` | Buyurtmani o'chirish |

## 11. Order Items — `/order_items`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/order_items/` | Barcha buyurtma tarkibi elementlari |
| GET | `/order_items/{order_item_id}` | Element tafsiloti |
| POST | `/order_items/` | Buyurtmaga mahsulot qo'shish (order_id, product_id, quantity, price) |
| PUT | `/order_items/{order_item_id}` | Elementni yangilash |
| DELETE | `/order_items/{order_item_id}` | Elementni o'chirish |

## 12. Delivery — `/delivery`

| Method | Endpoint | Tavsif |
|---|---|---|
| GET | `/delivery/` | Barcha yetkazib berish yozuvlari |
| GET | `/delivery/{delivery_id}` | Yetkazib berish tafsiloti |
| POST | `/delivery/` | Buyurtma uchun yetkazib berish yaratish (order_id, provider, status, tracking_id) |
| PUT | `/delivery/{delivery_id}` | Yetkazib berish holatini yangilash |
| DELETE | `/delivery/{delivery_id}` | Yozuvni o'chirish |

---

## Autentifikatsiya oqimi

1. `POST /api/v1/auth/register` → hisob yaratiladi (`is_active = False`), email orqali tasdiqlash havolasi yuboriladi
2. `GET /api/v1/auth/confirm?token=<token>` → hisob faollashtiriladi (`is_active = True`)
3. `POST /api/v1/auth/login` → email + parol asosida JWT `access_token` qaytariladi
4. Himoyalangan endpointlarga so'rov: `Authorization: Bearer <access_token>` header bilan

## Rol asosidagi cheklovlar (RBAC)

| Dependency (`app/core/dependencies.py`) | Talab qilinadigan rol |
|---|---|
| `get_current_active_user` | Har qanday faol (`is_active=True`) foydalanuvchi |
| `get_current_active_admin` | `admin` yoki `root_admin` |
| `get_current_active_brand_manager` | `brand_manager`, `admin` yoki `root_admin` |
| `get_current_active_superuser` | `is_superuser=True` bo'lgan foydalanuvchi |

`/admin/*` va `/superadmin/*` endpointlari ichida rol tekshiruvi to'g'ridan-to'g'ri `current_user.role` orqali ham amalga oshiriladi (masalan faqat `superadmin` foydalanuvchini o'chira oladi).