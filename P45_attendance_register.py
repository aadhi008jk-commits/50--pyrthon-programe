# P45 - Attendance register
import csv
from pathlib import Path

FILENAME = Path("attendance.csv")

def main():
    records = {}
    if FILENAME.exists():
        try:
            with FILENAME.open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    records[row["student"].strip()] = row["status"].strip().upper()
        except (OSError, KeyError, csv.Error) as error:
            print("Could not load existing register:", error)
            return
    while True:
        name = input("Student name (or 'done' to finish): ").strip()
        if name.lower() == "done":
            break
        status = input("Status (P/A): ").strip().upper()
        if not name or status not in {"P", "A"}:
            print("Enter a name and status P or A.")
            continue
        records[name] = status
    try:
        with FILENAME.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["student", "status"])
            for name, status in sorted(records.items()):
                writer.writerow([name, status])
        print(f"Saved {len(records)} attendance records to {FILENAME}.")
    except OSError as error:
        print("Could not save register:", error)

if __name__ == "__main__":
    main()
