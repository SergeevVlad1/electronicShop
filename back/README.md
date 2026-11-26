# cyber — бэкенд магазина электроники

Учебный бэкенд на FastAPI для макета «E-Store (cyber)».
Что умеет: **каталог** (пагинация + фильтры + сортировка), **регистрация и вход** (возвращают `accessToken`), **корзина** (CRUD).

## Запуск (одна команда)

Нужен **Python 3.10+** (проверить: `python3 --version`).

| Система | Команда (из папки `electronics-shop`) |
|---------|---------------------------------------|
| macOS / Linux | `./run.sh` |
| Windows | `run.bat` |

Скрипт сам создаст виртуальное окружение, поставит зависимости и запустит сервер.
Первый запуск занимает минуту, дальше — секунды.

Когда увидите `Application startup complete` — готово:

- Сервер: <http://localhost:8001>
- **Swagger (документация, где можно нажимать кнопки): <http://localhost:8001/docs>**

Порт **8001**, поэтому этот бэкенд можно запускать одновременно с магазином одежды (порт 8000).
Остановить сервер: `Ctrl + C`.

<details>
<summary>Если скрипт не подошёл — запуск руками</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```
</details>

Каталог (35 товаров) создаётся сам при первом запуске. База — файл `shop.db`.
Порядок товаров — как в макете Figma: `id` 1–9 — страница каталога, 10–17 — блок New Arrival на главной (названия и цены дословно, поэтому в каталоге есть повторы, как в макете). `id` 18–20 — варианты из мока разработчика, 21–35 — добавлены, чтобы работали фильтры по бренду и характеристикам.
**Хотите чистую базу** — остановите сервер, удалите `shop.db`, запустите снова.

## Проверка за 1 минуту в Swagger

1. Откройте <http://localhost:8001/docs>.
2. `GET /products` → **Try it out → Execute** — увидите карточки.
3. `POST /auth/register` → вставьте `{"email": "me@test.com", "password": "123456", "name": "Никита"}` → Execute → скопируйте `accessToken` из ответа.
4. Нажмите **Authorize** (справа вверху), вставьте токен → **Authorize**.
5. `POST /cart/items` → `{"productId": 1, "quantity": 2}` → в ответе будет корзина.

## Какие поля есть в бэке

В JSON все поля пишутся в **camelCase** (`accessToken`, `batteryCapacity`).

### Пользователь (user)

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | number | id пользователя |
| `email` | string | Уникальный (регистр не важен: `A@b.co` = `a@b.co`) |
| `name` | string | Имя |
| `password` | string | **Только при регистрации/входе**, минимум 6 символов. В базе хранится хеш, в ответах пароля нет |

### Карточка товара (product)

Поля из ваших текущих карточек (`id`, `name`, `brand`, `price`, `image`, `memory`) сохранены — добавлены поля из фильтров и корзины макета.

| Поле | Тип | Пример | Описание |
|------|-----|--------|----------|
| `id` | number | `1` | |
| `sku` | string | `"#25139526913984"` | Артикул (показывается в корзине макета) |
| `name` | string | `"Apple iPhone 14 Pro 512GB Gold"` | Название |
| `brand` | string | `"Apple"` | Бренд (фильтр Brand) |
| `category` | string | `"Smartphones"` | `Smartphones`, `Headphones`, `Smart Watches`, `Cameras`, `Computers` |
| `price` | number | `1437` | Цена числом (знак `$` рисует фронтенд) |
| `image` | string | `"1"` | Номер товара = имя файла `static/images/1.png` (см. «Картинки»; у `id` 10+ файла пока нет) |
| `description` | string | | Описание |
| `color` | string | `"Gold"` | Цвет |
| `rating` | number | `4.8` | От 0 до 5 |
| `memory` | string \| null | `"512GB"` | Встроенная память: `128GB`, `256GB`, `512GB`, `1TB` |
| `batteryCapacity` | number \| null | `3200` | Батарея, мА·ч (фильтр Battery capacity) |
| `screenType` | string \| null | `"OLED"` | `OLED`, `AMOLED`, `IPS` (фильтр Screen type) |
| `screenDiagonal` | number \| null | `6.1` | Диагональ, дюймы (фильтр Screen diagonal) |
| `protectionClass` | string \| null | `"IP68"` | Класс защиты (фильтр Protection class) |

> У наушников и часов `memory`, `batteryCapacity`, `screenType`, `screenDiagonal`, `protectionClass` равны `null` — фронтенд должен это учитывать.
>

### Позиция корзины (cartItem)

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | number | id **строки корзины** — его используют в `PATCH` и `DELETE` (не путать с `productId`) |
| `productId` | number | id товара |
| `quantity` | number | Количество, 1–99 |
| `lineTotal` | number | `price × quantity` |
| `product` | object | Вся карточка товара (чтобы рисовать корзину без лишних запросов) |

Корзина целиком (`cart`):

| Поле | Описание |
|------|----------|
| `items` | Массив позиций |
| `itemsCount` | Сумма `quantity` — число в значке корзины |
| `subtotal` | Сумма цен товаров (Subtotal) |
| `estimatedTax` | 50, для пустой корзины 0 (Estimated Tax) |
| `shipping` | 29, для пустой корзины 0 (Estimated shipping & Handling) |
| `total` | `subtotal + estimatedTax + shipping` (Total) |

## Эндпоинты

🔒 — нужен заголовок `Authorization: Bearer <accessToken>`.

| Метод | Адрес | Что делает |
|-------|-------|-----------|
| `POST` | `/auth/register` | Регистрация → `accessToken` |
| `POST` | `/auth/login` | Вход → `accessToken` |
| `GET` | `/auth/me` 🔒 | Кто я (проверить токен) |
| `GET` | `/products` | Карточки: пагинация + фильтры + сортировка |
| `GET` | `/products/{id}` | Один товар |
| `GET` | `/cart` 🔒 | Моя корзина |
| `POST` | `/cart/items` 🔒 | Добавить товар (уже есть в корзине → вырастет `quantity`) |
| `PATCH` | `/cart/items/{id}` 🔒 | Изменить количество |
| `DELETE` | `/cart/items/{id}` 🔒 | Убрать позицию |
| `DELETE` | `/cart` 🔒 | Очистить корзину |

Каждый метод корзины возвращает **корзину целиком** — просто положите ответ в состояние.

### Регистрация и вход

```jsonc
// POST /auth/register   (вход: POST /auth/login — то же, но без name)
{ "email": "me@test.com", "password": "123456", "name": "Никита" }

