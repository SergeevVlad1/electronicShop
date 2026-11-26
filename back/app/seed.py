"""Стартовые товары. Заполняются один раз, когда таблица products пустая.

Порядок товаров = порядок в макете Figma (E Store): сначала карточки со страницы каталога (Products Page),
затем карточки с главной (Home, блок New Arrival). Названия и цены взяты из макета дословно.
Дальше идут товары из мока разработчика, которых нет в макете, и в конце — придуманные,
чтобы работали фильтры бренда и характеристик из макета (Samsung, Xiaomi, Poco и т. д.).

В image лежит просто номер товара ("1", "2", ...): бэк картинки не отдаёт,
путь к файлу студенты подставляют у себя на фронтенде, например f"/img/{image}.png".
Какой номер какому товару соответствует — см. IMAGES.md (python -m app.images_table > IMAGES.md).
"""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .models import Product


def _phone(name, brand, price, memory, color, rating, battery, screen, diagonal, ip):
    """Смартфон: все характеристики из фильтров макета заполнены."""
    return (name, brand, "Smartphones", price, color, rating, memory, battery, screen, diagonal, ip)


def _gadget(name, brand, category, price, color, rating, memory=None):
    """Не смартфон (наушники, часы, камера, планшет): экран, батарея и защита — null."""
    return (name, brand, category, price, color, rating, memory, None, None, None, None)


