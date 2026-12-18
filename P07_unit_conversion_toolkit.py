# P07 - Unit conversion toolkit
def main():
    print("1. Celsius to Fahrenheit  2. km to miles  3. kg to pounds")
    choice = input("Choose conversion: ").strip()
    try:
        value = float(input("Enter value: "))
        if choice == "1":
            result, unit = value * 9 / 5 + 32, "F"
        elif choice == "2":
            result, unit = value * 0.621371, "miles"
        elif choice == "3":
            result, unit = value * 2.20462, "pounds"
        else:
            print("Invalid choice.")
            return
        print(f"Converted value: {result:.4f} {unit}")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
