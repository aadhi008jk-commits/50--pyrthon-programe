# P13 - Simple and compound interest
def main():
    try:
        principal = float(input("Principal amount: "))
        rate = float(input("Annual interest rate (%): "))
        years = float(input("Time in years: "))
        if principal < 0 or rate < 0 or years < 0:
            raise ValueError("Inputs cannot be negative.")
        simple = principal * rate * years / 100
        compound = principal * (1 + rate / 100) ** years - principal
        print(f"Simple interest: {simple:.2f}")
        print(f"Compound interest (annual compounding): {compound:.2f}")
        print(f"Difference: {compound - simple:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
