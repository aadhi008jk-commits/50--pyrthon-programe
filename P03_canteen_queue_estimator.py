# P03 - Canteen queue estimator
def main():
    try:
        people_ahead = int(input("Number of people ahead in the queue: "))
        service_minutes = float(input("Average service time per person (minutes): "))
        if people_ahead < 0 or service_minutes < 0:
            raise ValueError("Values cannot be negative.")
        print(f"Estimated waiting time: {people_ahead * service_minutes:.1f} minutes")
    except ValueError as error:
        print("Enter a valid whole number and a non-negative service time.", error)

if __name__ == "__main__":
    main()
