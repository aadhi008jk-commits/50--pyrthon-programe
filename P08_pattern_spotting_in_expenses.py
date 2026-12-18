# P08 - Pattern spotting in expenses
from collections import Counter

def main():
    try:
        expenses = [float(x) for x in input("Enter expenses separated by spaces: ").split()]
        if not expenses or any(x < 0 for x in expenses):
            raise ValueError("Enter one or more non-negative expenses.")
        counts = Counter(expenses)
        repeated = {value: count for value, count in counts.items() if count > 1}
        print("Repeated values:", repeated if repeated else "None")
        if len(expenses) > 1:
            change = expenses[-1] - expenses[0]
            print("Overall trend:", "increased" if change > 0 else "decreased" if change < 0 else "unchanged")
        print(f"Average expense: {sum(expenses) / len(expenses):.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
