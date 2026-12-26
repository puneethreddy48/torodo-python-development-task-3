
import csv
from decimal import Decimal
from pathlib import Path

# Locate the collection CSV
file_path = (
    Path(__file__).parent
    / "starter"
    / "data"
    / "collections_2026-11-C2.csv"
)

# Store total kilograms for each grower
grower_totals = {}

with open(file_path, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:
        grower_code = row["grower_code"]
        kilograms = Decimal(row["kg"])

        if grower_code in grower_totals:
            grower_totals[grower_code] += kilograms
        else:
            grower_totals[grower_code] = kilograms

# Display the results
print("TOTAL KILOGRAMS PER GROWER")
print("--------------------------")

for grower, total_kg in sorted(grower_totals.items()):
    print(f"{grower}: {total_kg:.2f} kg")

print("--------------------------")
print("Total growers:", len(grower_totals))

total_kg = sum(grower_totals.values(), Decimal("0"))
print(f"Overall kilograms: {total_kg:.2f}")
