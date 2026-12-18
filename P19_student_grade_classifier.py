# P19 - Student grade classifier
def main():
    try:
        mark = float(input("Enter mark (0-100): "))
        if not 0 <= mark <= 100:
            raise ValueError("Mark must be between 0 and 100.")
        # Assumed thresholds: A >= 90, B >= 80, C >= 70, D >= 60, else F.
        grade = "A" if mark >= 90 else "B" if mark >= 80 else "C" if mark >= 70 else "D" if mark >= 60 else "F"
        print("Grade:", grade)
        print("Assumed thresholds: A 90+, B 80-89, C 70-79, D 60-69, F below 60.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
