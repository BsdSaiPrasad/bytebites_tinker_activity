"""ByteBites core data models: Customer, MenuItem, Menu, Order."""


class MenuItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

    def __repr__(self):
        return f"MenuItem({self.name!r}, ${self.price:.2f}, {self.category!r}, rating={self.popularity_rating})"


class Customer:
    def __init__(self, name: str):
        self.name = name
        self.purchase_history: list = []  # list of Order objects

    def add_order(self, order) -> None:
        self.purchase_history.append(order)

    def verify(self) -> bool:
        return bool(self.name) and len(self.purchase_history) > 0

    def __repr__(self):
        return f"Customer({self.name!r}, orders={len(self.purchase_history)})"


class Menu:
    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [item for item in self.items if item.category == category]

    def sort_by_popularity(self) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)

    def __repr__(self):
        return f"Menu({len(self.items)} items)"


class Order:
    def __init__(self):
        self.selected_items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.selected_items.append(item)

    def compute_total(self) -> float:
        return sum(item.price for item in self.selected_items)

    def __repr__(self):
        return f"Order({len(self.selected_items)} items, total=${self.compute_total():.2f})"
