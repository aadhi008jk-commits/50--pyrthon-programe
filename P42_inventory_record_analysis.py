# P42 - Inventory record analysis
def main():
    inventory = {}
    try:
        count = int(input("Number of products: "))
        if count < 0:
            raise ValueError("Count cannot be negative.")
        for _ in range(count):
            name = input("Product name: ").strip()
            quantity = int(input("Quantity: "))
            unit_price = float(input("Unit price: "))
            if not name or quantity < 0 or unit_price < 0:
                raise ValueError("Name is required; quantity and price must be non-negative.")
            inventory[name] = {"quantity": quantity, "unit_price": unit_price}
        total_value = 0
        for name, item in inventory.items():
            value = item["quantity"] * item["unit_price"]
            total_value += value
            print(f"{name}: quantity={item['quantity']}, stock value={value:.2f}")
        print(f"Total inventory value: {total_value:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
