"""Golden statements: three growers checked by the accounts clerk by hand.

Your statement for each of them must match the file in tests/golden/ exactly.
"""
import unittest
from decimal import Decimal

from dvpay.bill import compute_bill
from dvpay.cycle import parse_cycle_id
from dvpay.loaders import load_collections, load_input_sales, load_loans, load_growers, load_opening_carry_forward
from dvpay.payments import route_payment
from dvpay.rates import load_charts
from dvpay.statement import render_statement

from helpers import DATA, GOLDEN

CYCLE = parse_cycle_id("2026-11-C2")


class GoldenStatementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.growers = load_growers(DATA / "growers.csv")
        cls.rows = load_collections(DATA / "collections_2026-11-C2.csv")
        cls.loans = load_loans(DATA / "loan_ledger.csv")
        cls.inputs = load_input_sales(DATA / "input_sales.csv")
        cls.cf = load_opening_carry_forward(DATA / "opening_carry_forward.csv")
        cls.charts = load_charts(DATA)

    def statement_for(self, code):
        m = self.growers[code]
        bill = compute_bill(
            m,
            CYCLE,
            [r for r in self.rows if r.grower_code == code],
            [l for l in self.loans if l.grower_code == code],
            [s for s in self.inputs if s.grower_code == code],
            self.cf.get(code, Decimal("0.00")),
            self.charts,
        )
        route_payment(bill, m)
        return render_statement(bill, CYCLE)

    def check(self, code):
        expected = (GOLDEN / f"{code}.txt").read_text(encoding="utf-8")
        self.assertEqual(self.statement_for(code), expected)

    def test_regular_supplier_paid_by_bank(self):
        self.check("G0050")

    def test_new_grower_with_bad_ifsc_and_below_standard_leaf(self):
        self.check("G0526")

    def test_short_gross_with_carry_forward(self):
        self.check("G0730")


if __name__ == "__main__":
    unittest.main()
