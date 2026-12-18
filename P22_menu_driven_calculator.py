# P22 - Menu-driven calculator
def main():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        print("1.Add  2.Subtract  3.Multiply  4.Divide")
        choice = input("Choice: ").strip()
        if choice == "1":
            result = a + b
        elif choice == "2":
            result = a - b
        elif choice == "3":
            result = a * b
        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero.")
                return
            result = a / b
        else:
            print("Invalid choice.")
            return
        print("Result:", result)
    except ValueError:
        print("Enter valid numbers.")

if __name__ == "__main__":
    main()
