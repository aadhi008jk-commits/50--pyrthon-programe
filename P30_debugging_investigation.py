# P30 - Debugging investigation
# The faulty logic being repaired is a loop that skips the final item and
# incorrectly uses an assignment-style condition. This version is corrected.
def total_positive_numbers(numbers):
    total = 0
    for number in numbers:  # Fix: iterate over every element.
        if number > 0:      # Fix: use comparison, not assignment.
            total += number
    return total

def main():
    try:
        values = [int(x) for x in input("Enter integers separated by spaces: ").split()]
        print("Sum of positive values:", total_positive_numbers(values))
        print("Debug note: corrected the loop range and conditional comparison.")
    except ValueError:
        print("Please enter integers only.")

if __name__ == "__main__":
    main()
