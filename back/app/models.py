"""Таблицы базы данных: пользователи, товары, корзина."""

from sqlalchemy import Float, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255))  # сам пароль не хранится


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(30))  # артикул, в корзине макета: #25139526913984
    name: Mapped[str] = mapped_column(String(200), index=True)
    brand: Mapped[str] = mapped_column(String(50), index=True)
    category: Mapped[str] = mapped_column(String(50), index=True)  # Smartphones, Headphones, Smart Watches, Cameras, Computers
    price: Mapped[float] = mapped_column(Float, index=True)
    image: Mapped[str] = mapped_column(String(500))
    description: Mapped[str] = mapped_column(Text)
    color: Mapped[str] = mapped_column(String(50))
    rating: Mapped[float] = mapped_column(Float, index=True)  # 0..5

    # Характеристики из фильтров макета. У наушников и часов часть полей пустая (null)
    memory: Mapped[str | None] = mapped_column(String(20), default=None, index=True)  # "128GB", "1TB"
    battery_capacity: Mapped[int | None] = mapped_column(default=None)  # мА·ч
    screen_type: Mapped[str | None] = mapped_column(String(30), default=None)  # OLED, AMOLED, IPS
    screen_diagonal: Mapped[float | None] = mapped_column(Float, default=None)  # дюймы
    protection_class: Mapped[str | None] = mapped_column(String(20), default=None)  # IP68


class CartItem(Base):
    __tablename__ = "cart_items"
    # Один товар у пользователя — одна строка (дальше растёт quantity)
    __table_args__ = (UniqueConstraint("user_id", "product_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(default=1)

    product: Mapped[Product] = relationship(lazy="joined")

    @property
    def line_total(self) -> float:
        return round(self.product.price * self.quantity, 2)
