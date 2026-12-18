# P39 - Matrix transpose
def main():
    try:
        rows = int(input("Rows: "))
        cols = int(input("Columns: "))
        if rows <= 0 or cols <= 0:
            raise ValueError("Dimensions must be positive.")
        matrix = []
        for i in range(rows):
            row = [float(x) for x in input(f"Row {i+1} ({cols} values): ").split()]
            if len(row) != cols:
                raise ValueError(f"Each row needs {cols} values.")
            matrix.append(row)
        transposed = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
        print("Transpose:")
        for row in transposed:
            print(row)
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
