class ShoppingCart:
    # Constructor
    def __init__(self, customer_name="Guest"):
        self.customer_name = customer_name
        self.items = []
        print(f"[Constructor] Shopping cart created for {self.customer_name}.")

    # Destructor
    def __del__(self):
        self.items.clear()
        print(f"[Destructor] Shopping cart for {self.customer_name} destroyed.")

    def add_item(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def get_total(self):
        return sum(item["price"] * item["quantity"] for item in self.items)

# Example usage
cart = ShoppingCart("Alex")
cart.add_item("Wireless Mouse", 29.99)
cart.add_item("Mechanical Keyboard", 89.50)
print(f"Total: ${cart.get_total():.2f}")

# Explicitly deleting triggers __del__
del cart
