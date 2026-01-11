class Product:
    def init(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def is_in_stock(self) -> bool:
        """Проверяет наличие товара на складе."""
        return self.quantity > 0

    def str(self) -> str:
        return f"{self.name}: {self.price} руб. (на складе: {self.quantity})"