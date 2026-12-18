# P12 - Travel fare estimator
def main():
    try:
        distance = float(input("Travel distance (km): "))
        rate = float(input("Fare per km: "))
        surcharge = float(input("Fixed surcharge: "))
        if min(distance, rate, surcharge) < 0:
            raise ValueError("Inputs cannot be negative.")
        print(f"Estimated fare: {distance * rate + surcharge:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
