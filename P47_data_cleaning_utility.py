# P47 - Data-cleaning utility
def main():
    source = input("Input text filename: ").strip()
    destination = input("Output filename: ").strip()
    try:
        with open(source, "r", encoding="utf-8") as file:
            lines = file.readlines()
        cleaned = [" ".join(line.split()) for line in lines]
        cleaned = [line for line in cleaned if line]
        with open(destination, "w", encoding="utf-8") as file:
            file.write("\n".join(cleaned))
            if cleaned:
                file.write("\n")
        print(f"Cleaned {len(lines)} source lines; saved {len(cleaned)} non-empty lines.")
    except OSError as error:
        print("File operation failed:", error)

if __name__ == "__main__":
    main()
