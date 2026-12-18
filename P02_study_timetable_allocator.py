# P02 - Study timetable allocator
def main():
    try:
        total_hours = float(input("Hours in a day available for planning: "))
        sleep = float(input("Sleep hours: "))
        classes = float(input("Class hours: "))
        travel = float(input("Travel hours: "))
        meals = float(input("Meals/personal hours: "))
        values = [total_hours, sleep, classes, travel, meals]
        if any(v < 0 for v in values) or total_hours <= 0:
            raise ValueError("Hours must be non-negative and total hours must be positive.")
        free = total_hours - sum(values[1:])
        if free < 0:
            print(f"Commitments exceed the day by {-free:.2f} hours.")
        else:
            slots = int(free // 1)
            print(f"Available study time: {free:.2f} hours")
            print(f"One-hour study slots: {slots}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
