# P14 - Salary slip calculator
def main():
    try:
        basic = float(input("Basic pay: "))
        allowances = float(input("Total allowances: "))
        deductions = float(input("Total deductions: "))
        if min(basic, allowances, deductions) < 0:
            raise ValueError("Amounts cannot be negative.")
        gross = basic + allowances
        if deductions > gross:
            raise ValueError("Deductions cannot exceed gross pay.")
        print(f"Gross pay: {gross:.2f}")
        print(f"Deductions: {deductions:.2f}")
        print(f"Net salary: {gross - deductions:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
