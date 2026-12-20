import json
import os

DATA_FILE = "data.json"
RESULT_FILE = "result.json"


def parse_row(text):
    """Ubah teks seperti '1 0 1' menjadi [1, 0, 1]. Kalau tidak valid, raise ValueError."""
    parts = text.split()

    if len(parts) != 3:
        raise ValueError("Enter exactly 3 numbers")

    row = []
    for p in parts:
        if p not in ("0", "1"):
            raise ValueError("Enter only 0 or 1")
        row.append(int(p))
    return row


def input_grid():
    """Minta 3 baris dari pengguna, kembalikan array 3x3."""
    print("Enter the 3x3 array, 3 values per row (0 or 1, separated by spaces)")
    grid = []
    while len(grid) < 3:
        text = input(f"Row {len(grid) + 1}: ")
        try:
            row = parse_row(text)
            grid.append(row)
        except ValueError as e:
            print(f"  Invalid input: {e}. Please try again.")
    return grid
TEMPLATES = {
    "X": [[1, 0, 1],
          [0, 1, 0],
          [1, 0, 1]],
    "+": [[0, 1, 0],
          [1, 1, 1],
          [0, 1, 0]],
}


def validate_grid(grid):
    """Pastikan grid 3x3 dan isinya hanya 0/1. Kalau tidak, raise ValueError."""
    if not isinstance(grid, list) or len(grid) != 3:
        raise ValueError("Not a 3x3 array")
    for row in grid:
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("Not a 3x3 array")
        for v in row:
            if v not in (0, 1):
                raise ValueError("Values must be 0 or 1")


def mac_score(grid, template):
    """Jumlah dari grid[i][j] * template[i][j] untuk semua i, j."""
    total = 0
    for i in range(3):
        for j in range(3):
             total += grid[i][j] * template[i][j]
    return total


def classify(grid):
    """Kembalikan (result, scores). result: "X", "+", atau "UNKNOWN"."""
    scores = {
        "X": mac_score(grid, TEMPLATES["X"]),
        "+": mac_score(grid, TEMPLATES["+"]),
    }
    if scores["X"] > scores["+"]:
        result = "X"
    elif scores["+"] > scores["X"]:
        result = "+"
    else:
        result = "UNKNOWN"
    return result, scores


def load_patterns(path):
    """Baca file JSON dan kembalikan list 'patterns'."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("patterns"), list):
        raise ValueError("invalid format")
    return data["patterns"]


def save_json(path, data):
    """Simpan data ke file JSON (indent 2, huruf non-ASCII tetap utuh)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_to_data_file(grid):
    """Tanya pengguna, lalu tambahkan grid ke data.json."""
    answer = input("Save to data.json? (y/n): ").strip().lower()
    if answer != "y":
        return

    name = input("Name to save (id): ").strip()

    if os.path.exists(DATA_FILE):
        try:
            patterns = load_patterns(DATA_FILE)
        except (ValueError, KeyError):
            print("data.json is broken. Not saved.")
            return
    else:
        patterns = []

    patterns.append({"id": name, "grid": grid})
    save_json(DATA_FILE, {"patterns": patterns})
    print(f"Saved to data.json. ({len(patterns)} total)")
def analyze_data_file():
    """Mode 2: klasifikasikan semua array di data.json, simpan ke result.json."""
    if not os.path.exists(DATA_FILE):
        print("data.json not found.")
        return

    try:
        patterns = load_patterns(DATA_FILE)
    except (ValueError, KeyError, TypeError):
        print("data.json has an invalid format.")
        return
    if not isinstance(patterns, list):
        print("data.json has an invalid format.")
        return

    print(f"[Analyze data.json] {len(patterns)} arrays")
    results = []

    for item in patterns:
        if isinstance(item, dict):
            pid = item.get("id", "?")
            grid = item.get("grid")
        else:
            pid = "?"
            grid = None

        try:
            validate_grid(grid)
        except ValueError as e:
            print(f"{pid}: INVALID ({e})")
            results.append({"id": pid, "label": "INVALID", "error": str(e)})
            continue

        result, scores = classify(grid)
        print(f"{pid}: {result} (X={scores['X']}, +={scores['+']})")
        results.append({"id": pid, "label": result, "scores": scores})

    save_json(RESULT_FILE, {"results": results})
    print("Results saved to result.json.")


def main():
    while True:
        print()
        print("=== Mini NPU Simulator ===")
        print("[Select Mode]")
        print("1. User input (3x3)")
        print("2. Analyze data.json")
        print("0. Exit")

        choice = input("Select: ").strip()

        if choice == "1":
            grid = input_grid()
            result, scores = classify(grid)
            print(f"[MAC score] X={scores['X']}, +={scores['+']}")
            print(f"[Result] {result}")
            save_to_data_file(grid)
        elif choice == "2":
            analyze_data_file()
        elif choice == "0":
            print("Exiting the program.")
            break
        else:
            print("Please choose 0, 1, or 2.")


main()