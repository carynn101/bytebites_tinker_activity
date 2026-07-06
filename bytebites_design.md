````mermaid
classDiagram
    class Customer {
        +name
        +purchase_history
    }

    class Item {
        +name
        +price
        +category
        +popularity_rating
    }

    class Menu {
        +items
        +filter_by_category(category)
    }

    class Transaction {
        +items
        +total_cost
        +compute_total_cost()
    }

    Customer o-- Transaction : purchase history
    Menu o-- Item : contains
    Transaction o-- Item : contains
````
