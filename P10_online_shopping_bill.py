# P10 - Online shopping bill
def main():
    try:
        count = int(input("Number of item types: "))
        if count <= 0:
            raise ValueError("At least one item type is required.")
        subtotal = 0.0
        for i in range(count):
            price = float(input(f"Item {i + 1} unit price: "))
            quantity = int(input(f"Item {i + 1} quantity: "))
            if price < 0 or quantity < 0:
                raise ValueError("Price and quantity cannot be negative.")
            subtotal += price * quantity
        delivery = float(input("Delivery charge: "))
        discount_pct = float(input("Discount percentage (0-100): "))
        if delivery < 0 or not 0 <= discount_pct <= 100:
            raise ValueError("Invalid delivery charge or discount.")
        discount = subtotal * discount_pct / 100
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Discount: {discount:.2f}")
        print(f"Delivery: {delivery:.2f}")
        print(f"Payable amount: {subtotal - discount + delivery:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
