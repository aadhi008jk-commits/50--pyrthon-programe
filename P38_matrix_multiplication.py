# P38 - Matrix multiplication
def read_matrix(rows, cols, name):
    matrix = []
    for i in range(rows):
        row = [float(x) for x in input(f"{name} row {i+1} ({cols} values): ").split()]
        if len(row) != cols:
            raise ValueError(f"Row must contain {cols} values.")
        matrix.append(row)
    return matrix

def main():
    try:
        r1 = int(input("A rows: "))
        c1 = int(input("A columns: "))
        r2 = int(input("B rows: "))
        c2 = int(input("B columns: "))
        if min(r1, c1, r2, c2) <= 0 or c1 != r2:
            raise ValueError("Dimensions must be positive and A columns must equal B rows.")
        a = read_matrix(r1, c1, "A")
        b = read_matrix(r2, c2, "B")
        product = [[0.0 for _ in range(c2)] for _ in range(r1)]
        for i in range(r1):
            for j in range(c2):
                for k in range(c1):
                    product[i][j] += a[i][k] * b[k][j]
        print("Product:")
        for row in product:
            print(row)
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
