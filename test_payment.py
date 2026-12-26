from decimal import Decimal
from payment_run import round_money, RATE

def calculate_payment(kg):
    return round_money(Decimal(str(kg)) * RATE)

assert calculate_payment("10") == Decimal("245.00")

assert calculate_payment("0") == Decimal("0.00")

assert calculate_payment("20") == Decimal("490.00")

print("All 3 tests passed!")