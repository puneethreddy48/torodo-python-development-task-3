"""Read the CSV files in data/ into small data classes."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path

from .money import to_money


@dataclass(frozen=True)
class Grower:
    grower_code: str
    display_name: str
    centre_id: str
    joined_on: date
    payment_mode: str   # "bank" or "cash"
    account_no: str     # as typed by the clerk, may need cleaning
    ifsc: str           # as typed by the clerk, may need cleaning


@dataclass(frozen=True)
class Collection:
    date: date
    shift: str          # "M" or "E"
    centre_id: str
    grower_code: str
    leaf: str         # "clonal" or "seedling"
    kg: Decimal
    flc: Decimal
    moisture: Decimal


@dataclass(frozen=True)
class Loan:
    loan_id: str
    grower_code: str
    purpose: str
    instalment: Decimal
    balance_before: Decimal


@dataclass(frozen=True)
class InputSale:
    sale_id: str
    date: date
    grower_code: str
    item: str
    quantity: int
    amount: Decimal


def _rows(path: Path):
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yield {k: (v or "").strip() for k, v in row.items()}


def load_growers(path: Path) -> dict[str, Grower]:
    out = {}
    for r in _rows(path):
        out[r["grower_code"]] = Grower(
            grower_code=r["grower_code"],
            display_name=r["display_name"],
            centre_id=r["centre_id"],
            joined_on=date.fromisoformat(r["joined_on"]),
            payment_mode=r["payment_mode"],
            account_no=r["account_no"],
            ifsc=r["ifsc"],
        )
    return out


def load_collections(path: Path) -> list[Collection]:
    return [
        Collection(
            date=date.fromisoformat(r["date"]),
            shift=r["shift"],
            centre_id=r["centre_id"],
            grower_code=r["grower_code"],
            leaf=r["leaf"],
            kg=float(r["kg"]),
            flc=Decimal(r["flc"]),
            moisture=Decimal(r["moisture"]),
        )
        for r in _rows(path)
    ]


def load_loans(path: Path) -> list[Loan]:
    return [
        Loan(r["loan_id"], r["grower_code"], r["purpose"], to_money(r["instalment"]),
             to_money(r["balance_before_cycle"]))
        for r in _rows(path)
    ]


def load_input_sales(path: Path) -> list[InputSale]:
    return [
        InputSale(r["sale_id"], date.fromisoformat(r["date"]), r["grower_code"], r["item"],
                 int(r["quantity"]), to_money(r["amount"]))
        for r in _rows(path)
    ]


def load_opening_carry_forward(path: Path) -> dict[str, Decimal]:
    return {r["grower_code"]: to_money(r["amount"]) for r in _rows(path)}