// Ответ 201 (для login — 200)
{
  "accessToken": "eyJhbGciOi...",
  "tokenType": "bearer",
  "user": { "id": 1, "email": "me@test.com", "name": "Никита" }
}
```

Токен живёт 24 часа. Методы с 🔒 принимают его в заголовке `Authorization: Bearer <accessToken>`.

### Каталог: `GET /products`

Все параметры необязательные. Списки передаются повторением параметра: `?brand=Apple&brand=Samsung`.

| Параметр | По умолчанию | Описание |
|----------|--------------|----------|
| `page` | `1` | Номер страницы (с 1) |
| `limit` | `9` | Карточек на странице (1–100) |
| `search` | — | Поиск по названию |
| `brand` | — | `Apple`, `Samsung`, `Xiaomi`… (можно несколько) |
| `category` | — | `Smartphones`, `Headphones`, `Smart Watches`, `Cameras`, `Computers` |
| `memory` | — | `128GB`, `256GB`, `512GB`, `1TB` |
| `screenType` | — | `OLED`, `AMOLED`, `IPS` |
| `protectionClass` | — | `IP68`, `IP67`… |
| `minPrice`, `maxPrice` | — | Диапазон цены |
| `minBattery`, `maxBattery` | — | Диапазон батареи, мА·ч |
| `minDiagonal`, `maxDiagonal` | — | Диапазон диагонали, дюймы |
| `sortBy` | `rating` | `rating`, `price`, `name` |
| `order` | `desc` | `asc` — по возрастанию, `desc` — по убыванию |

Фильтры комбинируются через **И** (бренд **и** память **и** цена), значения внутри одного фильтра — через **ИЛИ**.

**Допустимые значения для панели фильтров** (пишите в HTML как есть, с учётом регистра):

| Фильтр | Значения |
|--------|----------|
| `brand` | `Apple`, `Honor`, `Motorola`, `Nokia`, `OPPO`, `Poco`, `Realme`, `Samsung`, `Sony`, `Xiaomi` |
| `category` | `Smartphones`, `Headphones`, `Smart Watches`, `Cameras`, `Computers` |
| `memory` | `128GB`, `256GB`, `512GB`, `1TB` |
| `screenType` | `OLED`, `AMOLED`, `IPS` |
| `protectionClass` | `IP52`, `IP53`, `IP54`, `IP67`, `IP68`, `IPX8` |
| `minPrice` / `maxPrice` | цены лежат в диапазоне от 199 до 1600 |
| `minBattery` / `maxBattery` | батарея от 2438 до 5100 мА·ч (только у смартфонов) |
| `minDiagonal` / `maxDiagonal` | диагональ от 5.4 до 6.81 дюйма (только у смартфонов) |

Ответ:

```jsonc
{
  "items": [ { /* карточка товара */ } ],
  "total": 28,      // всего товаров под фильтры
  "page": 1,
  "limit": 9,
  "pages": 4        // всего страниц
}
```

Пример (Apple с памятью 256GB или 512GB, дешёвые сверху):

```
GET /products?brand=Apple&memory=256GB&memory=512GB&sortBy=price&order=asc
```

### Ошибки

Ответ с ошибкой всегда такой: `{"detail": "понятный текст"}`.

| Код | Когда |
|-----|-------|
| `401` | Нет токена / токен неверный или просрочен / неверный email или пароль при входе |
| `404` | Нет такого товара или позиции корзины |
| `409` | Email уже занят (регистрация) |
| `422` | Данные не прошли проверку: пароль короче 6 символов, плохой email, `quantity` вне 1–99, неизвестное значение `sortBy` |

CORS открыт для любых адресов — фронтенд с `localhost:5173` и т. п. сможет ходить к бэку.

## Картинки

В `image` лежит номер товара (`"1"`, `"2"`, …). Это же имя файла в `static/images/`, поэтому картинка товара доступна по адресу:

```
http://localhost:8001/static/images/{image}.png
```

**Что уже есть.** Файлы `1.png` – `9.png` — первые 9 товаров, как на странице каталога макета. У остальных (`10`–`35`) файлов пока нет: бэк отвечает на них `404`, поэтому на фронте нужна запасная картинка. Какие товары с картинкой, а какие без — в таблице [IMAGES.md](IMAGES.md) (колонка «Картинка»).

Пример для фронтенда:

```tsx
const IMAGE_BASE_URL = "http://localhost:8001/static/images";

