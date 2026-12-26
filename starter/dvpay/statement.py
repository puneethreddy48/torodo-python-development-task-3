"""Grower payment statement. This module is complete. Do not change the layout:
the board approved it and the golden tests compare it character by character."""
from __future__ import annotations

from .bill import GrowerBill
from .cycle import Cycle
from .money import fmt

WIDTH = 60
LABELS = {
    "carry_forward": "opening carry-forward",
    "share_capital": "share capital",
    "loan": "loan",
    "inputs": "inputs on credit",
}


def _row(label: str, amount) -> str:
    return f"{label:<44}{fmt(amount):>16}"


def _avg(value) -> str:
    return "-" if value is None else f"{value:.2f}"


def render_statement(bill: GrowerBill, cycle: Cycle) -> str:
    rule = "-" * WIDTH
    lines = [
        "DEVAMALAI SMALL TEA GROWERS' CO-OPERATIVE (FICTIONAL)",
        f"Payment statement {cycle.id}  ({cycle.start:%d-%m-%Y} to {cycle.end:%d-%m-%Y})",
        rule,
        f"Grower : {bill.grower_code}  {bill.display_name}",
        f"Centre : {bill.centre_id}",
        rule,
        f"{'Leaf':<12}{'Kg':>10}{'Avg FLC':>10}{'Avg moist':>10}{'Amount':>18}",
    ]
    for line in (bill.clonal, bill.seedling):
        lines.append(
            f"{line.leaf.capitalize():<12}{fmt(line.kg):>10}{_avg(line.avg_flc):>10}"
            f"{_avg(line.avg_moisture):>10}{fmt(line.amount):>18}"
        )
    lines += [
        f"Below-standard kg (included above): {fmt(bill.below_standard_kg)}",
        f"Shifts supplied: {bill.shifts_supplied} of {bill.cycle_shifts} (bonus needs {bill.bonus_threshold})",
        rule,
        _row("Leaf value", bill.leaf_value),
        _row("Regular supplier bonus", bill.bonus),
        _row("GROSS", bill.gross),
    ]
    for d in bill.deductions:
        label = "Less: " + LABELS[d.kind] + (f" {d.ref}" if d.ref else "")
        row = _row(label, d.recovered)
        if d.recovered != d.due:
            row += f"  (due {fmt(d.due)})"
        lines.append(row)
    lines += [
        _row("NET", bill.net),
        _row("Rounding", bill.rounding),
        _row("AMOUNT PAID", bill.paid),
    ]
    payment = {
        "bank": f"Bank transfer to account ending {bill.account_last4}",
        "cash": f"Cash at centre {bill.centre_id}",
        "none": "Nothing to pay this cycle",
    }.get(bill.payment_mode, "NOT ROUTED")
    lines += [
        f"Payment: {payment}",
        rule,
        _row("Carried forward to next cycle", bill.carry_forward_closing),
    ]
    for loan_id, balance in bill.loan_balances:
        lines.append(_row(f"Loan {loan_id} balance after this cycle", balance))
    return "\n".join(lines) + "\n"
