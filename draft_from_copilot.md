Based on the spec, here's the class diagram:

classDiagram
    class Customer {
        -String customerId
        -String name
        -List~Transaction~ purchaseHistory
        +getPurchaseHistory() List~Transaction~
    }

    class Item {
        -String itemId
        -String name
        -double price
        -String category
        -double popularityRating
    }

    class Menu {
        -List~Item~ items
        +filterByCategory(category String) List~Item~
        +addItem(item Item) void
    }

    class Transaction {
        -String transactionId
        -List~Item~ selectedItems
        -double totalCost
        +computeTotalCost() double
    }

    Customer "1" -- "many" Transaction : places
    Menu "1" o-- "many" Item : contains
    Transaction "many" -- "many" Item : selects


Notes on the modeling choices:

Customer → Transaction: one-to-many, since the spec says customers have "past purchase history" (a record of transactions).
Menu → Item: aggregation (hollow diamond), since Menu is "the full collection" that holds Items but doesn't own their lifecycle.
Transaction → Item: many-to-many, since a transaction picks multiple items, and an item can appear across many transactions.