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
        """Return all items whose category matches (case-insensitive)."""
        needle = category.lower()
        return [item for item in self.items if item.category.lower() == needle]

    def sort_by_popularity(self) -> list[MenuItem]:
        """Return all items sorted from highest to lowest popularity rating."""
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)

    def __repr__(self):
        return f"Menu({len(self.items)} items)"


class Order:
    def __init__(self):
        self.selected_items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.selected_items.append(item)

    def compute_total(self) -> float:
        """Return the sum of prices for all selected items."""
        return sum(item.price for item in self.selected_items)

    def __repr__(self):
        return f"Order({len(self.selected_items)} items, total=${self.compute_total():.2f})"


# ---------------------------------------------------------------------------
# Manual test scenario
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # --- Build the menu catalog ---
    menu = Menu()
    menu.add_item(MenuItem("Spicy Burger",    9.99,  "Burgers",  4.5))
    menu.add_item(MenuItem("Classic Burger",  8.49,  "Burgers",  3.9))
    menu.add_item(MenuItem("Large Soda",      2.49,  "Drinks",   3.8))
    menu.add_item(MenuItem("Lemonade",        3.29,  "Drinks",   4.2))
    menu.add_item(MenuItem("Chocolate Cake",  5.99,  "Desserts", 4.9))

    # --- filter_by_category ---
    drinks = menu.filter_by_category("Drinks")
    print("Drinks:", drinks)
    assert len(drinks) == 2, "Expected 2 drinks"

    # case-insensitive check
    assert menu.filter_by_category("drinks") == drinks, "Case-insensitive filter failed"

    # --- sort_by_popularity ---
    ranked = menu.sort_by_popularity()
    print("By popularity:", ranked)
    assert ranked[0].name == "Chocolate Cake", "Highest rated item should be first"

    # --- compute_total ---
    order = Order()
    order.add_item(MenuItem("Spicy Burger", 9.99, "Burgers", 4.5))
    order.add_item(MenuItem("Large Soda",   2.49, "Drinks",  3.8))
    print("Order:", order)
    assert abs(order.compute_total() - 12.48) < 0.01, "Total mismatch"

    # empty order
    empty_order = Order()
    assert empty_order.compute_total() == 0.0, "Empty order should total 0"

    # --- Customer.verify() ---
    customer = Customer("Alice")
    assert not customer.verify(), "New customer with no orders should not verify"
    customer.add_order(order)
    assert customer.verify(), "Customer with orders should verify"
    print("Customer:", customer, "| verified:", customer.verify())

    print("\nAll checks passed.")
