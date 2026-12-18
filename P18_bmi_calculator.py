# P18 - BMI calculator
def main():
    try:
        weight = float(input("Weight in kilograms: "))
        height = float(input("Height in metres: "))
        if weight <= 0 or height <= 0:
            raise ValueError("Weight and height must be positive.")
        bmi = weight / (height ** 2)
        print(f"BMI: {bmi:.2f}")
        print("This is a numerical calculation, not a medical diagnosis.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
