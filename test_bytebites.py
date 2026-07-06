# test_bytebites.py
# Automated pytest tests for the ByteBites system.

from models import Item, Menu, Transaction

# Test 1: A transaction with a $10 item and a $5 item should have a total cost of $15.
def test_calculate_total_with_multiple_items():
    item_a = Item("Combo Meal", 10, "Entrees", 4.0)
    item_b = Item("Milkshake", 5, "Drinks", 4.0)
    transaction = Transaction([item_a, item_b])

    total = transaction.compute_total_cost()

    assert total == 15


# Test 2: A transaction with no items should have a total cost of 0 (not crash).
def test_order_total_is_zero_when_empty():
    transaction = Transaction([])

    total = transaction.compute_total_cost()

    assert total == 0


# Test 3: Filtering a menu by "Drinks" should return only the drink items.
def test_filter_by_category_returns_only_matching_items():
    soda = Item("Large Soda", 2.50, "Drinks", 3.0)
    milkshake = Item("Milkshake", 5, "Drinks", 4.0)
    burger = Item("Spicy Burger", 6.99, "Entrees", 4.5)

    menu = Menu()
    menu.add_item(soda)
    menu.add_item(milkshake)
    menu.add_item(burger)

    drinks = menu.filter_by_category("Drinks")

    assert drinks == [soda, milkshake]