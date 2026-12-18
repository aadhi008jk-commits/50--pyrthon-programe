# P24 - Number properties
def main():
    try:
        number = int(input("Enter a positive integer: "))
        if number <= 0:
            raise ValueError("Number must be positive.")
        if number == 1:
            print("1 is neither prime nor composite.")
            return
        is_prime = True
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break
        print("Prime" if is_prime else "Composite")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
