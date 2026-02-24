from typing import Optional


class Phone:
    def __init__(
        self,
        brand: str,
        model: str,
        price: float,
        color: str,
        storage_gb: int,
        is_in_stock: bool
    ) -> None:
        self.brand: str = brand
        self.model: str = model
        self.price: float = price
        self.color: str = color
        self.storage_gb: int = storage_gb
        self.is_in_stock: bool = is_in_stock

    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Скидка должна быть в диапазоне 0-100")
        discount_amount = self.price * discount_percent / 100
        self.price -= discount_amount

    def check_availability(self) -> str:
        return "В наличии" if self.is_in_stock else "Нет в наличии"

    def __str__(self) -> str:
        availability = self.check_availability()
        return (f"Телефон: {self.get_full_name()}\n"
                f"Цена: {self.price:.2f} руб.\n"
                f"Цвет: {self.color}\n"
                f"Память: {self.storage_gb} ГБ\n"
                f"Статус: {availability}")
                