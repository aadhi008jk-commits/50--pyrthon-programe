# P04 - Household budget decomposition
def main():
    try:
        income = float(input("Monthly income: "))
        categories = ["Food", "Rent", "Transport", "Education", "Utilities", "Other"]
        expenses = {}
        for category in categories:
            amount = float(input(f"{category} expense: "))
            if amount < 0:
                raise ValueError("Expenses cannot be negative.")
            expenses[category] = amount
        if income < 0:
            raise ValueError("Income cannot be negative.")
        total = sum(expenses.values())
        print("\nExpense summary")
        for category, amount in expenses.items():
            print(f"{category}: {amount:.2f}")
        print(f"Total expenses: {total:.2f}")
        print(f"Remaining balance: {income - total:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
