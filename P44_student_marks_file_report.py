# P44 - Student marks file report
import csv

INPUT_FILE = "student_marks.csv"
OUTPUT_FILE = "marks_report.txt"

def main():
    try:
        students = []
        with open(INPUT_FILE, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                name = row["name"].strip()
                mark = float(row["mark"])
                if not name or not 0 <= mark <= 100:
                    raise ValueError("Names are required and marks must be 0-100.")
                students.append((name, mark))
        if not students:
            raise ValueError("The input file contains no student records.")
        average = sum(mark for _, mark in students) / len(students)
        highest = max(students, key=lambda item: item[1])
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            file.write(f"Students: {len(students)}\n")
            file.write(f"Average mark: {average:.2f}\n")
            file.write(f"Highest mark: {highest[0]} ({highest[1]:.2f})\n")
        print(f"Report saved to {OUTPUT_FILE}")
    except (OSError, KeyError, ValueError) as error:
        print("Could not create report:", error)
        print("Expected input CSV columns: name,mark")

if __name__ == "__main__":
    main()
