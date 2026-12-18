# P05 - Water-use calculator
def main():
    activities = ["Bathing", "Cooking", "Drinking", "Washing", "Cleaning"]
    usage = {}
    try:
        for activity in activities:
            litres = float(input(f"Water used for {activity} (litres/day): "))
            if litres < 0:
                raise ValueError("Water use cannot be negative.")
            usage[activity] = litres
        total = sum(usage.values())
        highest = max(usage, key=usage.get)
        print(f"Total daily water use: {total:.2f} litres")
        print(f"Highest use: {highest} ({usage[highest]:.2f} litres)")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
