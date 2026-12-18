# P25 - Digit analysis
def main():
    try:
        number = int(input("Enter a non-negative integer: "))
        if number < 0:
            raise ValueError("Number cannot be negative.")
        digit_sum = 0
        digit_count = 1 if number == 0 else 0
        reversed_number = 0
        while number > 0:
            digit = number % 10
            digit_sum += digit
            reversed_number = reversed_number * 10 + digit
            digit_count += 1
            number //= 10
        print(f"Digit count: {digit_count}")
        print(f"Digit sum: {digit_sum}")
        print(f"Reversed number: {reversed_number}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
