# P48 - File-based mini application (expense tracker)
import csv
from pathlib import Path

FILE = Path("mini_expenses.csv")

def load_expenses():
    if not FILE.exists():
        return []
    with FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def save_expenses(expenses):
    with FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["description", "amount"])
        writer.writeheader()
        writer.writerows(expenses)

def main():
    try:
        expenses = load_expenses()
        while True:
            print("\n1.Add expense  2.View all  3.Total  4.Exit")
            choice = input("Choice: ").strip()
            if choice == "1":
                description = input("Description: ").strip()
                amount = float(input("Amount: "))
                if not description or amount < 0:
                    print("Description is required and amount must be non-negative.")
                    continue
                expenses.append({"description": description, "amount": f"{amount:.2f}"})
                save_expenses(expenses)
                print("Expense saved.")
            elif choice == "2":
                for item in expenses:
                    print(item["description"], item["amount"])
            elif choice == "3":
                print(f"Total: {sum(float(x['amount']) for x in expenses):.2f}")
            elif choice == "4":
                break
            else:
                print("Invalid choice.")
    except (OSError, ValueError, KeyError) as error:
        print("Application error:", error)

if __name__ == "__main__":
    main()