<img
  src={`${IMAGE_BASE_URL}/${product.image}.png`}
  alt={product.name}
  onError={(e) => (e.currentTarget.src = "/placeholder.png")} // файла нет → запасная картинка
/>
```

**Как добавить свою картинку.** Положите `N.png` в `static/images/`, где `N` — значение `image` нужного товара. Перезапускать сервер не нужно. Формат — PNG (с другим расширением придётся менять ссылку на фронтенде).

Одно фото можно использовать для нескольких вариантов модели — сохраните файл под каждым номером. В макете так и сделано: `1` и `5`, `2` и `3`, `4` и `9` — одинаковые картинки. У товара `4` в макете подпись «Gold», а на картинке серебристый iPhone — это неточность макета.

Таблица `IMAGES.md` собирается из базы. Если поменяли товары в `app/seed.py` или добавили файлы, обновите её: `python -m app.images_table > IMAGES.md`.

## Из чего состоит проект

```
electronics-shop/
├── run.sh / run.bat      запуск одной командой
├── requirements.txt      зависимости
├── static/images/        картинки товаров: 1.png, 2.png, …
├── IMAGES.md             какая картинка к какому товару
└── app/
    ├── main.py           сборка приложения, CORS, роутеры
    ├── models.py         таблицы БД (User, Product, CartItem)
    ├── schemas.py        формат запросов и ответов (камелкейс)
    ├── seed.py           стартовые товары (порядок как в макете)
    ├── images_table.py   собирает IMAGES.md из базы
    ├── security.py       хеш пароля и JWT
    ├── deps.py           «кто сейчас авторизован»
    └── routers/          auth.py · products.py · cart.py
```

Хотите добавить поле товару? Три места: колонка в `models.py` → поле в `ProductOut` в `schemas.py` → значение в `seed.py` (и удалить `shop.db`).
