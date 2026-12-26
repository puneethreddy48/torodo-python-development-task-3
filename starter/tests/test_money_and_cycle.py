import unittest
from datetime import date
from decimal import Decimal as D

from dvpay.cycle import bonus_threshold, parse_cycle_id
from dvpay.money import round_paise, round_rupee, to_money, to_paise


class MoneyTests(unittest.TestCase):
    def test_to_money(self):
        self.assertEqual(to_money(" 95.5 "), D("95.50"))

    def test_round_paise_half_up(self):
        self.assertEqual(round_paise(D("1.005")), D("1.01"))
        self.assertEqual(round_paise(D("0.125")), D("0.13"))

    def test_round_paise_classic_float_trap(self):
        self.assertEqual(round_paise(D("2.675")), D("2.68"))

    def test_round_paise_of_a_pour(self):
        # 12.35 kg at Rs 33.10 = 408.7850
        self.assertEqual(round_paise(D("12.35") * D("33.10")), D("408.79"))

    def test_round_rupee(self):
        self.assertEqual(round_rupee(D("12.50")), D("13.00"))
        self.assertEqual(round_rupee(D("12.49")), D("12.00"))
        self.assertEqual(round_rupee(D("3139.96")), D("3140.00"))
        self.assertEqual(round_rupee(D("0.00")), D("0.00"))

    def test_to_paise(self):
        self.assertEqual(to_paise(D("3819.00")), 381900)


class CycleTests(unittest.TestCase):
    def test_c1_and_c2(self):
        c1, c2 = parse_cycle_id("2026-11-C1"), parse_cycle_id("2026-11-C2")
        self.assertEqual((c1.start, c1.end), (date(2026, 11, 1), date(2026, 11, 10)))
        self.assertEqual((c2.start, c2.end, c2.shifts), (date(2026, 11, 11), date(2026, 11, 20), 20))

    def test_c3_in_a_30_day_month(self):
        c = parse_cycle_id("2026-11-C3")
        self.assertEqual((c.start, c.end), (date(2026, 11, 21), date(2026, 11, 30)))

    def test_c3_in_a_31_day_month(self):
        c = parse_cycle_id("2026-12-C3")
        self.assertEqual((c.end, c.shifts), (date(2026, 12, 31), 22))

    def test_c3_in_february(self):
        c = parse_cycle_id("2027-02-C3")
        self.assertEqual((c.end, c.shifts), (date(2027, 2, 28), 16))

    def test_bad_cycle_id(self):
        with self.assertRaises(ValueError):
            parse_cycle_id("2026-11-C4")

    def test_default_pay_date(self):
        self.assertEqual(parse_cycle_id("2026-11-C2").default_pay_date, date(2026, 11, 23))

    def test_bonus_threshold_rounds_up(self):
        self.assertEqual([bonus_threshold(n) for n in (20, 22, 16, 18)], [16, 18, 13, 15])


if __name__ == "__main__":
    unittest.main()
