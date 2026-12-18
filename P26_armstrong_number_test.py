# P26 - Armstrong number test
def main():
    try:
        number = int(input("Enter a non-negative integer: "))
        if number < 0:
            raise ValueError("Number cannot be negative.")
        digits = str(number)
        power = len(digits)
        total = sum(int(digit) ** power for digit in digits)
        print("Armstrong number" if total == number else "Not an Armstrong number")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
