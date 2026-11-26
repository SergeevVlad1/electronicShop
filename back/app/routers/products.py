"""Каталог: список карточек с пагинацией, фильтрацией и сортировкой."""

from math import ceil
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Product
from ..schemas import ProductOut, ProductPage

router = APIRouter(prefix="/products", tags=["Товары"])

SORT_COLUMNS = {
    "rating": Product.rating,  # «By rating» из макета
    "price": Product.price,
    "name": Product.name,
}


@router.get("", response_model=ProductPage)
def list_products(
    # пагинация
    page: int = Query(1, ge=1, description="Номер страницы, с 1"),
    limit: int = Query(9, ge=1, le=100, description="Сколько карточек на странице"),
    # фильтры (списки передаются повторением параметра: ?brand=Apple&brand=Samsung)
    search: str | None = Query(None, description="Поиск по названию"),
    brand: list[str] | None = Query(None, description="Apple, Samsung, Xiaomi ..."),
    category: list[str] | None = Query(None, description="Smartphones, Headphones, Smart Watches, Cameras, Computers"),
    memory: list[str] | None = Query(None, description="128GB, 256GB, 512GB, 1TB ..."),
    screen_type: list[str] | None = Query(None, alias="screenType", description="OLED, AMOLED, IPS"),
    protection_class: list[str] | None = Query(None, alias="protectionClass", description="IP68, IP67 ..."),
    min_price: float | None = Query(None, ge=0, alias="minPrice"),
    max_price: float | None = Query(None, ge=0, alias="maxPrice"),
    min_battery: int | None = Query(None, ge=0, alias="minBattery", description="Ёмкость батареи, мА·ч"),
    max_battery: int | None = Query(None, ge=0, alias="maxBattery"),
    min_diagonal: float | None = Query(None, ge=0, alias="minDiagonal", description="Диагональ экрана, дюймы"),
    max_diagonal: float | None = Query(None, ge=0, alias="maxDiagonal"),
    # сортировка
    sort_by: Literal["rating", "price", "name"] = Query("rating", alias="sortBy"),
    order: Literal["asc", "desc"] = Query("desc"),
    db: Session = Depends(get_db),
):
    stmt = select(Product)

    if search:
        stmt = stmt.where(Product.name.icontains(search, autoescape=True))
    if brand:
        stmt = stmt.where(Product.brand.in_(brand))
    if category:
        stmt = stmt.where(Product.category.in_(category))
    if memory:
        stmt = stmt.where(Product.memory.in_(memory))
    if screen_type:
        stmt = stmt.where(Product.screen_type.in_(screen_type))
    if protection_class:
        stmt = stmt.where(Product.protection_class.in_(protection_class))
    if min_price is not None:
        stmt = stmt.where(Product.price >= min_price)
    if max_price is not None:
        stmt = stmt.where(Product.price <= max_price)
    if min_battery is not None:
        stmt = stmt.where(Product.battery_capacity >= min_battery)
    if max_battery is not None:
        stmt = stmt.where(Product.battery_capacity <= max_battery)
    if min_diagonal is not None:
        stmt = stmt.where(Product.screen_diagonal >= min_diagonal)
    if max_diagonal is not None:
        stmt = stmt.where(Product.screen_diagonal <= max_diagonal)

    # total считаем по тем же фильтрам, но без пагинации
    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0

    column = SORT_COLUMNS[sort_by]
    primary_order = column.asc() if order == "asc" else column.desc()
    # Product.id — второй ключ, чтобы порядок был стабильным и карточки не «прыгали» между страницами
    items = db.scalars(
        stmt.order_by(primary_order, Product.id).offset((page - 1) * limit).limit(limit)
    ).all()

    return ProductPage(
        items=[ProductOut.model_validate(p) for p in items],
        total=total,
        page=page,
        limit=limit,
        pages=ceil(total / limit),
    )


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if product is None:
        raise HTTPException(404, "Товар не найден")
    return product
