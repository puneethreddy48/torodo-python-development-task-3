"""Build the NSB-BULK v1 upload file (see BANK-FILE-FORMAT.md)."""
from __future__ import annotations

from datetime import date

from .bill import GrowerBill  # noqa: F401
from .cycle import Cycle
from .loaders import Grower  # noqa: F401
from .money import to_paise  # noqa: F401
from .payments import bank_name, clean_account, clean_ifsc  # noqa: F401

DEBIT_ACCOUNT = "0004012000172635"


def build_bank_file(bills: list[GrowerBill], growers: dict[str, Grower], cycle: Cycle, pay_date: date) -> str:
    """Return the whole file as one string with CRLF line endings.

    Include only bills whose payment_mode is "bank", sorted by centre_id, then grower_code.
    """
    # TODO
    raise NotImplementedError("build_bank_file")
