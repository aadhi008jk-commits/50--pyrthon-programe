# P29 - Savings growth simulation
def main():
    try:
        opening = float(input("Opening balance: "))
        monthly_deposit = float(input("Monthly deposit: "))
        months = int(input("Number of months: "))
        if opening < 0 or monthly_deposit < 0 or months < 0:
            raise ValueError("Values cannot be negative.")
        balance = opening
        for month in range(1, months + 1):
            balance += monthly_deposit
            print(f"Month {month}: {balance:.2f}")
        print(f"Final balance: {balance:.2f}")
        print("Assumption: no interest, fees or withdrawals.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
