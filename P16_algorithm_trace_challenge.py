# P16 - Algorithm trace challenge
def main():
    try:
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
        c = float(input("Enter c: "))
        # Expression: (a + b) * c - b / c
        if c == 0:
            raise ValueError("c cannot be zero because it is a divisor.")
        step1 = a + b
        step2 = step1 * c
        step3 = b / c
        result = step2 - step3
        print("Trace:")
        print(f"1. a + b = {step1}")
        print(f"2. (a + b) * c = {step2}")
        print(f"3. b / c = {step3}")
        print(f"4. Final result = {result}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
