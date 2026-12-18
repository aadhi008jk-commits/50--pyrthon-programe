# P15 - Rectangle and circle measurements
import math

def main():
    try:
        length = float(input("Rectangle length: "))
        width = float(input("Rectangle width: "))
        radius = float(input("Circle radius: "))
        if min(length, width, radius) < 0:
            raise ValueError("Measurements cannot be negative.")
        print(f"Rectangle area: {length * width:.2f}")
        print(f"Rectangle perimeter: {2 * (length + width):.2f}")
        print(f"Circle area: {math.pi * radius ** 2:.2f}")
        print(f"Circle circumference: {2 * math.pi * radius:.2f}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
