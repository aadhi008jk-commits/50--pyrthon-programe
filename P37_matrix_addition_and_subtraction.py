# P37 - Matrix addition and subtraction
def read_matrix(rows, cols, name):
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"{name} row {i+1}: ").split()]
        if len(row) != cols:
            raise ValueError(f"Row must contain {cols} values.")
        matrix.append(row)
    return matrix

def main():
    try:
        rows = int(input("Rows: "))
        cols = int(input("Columns: "))
        if rows <= 0 or cols <= 0:
            raise ValueError("Dimensions must be positive.")
        a = read_matrix(rows, cols, "A")
        b = read_matrix(rows, cols, "B")
        print("Addition:")
        for i in range(rows):
            print([a[i][j] + b[i][j] for j in range(cols)])
        print("Subtraction (A - B):")
        for i in range(rows):
            print([a[i][j] - b[i][j] for j in range(cols)])
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
