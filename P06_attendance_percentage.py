# P06 - Attendance percentage
def main():
    try:
        attended = int(input("Classes attended: "))
        total = int(input("Total classes held: "))
        threshold = float(input("Required attendance percentage (assumption, e.g. 75): "))
        if total <= 0 or attended < 0 or attended > total or not 0 <= threshold <= 100:
            raise ValueError("Check class counts and threshold.")
        percentage = attended / total * 100
        print(f"Attendance: {percentage:.2f}%")
        print("Eligibility: Eligible" if percentage >= threshold else "Eligibility: Not eligible")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
