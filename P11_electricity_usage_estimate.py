# P11 - Electricity usage estimate
def main():
    try:
        previous = float(input("Previous meter reading: "))
        current = float(input("Current meter reading: "))
        rate = float(input("Flat tariff per unit: "))
        if min(previous, current, rate) < 0 or current < previous:
            raise ValueError("Readings and tariff must be non-negative; current reading cannot be lower.")
        units = current - previous
        print(f"Units consumed: {units:.2f}")
        print(f"Estimated bill: {units * rate:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
