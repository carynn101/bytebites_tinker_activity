# ByteBites - models.py
# Data models for the ByteBites food ordering backend.
#
# Classes:
#   Customer    - a user of the app; stores their name and purchase history (a list of past Transactions)
#   Item        - a single food product; stores name, price, category, and popularity_rating
#   Menu        - the full collection of Items; can filter Items by category
#   Transaction - a single order; stores the selected Items and computes the total cost


class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []  # list of past Transaction objects


class Item:
    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self):
        self.items = []  # list of Item objects


class Transaction:
    def __init__(self, items):
        self.items = items  # list of selected Item objects
        self.total_cost = 0  # computed later by compute_total_cost()