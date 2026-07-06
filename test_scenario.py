# Manual test scenario for the ByteBites models.
# Run this file directly to sanity-check Menu and Transaction behavior.

from models import Customer, Item, Menu, Transaction

# Create a few items
burger = Item("Spicy Burger", 6.99, "Entrees", 4.5)
soda = Item("Large Soda", 2.50, "Drinks", 3.0)
fries = Item("Fries", 3.25, "Entrees", 4.8)
cookie = Item("Cookie", 1.75, "Desserts", 4.2)

# Build the menu
menu = Menu()
menu.add_item(burger)
menu.add_item(soda)
menu.add_item(fries)
menu.add_item(cookie)

print("All items:", [item.name for item in menu.items])

# Filter by category
entrees = menu.filter_by_category("Entrees")
print("Entrees:", [item.name for item in entrees])

# Sort by popularity
popular_order = menu.sort_by_popularity()
print("Sorted by popularity:", [(item.name, item.popularity_rating) for item in popular_order])

# Build a transaction and compute total
order = Transaction([burger, soda, cookie])
total = order.compute_total_cost()
print("Transaction items:", [item.name for item in order.items])
print("Transaction total cost:", total)

# Attach to a customer's purchase history
alex = Customer("Alex")
alex.purchase_history.append(order)
print("Alex's purchase history:", alex.purchase_history)
