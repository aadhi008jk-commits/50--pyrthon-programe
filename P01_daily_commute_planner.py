# P01 - Daily commute planner
def main():
    try:
        distance = float(input("Commute distance (km): "))
        speed = float(input("Average speed (km/h): "))
        fare_per_km = float(input("Travel cost per km: "))
        extra_minutes = float(input("Extra time for waiting (minutes): "))
        if distance < 0 or speed <= 0 or fare_per_km < 0 or extra_minutes < 0:
            raise ValueError("Distance, cost and extra time must be non-negative; speed must be positive.")
        travel_minutes = distance / speed * 60
        total_minutes = travel_minutes + extra_minutes
        cost = distance * fare_per_km
        print(f"Estimated commute time: {total_minutes:.1f} minutes")
        print(f"Estimated travel cost: {cost:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
