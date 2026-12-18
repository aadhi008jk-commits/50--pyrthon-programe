# P28 - Pattern printer
def main():
    try:
        rows = int(input("Number of rows: "))
        if not 1 <= rows <= 50:
            raise ValueError("Rows must be between 1 and 50.")
        print("\nNumber triangle")
        for i in range(1, rows + 1):
            print(" ".join(str(x) for x in range(1, i + 1)))
        print("\nInverted star triangle")
        for i in range(rows, 0, -1):
            print("* " * i)
        print("\nPyramid")
        for i in range(1, rows + 1):
            print(" " * (rows - i) + "* " * i)
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
