# P34 - List statistics
def main():
    try:
        count = int(input("How many marks? "))
        if count <= 0:
            raise ValueError("Enter at least one mark.")
        marks = []
        for i in range(count):
            mark = float(input(f"Mark {i + 1}: "))
            if not 0 <= mark <= 100:
                raise ValueError("Each mark must be between 0 and 100.")
            marks.append(mark)
        print("Minimum:", min(marks))
        print("Maximum:", max(marks))
        print("Sum:", sum(marks))
        print("Mean:", sum(marks) / len(marks))
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
