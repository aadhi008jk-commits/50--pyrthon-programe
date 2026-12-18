# P46 - Daily task automation
from datetime import date
import csv

def main():
    filename = input("Task CSV filename (default tasks.csv): ").strip() or "tasks.csv"
    today_text = input("Today's date (YYYY-MM-DD): ").strip()
    try:
        today = date.fromisoformat(today_text)
        overdue, pending = [], []
        with open(filename, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                task = row["task"].strip()
                due = date.fromisoformat(row["due_date"])
                status = row.get("status", "pending").strip().lower()
                if status != "done":
                    (overdue if due < today else pending).append((task, due.isoformat()))
        print("Overdue tasks:", overdue if overdue else "None")
        print("Pending tasks:", pending if pending else "None")
    except (ValueError, OSError, KeyError, csv.Error) as error:
        print("Could not read tasks:", error)
        print("Expected CSV columns: task,due_date,status")

if __name__ == "__main__":
    main()
