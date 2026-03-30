from models import Customer, MenuItem, Menu, Order


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_burger():
    return MenuItem("Spicy Burger", 9.99, "Burgers", 4.5)

def make_soda():
    return MenuItem("Large Soda", 2.49, "Drinks", 3.8)

def make_cake():
    return MenuItem("Chocolate Cake", 5.99, "Desserts", 4.9)

def make_lemonade():
    return MenuItem("Lemonade", 3.29, "Drinks", 4.2)


# ---------------------------------------------------------------------------
# Order.compute_total
# ---------------------------------------------------------------------------

def test_order_total_is_zero_when_empty():
    """An order with no items should total $0."""
    order = Order()
    assert order.compute_total() == 0.0

def test_order_total_with_one_item():
    """An order with a single item should total that item's price."""
    order = Order()
    order.add_item(make_burger())
    assert abs(order.compute_total() - 9.99) < 0.01

def test_order_total_with_multiple_items():
    """Total should equal the sum of all selected item prices."""
    order = Order()
    order.add_item(make_burger())   # 9.99
    order.add_item(make_soda())     # 2.49
    assert abs(order.compute_total() - 12.48) < 0.01


# ---------------------------------------------------------------------------
# Menu.filter_by_category
# ---------------------------------------------------------------------------

def test_filter_returns_only_matching_category():
    """Filtering by 'Drinks' should return only drink items."""
    menu = Menu()
    menu.add_item(make_burger())
    menu.add_item(make_soda())
    menu.add_item(make_lemonade())
    result = menu.filter_by_category("Drinks")
    assert len(result) == 2
    assert all(item.category == "Drinks" for item in result)

def test_filter_is_case_insensitive():
    """Filtering by 'drinks' should match items categorised as 'Drinks'."""
    menu = Menu()
    menu.add_item(make_soda())
    assert len(menu.filter_by_category("drinks")) == 1

def test_filter_returns_empty_for_unknown_category():
    """Filtering by a category that doesn't exist should return an empty list."""
    menu = Menu()
    menu.add_item(make_burger())
    assert menu.filter_by_category("Sushi") == []


# ---------------------------------------------------------------------------
# Menu.sort_by_popularity
# ---------------------------------------------------------------------------

def test_sort_by_popularity_orders_highest_first():
    """Items should be sorted from highest to lowest popularity rating."""
    menu = Menu()
    menu.add_item(make_soda())       # 3.8
    menu.add_item(make_burger())     # 4.5
    menu.add_item(make_cake())       # 4.9
    ranked = menu.sort_by_popularity()
    ratings = [item.popularity_rating for item in ranked]
    assert ratings == sorted(ratings, reverse=True)

def test_sort_does_not_modify_original_menu():
    """sort_by_popularity should return a new list, not alter menu.items."""
    menu = Menu()
    menu.add_item(make_soda())
    menu.add_item(make_cake())
    original_order = [item.name for item in menu.items]
    menu.sort_by_popularity()
    assert [item.name for item in menu.items] == original_order


# ---------------------------------------------------------------------------
# Customer.verify
# ---------------------------------------------------------------------------

def test_new_customer_does_not_verify():
    """A customer with no purchase history should not be considered verified."""
    customer = Customer("Alice")
    assert customer.verify() is False

def test_customer_verifies_after_adding_order():
    """A customer with at least one order should verify successfully."""
    customer = Customer("Alice")
    order = Order()
    order.add_item(make_burger())
    customer.add_order(order)
    assert customer.verify() is True

def test_customer_with_empty_name_does_not_verify():
    """A customer with an empty name should not verify even with orders."""
    customer = Customer("")
    order = Order()
    order.add_item(make_burger())
    customer.add_order(order)
    assert customer.verify() is False