# (название, бренд, категория, цена, цвет, рейтинг, память, батарея мА·ч, тип экрана, диагональ, защита)
PRODUCTS = [
    # --- Макет, страница каталога (Products Page): 9 карточек по порядку, названия и цены как нарисованы ---
    _phone("Apple iPhone 14 Pro 512GB Gold (MQ233)", "Apple", 1437, "512GB", "Gold", 4.8, 3200, "OLED", 6.1, "IP68"),
    _phone("Apple iPhone 11 128GB White (MQ233)", "Apple", 510, "128GB", "White", 4.5, 3110, "IPS", 6.1, "IP68"),
    _phone("Apple iPhone 11 128GB White (MQ233)", "Apple", 550, "128GB", "White", 4.4, 3110, "IPS", 6.1, "IP68"),
    _phone("Apple iPhone 14 Pro 1TB Gold (MQ2V3)", "Apple", 1499, "1TB", "Gold", 4.9, 3200, "OLED", 6.1, "IP68"),
    _phone("Apple iPhone 14 Pro 1TB Gold (MQ2V3)", "Apple", 1399, "1TB", "Gold", 4.7, 3200, "OLED", 6.1, "IP68"),
    _phone("Apple iPhone 14 Pro 128GB Deep Purple (MQ0G3)", "Apple", 1600, "128GB", "Deep Purple", 4.8, 3200, "OLED", 6.1, "IP68"),
    _phone("Apple iPhone 13 mini 128GB Pink (MLK23)", "Apple", 850, "128GB", "Pink", 4.3, 2438, "OLED", 5.4, "IP68"),
    _phone("Apple iPhone 14 Pro 256GB Space Black (MQ0T3)", "Apple", 1399, "256GB", "Space Black", 4.7, 3200, "OLED", 6.1, "IP68"),
    _phone("Apple iPhone 14 Pro 256GB Silver (MQ103)", "Apple", 1399, "256GB", "Silver", 4.6, 3200, "OLED", 6.1, "IP68"),
    # --- Макет, главная (Home, New Arrival): 8 карточек по порядку ---
    _phone("Apple iPhone 14 Pro Max 128GB Deep Purple", "Apple", 900, "128GB", "Deep Purple", 4.8, 4323, "OLED", 6.7, "IP68"),
    _gadget("Blackmagic Pocket Cinema Camera 6k", "Blackmagic", "Cameras", 2535, "Black", 4.6),
    _gadget("Apple Watch Series 9 GPS 41mm Starlight Aluminium", "Apple", "Smart Watches", 399, "Starlight", 4.8),
    _gadget("AirPods Max Silver Starlight Aluminium", "Apple", "Headphones", 549, "Silver", 4.8),
    _gadget("Samsung Galaxy Watch6 Classic 47mm Black", "Samsung", "Smart Watches", 369, "Black", 4.4),
    _phone("Galaxy Z Fold5 Unlocked | 256GB | Phantom Black", "Samsung", 1799, "256GB", "Black", 4.6, 4400, "AMOLED", 7.6, "IPX8"),
    _gadget("Galaxy Buds FE Graphite", "Samsung", "Headphones", 99.99, "Graphite", 4.3),
    _gadget('Apple iPad 9 10.2" 64GB Wi-Fi Silver (MK2L3) 2021', "Apple", "Computers", 398, "Silver", 4.7, "64GB"),
    # --- Мок разработчика, которого нет в макете (варианты тех же моделей) ---
    _phone("Apple iPhone 14 Pro Max 256GB Deep Purple", "Apple", 1499, "256GB", "Deep Purple", 4.8, 4323, "OLED", 6.7, "IP68"),
    _phone("Galaxy Z Fold5 Unlocked | 512GB | Phantom Black", "Samsung", 1919, "512GB", "Black", 4.6, 4400, "AMOLED", 7.6, "IPX8"),
    _phone("Galaxy Z Fold5 Unlocked | 1TB | Phantom Black", "Samsung", 2159, "1TB", "Black", 4.7, 4400, "AMOLED", 7.6, "IPX8"),
    # --- Придуманные, для фильтров по бренду и характеристикам (сгруппированы по бренду) ---
    _phone("Samsung Galaxy S23 Ultra 256GB Phantom Black", "Samsung", 1199, "256GB", "Black", 4.7, 5000, "AMOLED", 6.8, "IP68"),
    _phone("Samsung Galaxy S23 128GB Green", "Samsung", 799, "128GB", "Green", 4.5, 3900, "AMOLED", 6.1, "IP68"),
    _phone("Samsung Galaxy A54 128GB Violet", "Samsung", 449, "128GB", "Violet", 4.2, 5000, "AMOLED", 6.4, "IP67"),
    _phone("Samsung Galaxy Z Flip4 256GB Bora Purple", "Samsung", 999, "256GB", "Purple", 4.3, 3700, "AMOLED", 6.7, "IPX8"),
    _phone("Xiaomi 13 Pro 256GB Ceramic White", "Xiaomi", 999, "256GB", "White", 4.6, 4820, "AMOLED", 6.73, "IP68"),
    _phone("Xiaomi Redmi Note 12 128GB Blue", "Xiaomi", 249, "128GB", "Blue", 4.1, 5000, "AMOLED", 6.67, "IP53"),
    _phone("Poco F5 256GB Black", "Poco", 399, "256GB", "Black", 4.4, 5000, "AMOLED", 6.67, "IP53"),
    _phone("OPPO Find X5 Pro 256GB Glaze Black", "OPPO", 899, "256GB", "Black", 4.4, 5000, "AMOLED", 6.7, "IP68"),
    _phone("Honor Magic5 Pro 512GB Green", "Honor", 1099, "512GB", "Green", 4.5, 5100, "OLED", 6.81, "IP68"),
    _phone("Motorola Edge 40 256GB Blue", "Motorola", 599, "256GB", "Blue", 4.2, 4400, "OLED", 6.55, "IP68"),
    _phone("Nokia G42 128GB Purple", "Nokia", 229, "128GB", "Purple", 3.9, 5000, "IPS", 6.56, "IP52"),
    _phone("Realme 11 Pro 256GB Beige", "Realme", 379, "256GB", "Beige", 4.2, 5000, "AMOLED", 6.7, "IP54"),
    _gadget("Sony WH-1000XM5 Black", "Sony", "Headphones", 399, "Black", 4.7),
    _gadget("Samsung Galaxy Buds2 Pro", "Samsung", "Headphones", 229, "Graphite", 4.4),
    _gadget("Xiaomi Watch S1 Active", "Xiaomi", "Smart Watches", 199, "Black", 4.0),
]

DESCRIPTIONS = {
    "Smartphones": "Powerful smartphone with a bright display and a camera that shoots great in any light.",
    "Headphones": "Wireless headphones with active noise cancellation and long battery life.",
    "Smart Watches": "Smart watch with health tracking, notifications and a bright always-on display.",
    "Cameras": "Professional camera with a large sensor for sharp, detailed video and photos.",
    "Computers": "Fast and light tablet with a bright display for work, study and entertainment.",
}


def _image(index: int) -> str:
    # Номер товара по порядку: "1", "2", ... Совпадает с id в API (на свежей базе)
    return str(index + 1)


def _sku(index: int) -> str:
    # Похоже на артикул из макета: #25139526913984
    return f"#{25139526913984 + index * 7919}"


def seed(db: Session) -> None:
    if db.scalar(select(func.count(Product.id))):
        return  # уже заполнено

    for index, (name, brand, category, price, color, rating, memory, battery, screen, diagonal, ip) in enumerate(PRODUCTS):
        db.add(
            Product(
                sku=_sku(index), name=name, brand=brand, category=category, price=price,
                image=_image(index), description=DESCRIPTIONS[category], color=color, rating=rating,
                memory=memory, battery_capacity=battery, screen_type=screen, screen_diagonal=diagonal,
                protection_class=ip,
            )
        )
    db.commit()
