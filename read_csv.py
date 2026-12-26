
import csv
from pathlib import Path

# Locate the provided CSV file
file_path = (
    Path(__file__).parent
    / "starter"
    / "data"
    / "collections_2026-11-C2.csv"
)

# Read the CSV
with open(file_path, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    print("CSV HEADERS:")
    print(reader.fieldnames)

    print("\nFIRST 5 RECORDS:")

    for i, row in enumerate(reader):
        if i == 5:
            break

        print(row)
