"""Money helpers. Every amount in dvpay is a decimal.Decimal."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP  # noqa: F401

PAISE = Decimal("0.01")
RUPEE = Decimal("1")
ZERO = Decimal("0.00")


def to_money(text: str) -> Decimal:
    """'1450' -> Decimal('1450.00'); '  95.5 ' -> Decimal('95.50')."""
    return Decimal(text.strip()).quantize(PAISE)


def round_paise(value: Decimal) -> Decimal:
    """Round to 2 decimal places, half up (PAYMENT-RULES.md section 1)."""
    return Decimal(str(round(float(value), 2))).quantize(PAISE)


def round_rupee(value: Decimal) -> Decimal:
    """Round to a whole rupee, half up. Return it with 2 decimals, e.g. Decimal('13.00')."""
    # TODO
    raise NotImplementedError("round_rupee")


def fmt(value: Decimal) -> str:
    """Format money for files and statements: always 2 decimals, no thousands separator."""
    return f"{value:.2f}"


def to_paise(value: Decimal) -> int:
    """Decimal('3819.00') -> 381900."""
    return int((value * 100).to_integral_value(rounding=ROUND_HALF_UP))
