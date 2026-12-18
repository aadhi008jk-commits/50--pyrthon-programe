# P17 - Currency denomination counter
def main():
    try:
        amount = int(input("Amount in whole currency units: "))
        denominations = [500, 200, 100, 50, 20, 10, 5, 2, 1]
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        remaining = amount
        print("Greedy denomination count:")
        for note in denominations:
            count, remaining = divmod(remaining, note)
            if count:
                print(f"{note}: {count}")
        print("Limitation: greedy selection gives a minimum count only for suitable denomination systems.")
    except ValueError as error:
        print("Enter a valid non-negative whole amount.", error)

if __name__ == "__main__":
    main()
