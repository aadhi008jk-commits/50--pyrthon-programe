# P36 - Matrix read and display
def read_matrix(rows, cols, label):
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"{label} row {i + 1} ({cols} values): ").split()]
        if len(row) != cols:
            raise ValueError(f"Each row must contain exactly {cols} values.")
        matrix.append(row)
    return matrix

def main():
    try:
        rows = int(input("Number of rows: "))
        cols = int(input("Number of columns: "))
        if rows <= 0 or cols <= 0:
            raise ValueError("Dimensions must be positive.")
        matrix = read_matrix(rows, cols, "Matrix")
        print("Matrix:")
        for row in matrix:
            print(" ".join(f"{value:8.2f}" for value in row))
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
