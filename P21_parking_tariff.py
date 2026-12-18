# P21 - Parking tariff
def main():
    try:
        hours = float(input("Parking duration in hours: "))
        hourly_rate = float(input("Hourly rate (assumption): "))
        if hours < 0 or hourly_rate < 0:
            raise ValueError("Duration and rate cannot be negative.")
        if hours == 0:
            fee = 0
        else:
            # Assumption: every started hour is charged as a full hour.
            fee = int(hours) * hourly_rate if hours.is_integer() else (int(hours) + 1) * hourly_rate
        print(f"Parking fee: {fee:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
