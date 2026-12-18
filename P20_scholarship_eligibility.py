# P20 - Scholarship eligibility
def main():
    try:
        marks = float(input("Marks percentage: "))
        income = float(input("Annual family income: "))
        attendance = float(input("Attendance percentage: "))
        min_marks = float(input("Minimum marks percentage (assumption): "))
        max_income = float(input("Maximum annual income (assumption): "))
        min_attendance = float(input("Minimum attendance percentage (assumption): "))
        if not all(0 <= x <= 100 for x in (marks, attendance, min_marks, min_attendance)) or income < 0 or max_income < 0:
            raise ValueError("Check percentages and income values.")
        eligible = marks >= min_marks and income <= max_income and attendance >= min_attendance
        print("Eligible for scholarship" if eligible else "Not eligible for scholarship")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
