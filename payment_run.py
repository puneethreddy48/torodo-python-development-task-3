
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

RATE = Decimal("24.50")

def round_money(amount):
    return amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

def generate_payments(input_file, output_file):

    grower_totals = {}

    # Read collection records
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            grower = row["grower_code"]
            kg = Decimal(row["kg"])

            grower_totals[grower] = (
                grower_totals.get(grower, Decimal("0")) + kg
            )

    total_kg = Decimal("0")
    total_payment = Decimal("0")

    # Generate payment CSV
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "grower_code",
            "total_kg",
            "payment"
        ])

        for grower, kg in sorted(grower_totals.items()):

            payment = round_money(kg * RATE)

            total_kg += kg
            total_payment += payment

            writer.writerow([
                grower,
                f"{kg:.2f}",
                f"{payment:.2f}"
            ])

    print("\nPAYMENT RUN COMPLETED")
    print("--------------------------")
    print("Total growers:", len(grower_totals))
    print(f"Total kilograms: {total_kg:.2f}")
    print(f"Total payment: Rs. {total_payment:.2f}")
    print("Generated file:", output_file)


if __name__ == "__main__":

    base = Path(__file__).parent

    input_file = base / "starter" / "data" / "collections_2026-11-C2.csv"
    output_file = base / "payment_list.csv"

    generate_payments(input_file, output_file)
