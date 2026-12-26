"""Decide how each grower is paid (PAYMENT-RULES.md section 7) and clean names for the bank."""
from __future__ import annotations

import re  # noqa: F401
from typing import Optional

from .bill import GrowerBill
from .loaders import Grower


def clean_account(account_no: str) -> str:
    """Remove spaces and hyphens. Do not validate here."""
    # TODO
    raise NotImplementedError("clean_account")


def clean_ifsc(ifsc: str) -> str:
    """Strip spaces and change to upper case. Do not validate here."""
    # TODO
    raise NotImplementedError("clean_ifsc")


def route_payment(bill: GrowerBill, grower: Grower) -> Optional[tuple[str, str]]:
    """Set bill.payment_mode (and bill.account_last4 for bank payments).

    Return an exception row as (reason, detail) for nothing_to_pay or
    invalid_bank_details, or None. (below_standard_leaf is written elsewhere.)
    """
    # TODO
    raise NotImplementedError("route_payment")


def bank_name(display_name: str, grower_code: str) -> str:
    """Beneficiary name for the bank file: exactly 30 characters (BANK-FILE-FORMAT.md)."""
    # TODO
    raise NotImplementedError("bank_name")
