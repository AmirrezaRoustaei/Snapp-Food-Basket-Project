class Basket:
    MAX_QUANTITY = 5

    def __init__(self):
        self.items = {}

    def add_item(self, name, price, quantity=1):
        if not name:
            raise ValueError("Product name cannot be empty")

        if price <= 0:
            raise ValueError("Price must be greater than zero")

        if quantity < 1 or quantity > self.MAX_QUANTITY:
            raise ValueError("Invalid quantity")

        if name in self.items:
            new_quantity = self.items[name]["quantity"] + quantity

            if new_quantity > self.MAX_QUANTITY:
                raise ValueError("Maximum quantity exceeded")

            self.items[name]["quantity"] = new_quantity
        else:
            self.items[name] = {
                "price": price,
                "quantity": quantity
            }

    def increase_quantity(self, name):
        if name not in self.items:
            raise ValueError("Product not found")

        if self.items[name]["quantity"] >= self.MAX_QUANTITY:
            raise ValueError("Maximum quantity exceeded")

        self.items[name]["quantity"] += 1

    def decrease_quantity(self, name):
        if name not in self.items:
            raise ValueError("Product not found")

        self.items[name]["quantity"] -= 1

        if self.items[name]["quantity"] == 0:
            del self.items[name]

    def get_total(self):
        return sum(
            item["price"] * item["quantity"]
            for item in self.items.values()
        )