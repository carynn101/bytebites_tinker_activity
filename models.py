# ByteBites - models.py
# Data models for the ByteBites food ordering backend.
#
# Classes:
#   Customer    - a user of the app; stores their name and purchase history (a list of past Transactions)
#   Item        - a single food product; stores name, price, category, and popularity_rating
#   Menu        - the full collection of Items; can filter Items by category
#   Transaction - a single order; stores the selected Items and computes the total cost