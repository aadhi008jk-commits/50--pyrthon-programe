# P43 - Expense file tracker
import csv
from collections import defaultdict

FILENAME = "expenses.csv"

def main():
    try:
        count = int(input("Number of expenses to add: "))
        if count < 0:
            raise ValueError("Count cannot be negative.")
        with open(FILENAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["category", "amount"])
            for _ in range(count):
                category = input("Category: ").strip()
                amount = float(input("Amount: "))
                if not category or amount < 0:
                    raise ValueError("Category is required and amount cannot be negative.")
                writer.writerow([category, amount])
        totals = defaultdict(float)
        with open(FILENAME, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                totals[row["category"]] += float(row["amount"])
        print("Totals by category:")
        for category, total in sorted(totals.items()):
            print(f"{category}: {total:.2f}")
    except (ValueError, OSError, KeyError) as error:
        print("Could not process expenses:", error)

if __name__ == "__main__":
    main()
