# P31 - Reusable grade functions
def validate_mark(mark):
    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100.")

def calculate_grade(mark):
    validate_mark(mark)
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"

def main():
    try:
        mark = float(input("Enter mark: "))
        print("Grade:", calculate_grade(mark))
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
