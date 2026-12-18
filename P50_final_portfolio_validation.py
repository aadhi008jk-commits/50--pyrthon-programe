# P50 - Final portfolio validation
from pathlib import Path
import json
import py_compile

def main():
    try:
        count = int(input("Number of selected Python programs to validate: "))
        if count <= 0:
            raise ValueError("Enter at least one program.")
        results = []
        for _ in range(count):
            path = Path(input("Python filename/path: ").strip())
            if not path.is_file() or path.suffix != ".py":
                results.append({"file": str(path), "status": "missing or not a .py file"})
                continue
            try:
                py_compile.compile(str(path), doraise=True)
                results.append({"file": str(path), "status": "syntax OK"})
            except py_compile.PyCompileError as error:
                results.append({"file": str(path), "status": f"syntax error: {error.msg}"})
        with open("portfolio_index.json", "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)
        print("Portfolio validation:")
        for item in results:
            print(item["file"], "->", item["status"])
        print("Index saved to portfolio_index.json")
        print("Add your own test evidence and 2-3 line reflection for each selected task.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
