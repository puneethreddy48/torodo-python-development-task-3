import unittest
from datetime import date
from decimal import Decimal as D

from dvpay.bill import DeductionLine, compute_bill, recover
from dvpay.cycle import parse_cycle_id
from dvpay.rates import load_charts

from helpers import DATA, bag, grower, loan, sale

C2 = parse_cycle_id("2026-11-C2")


class RecoverTests(unittest.TestCase):
    def test_enough_gross(self):
        lines = recover(D("1000.00"), [DeductionLine("loan", "L1", D("500.00")), DeductionLine("inputs", "", D("95.00"))])
        self.assertEqual([l.recovered for l in lines], [D("500.00"), D("95.00")])

    def test_short_gross_follows_the_order(self):
        lines = recover(D("340.20"), [
            DeductionLine("carry_forward", "", D("100.00")),
            DeductionLine("loan", "L1", D("300.00")),
            DeductionLine("inputs", "", D("95.00")),
        ])
        self.assertEqual([l.recovered for l in lines], [D("100.00"), D("240.20"), D("0.00")])


class ComputeBillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.charts = load_charts(DATA)

    def bill(self, g, bags, loans=(), sales=(), cf="0.00"):
        return compute_bill(g, C2, list(bags), list(loans), list(sales), D(cf), self.charts)

    def test_simple_bill_without_bonus(self):
        b = self.bill(grower(), [bag(d) for d in range(11, 21)])      # 10 morning bags of 10 kg at 29.50
        self.assertEqual(b.leaf_value, D("2950.00"))
        self.assertEqual((b.shifts_supplied, b.bonus_threshold, b.bonus), (10, 16, D("0.00")))
        self.assertEqual((b.net, b.paid, b.rounding), (D("2950.00"), D("2950.00"), D("0.00")))
        self.assertEqual((b.clonal.avg_flc, b.clonal.avg_moisture, b.seedling.avg_flc), (D("70.40"), D("2.20"), None))

    def test_rows_outside_the_cycle_are_ignored(self):
        bags = [bag(d) for d in range(11, 21)] + [bag(10, "E"), bag(21, "M")]
        b = self.bill(grower(), bags, sales=[sale(15, "1450.00"), sale(22, "1450.00")])
        self.assertEqual(b.clonal.kg, D("100.00"))
        self.assertEqual([(d.kind, d.due) for d in b.deductions], [("inputs", D("1450.00"))])

    def test_bonus_at_exactly_the_threshold(self):
        bags = [bag(d, s, kg="5.00") for d in range(11, 19) for s in ("M", "E")]   # 16 rounds, 80 kg
        self.assertEqual(self.bill(grower(), bags).bonus, D("40.00"))
        self.assertEqual(self.bill(grower(), bags[:-1]).bonus, D("0.00"))

    def test_clonal_and_seedling_in_one_round_count_once(self):
        bags = [bag(d, "M") for d in range(11, 21)] + [bag(d, "M", "seedling", flc="62.0", moisture="1.0") for d in range(11, 21)]
        self.assertEqual(self.bill(grower(), bags).shifts_supplied, 10)

    def test_share_capital_two_percent(self):
        b = self.bill(grower(joined=date(2026, 6, 1)), [bag(d) for d in range(11, 21)])
        self.assertEqual([(d.kind, d.due) for d in b.deductions], [("share_capital", D("59.00"))])

    def test_share_capital_is_capped(self):
        bags = [bag(d, s, kg="15.00") for d in range(11, 21) for s in ("M", "E")]
        b = self.bill(grower(joined=date(2026, 6, 1)), bags)
        self.assertEqual(b.bonus, D("150.00"))
        self.assertEqual(b.deductions[0].due, D("150.00"))

    def test_share_capital_365_day_boundary(self):
        bags = [bag(d) for d in range(11, 21)]
        self.assertEqual(self.bill(grower(joined=date(2025, 11, 20)), bags).deductions, [])
        self.assertEqual(self.bill(grower(joined=date(2025, 11, 21)), bags).deductions[0].kind, "share_capital")

    def test_short_gross_loans_and_carry_forward(self):
        b = self.bill(
            grower(),
            [bag(11, kg="5.35"), bag(12, kg="4.80")],                 # 157.83 + 141.60 = leaf value 299.43
            loans=[loan("L0002", "200.00", "1000.00"), loan("L0001", "500.00", "300.00")],
            sales=[sale(14, "95.00")],
            cf="100.00",
        )
        self.assertEqual(
            [(d.kind, d.ref, d.due, d.recovered) for d in b.deductions],
            [("carry_forward", "", D("100.00"), D("100.00")),
             ("loan", "L0001", D("300.00"), D("199.43")),
             ("loan", "L0002", D("200.00"), D("0.00")),
             ("inputs", "", D("95.00"), D("0.00"))],
        )
        self.assertEqual((b.net, b.paid), (D("0.00"), D("0.00")))
        self.assertEqual(b.carry_forward_closing, D("95.00"))
        self.assertEqual(b.loan_balances, [("L0001", D("100.57")), ("L0002", D("1000.00"))])


if __name__ == "__main__":
    unittest.main()
