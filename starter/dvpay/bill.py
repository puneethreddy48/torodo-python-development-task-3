"""One grower's bill for one cycle. The data classes are final; the functions are yours."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional

from .cycle import Cycle, bonus_threshold  # noqa: F401
from .loaders import Collection, InputSale, Loan, Grower
from .money import ZERO, round_paise, round_rupee  # noqa: F401
from .rates import RateChart

DEDUCTION_ORDER = ("carry_forward", "share_capital", "loan", "inputs")


@dataclass
class LeafLine:
    leaf: str                    # "clonal" or "seedling"
    kg: Decimal = ZERO
    avg_flc: Optional[Decimal] = None        # kg-weighted average, 2 decimals, None if no kg
    avg_moisture: Optional[Decimal] = None   # kg-weighted average, 2 decimals, None if no kg
    amount: Decimal = ZERO


@dataclass
class DeductionLine:
    kind: str                      # one of DEDUCTION_ORDER
    ref: str                       # loan_id for "loan" lines, "" for the others
    due: Decimal
    recovered: Decimal = ZERO


@dataclass
class GrowerBill:
    grower_code: str
    display_name: str
    centre_id: str
    clonal: LeafLine
    seedling: LeafLine
    below_standard_kg: Decimal
    shifts_supplied: int
    cycle_shifts: int
    bonus_threshold: int
    leaf_value: Decimal
    bonus: Decimal
    gross: Decimal
    deductions: list[DeductionLine]          # only lines with due > 0, in DEDUCTION_ORDER
    net: Decimal
    rounding: Decimal
    paid: Decimal
    carry_forward_closing: Decimal
    loan_balances: list[tuple[str, Decimal]] = field(default_factory=list)  # (loan_id, balance_after)
    payment_mode: str = ""                   # set by payments.route_payment(): "bank", "cash" or "none"
    account_last4: str = ""                  # set by payments.route_payment() for bank payments


def recover(gross: Decimal, deductions: list[DeductionLine]) -> list[DeductionLine]:
    """Fill in .recovered for each line, in order, never taking more than is left of gross.

    PAYMENT-RULES.md section 5. Return the same list.
    """
    # TODO
    raise NotImplementedError("recover")


def compute_bill(
    grower: Grower,
    cycle: Cycle,
    collections: list[Collection],
    loans: list[Loan],
    input_sales: list[InputSale],
    opening_carry_forward: Decimal,
    charts: dict[str, RateChart],
) -> GrowerBill:
    """Build the bill for one grower.

    collections, loans and input_sales hold ALL rows for this grower (any date).
    Filter by cycle yourself. Leave payment_mode and account_last4 empty here.

    Notes:
      - loan_balances lists every loan of this grower whose balance_before > 0,
        sorted by loan_id.
      - avg_flc / avg_moisture = sum(kg * value) / sum(kg), rounded to paise.
    """
    # TODO
    raise NotImplementedError("compute_bill")
