# P40 - Identity and diagonal checks
def main():
    try:
        size = int(input("Square matrix size: "))
        if size <= 0:
            raise ValueError("Size must be positive.")
        matrix = []
        for i in range(size):
            row = [int(x) for x in input(f"Row {i+1} ({size} integers): ").split()]
            if len(row) != size:
                raise ValueError(f"Each row must contain {size} integers.")
            matrix.append(row)
        diagonal = all(matrix[i][j] == 0 for i in range(size) for j in range(size) if i != j)
        identity = diagonal and all(matrix[i][i] == 1 for i in range(size))
        print("Diagonal matrix" if diagonal else "Not a diagonal matrix")
        print("Identity matrix" if identity else "Not an identity matrix")
        print("Generated identity matrix:")
        for i in range(size):
            print([1 if i == j else 0 for j in range(size)])
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
