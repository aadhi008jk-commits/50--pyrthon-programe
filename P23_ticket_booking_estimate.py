# P23 - Ticket booking estimate
def main():
    try:
        age = int(input("Passenger age: "))
        quantity = int(input("Number of tickets: "))
        adult_price = float(input("Adult ticket price (assumption): "))
        child_price = float(input("Child ticket price (assumption): "))
        senior_price = float(input("Senior ticket price (assumption): "))
        senior_age = int(input("Senior age threshold (assumption): "))
        if min(age, quantity, adult_price, child_price, senior_price, senior_age) < 0 or quantity == 0:
            raise ValueError("Values must be non-negative and quantity must be positive.")
        price = child_price if age < 12 else senior_price if age >= senior_age else adult_price
        print(f"Category: {'Child' if age < 12 else 'Senior' if age >= senior_age else 'Adult'}")
        print(f"Total ticket cost: {price * quantity:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
