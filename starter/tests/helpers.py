"""Small builders shared by the tests."""
from __future__ import annotations

from datetime import date
from decimal import Decimal
from pathlib import Path

from dvpay.loaders import Collection, InputSale, Loan, Grower

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
GOLDEN = Path(__file__).resolve().parent / "golden"

D = Decimal


def grower(code="G9001", joined=date(2015, 6, 1), mode="bank", account="123456789012", ifsc="NIRJ0000101",
           name="Test Grower", centre="C01") -> Grower:
    return Grower(code, name, centre, joined, mode, account, ifsc)


def bag(day, shift="M", leaf="clonal", kg="10.00", flc="70.4", moisture="2.2", code="G9001", centre="C01"):
    return Collection(date(2026, 11, day), shift, centre, code, leaf, D(kg), D(flc), D(moisture))


def loan(loan_id, instalment, balance, code="G9001"):
    return Loan(loan_id, code, "Test", D(instalment), D(balance))


def sale(day, amount, code="G9001", month=11):
    return InputSale("S0001", date(2026, month, day), code, "Tea fertiliser 50 kg bag", 1, D(amount))
