# P27 - Multiplication table generator
def main():
    try:
        number = int(input("Enter number: "))
        limit = int(input("Table limit: "))
        if limit <= 0:
            raise ValueError("Limit must be positive.")
        for i in range(1, limit + 1):
            print(f"{number} x {i} = {number * i}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
