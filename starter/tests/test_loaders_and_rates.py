import unittest
from decimal import Decimal as D

from dvpay.loaders import load_collections, load_growers
from dvpay.rates import load_charts

from helpers import DATA


class LoaderTests(unittest.TestCase):
    def test_growers(self):
        growers = load_growers(DATA / "growers.csv")
        self.assertEqual(len(growers), 165)

    def test_collection_values_are_decimals(self):
        rows = load_collections(DATA / "collections_2026-11-C2.csv")
        self.assertGreater(len(rows), 3000)
        for r in rows[:50]:
            self.assertIsInstance(r.kg, D)
            self.assertIsInstance(r.flc, D)
            self.assertIsInstance(r.moisture, D)


class RateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.charts = load_charts(DATA)

    def test_exact_cells(self):
        self.assertEqual(self.charts["clonal"].rate_for(D("70.0"), D("2.5")), (D("29.50"), False))
        self.assertEqual(self.charts["clonal"].rate_for(D("75.0"), D("0.0")), (D("34.00"), False))
        self.assertEqual(self.charts["seedling"].rate_for(D("62.0"), D("1.0")), (D("25.20"), False))
        self.assertEqual(self.charts["seedling"].rate_for(D("70.0"), D("3.0")), (D("27.70"), False))
        self.assertEqual(self.charts["clonal"].rate_for(D("50.0"), D("0.0")), (D("22.00"), False))
        self.assertEqual(self.charts["seedling"].rate_for(D("45.0"), D("0.0")), (D("19.00"), False))

    def test_flc_rounds_down_and_moisture_rounds_up(self):
        self.assertEqual(self.charts["clonal"].rate_for(D("70.4"), D("2.2")), (D("29.50"), False))
        self.assertEqual(self.charts["clonal"].rate_for(D("70.9"), D("2.1")), (D("29.50"), False))
        self.assertEqual(self.charts["seedling"].rate_for(D("62.7"), D("0.1")), self.charts["seedling"].rate_for(D("62.0"), D("0.5")))

    def test_below_standard_flc(self):
        self.assertEqual(self.charts["clonal"].rate_for(D("49.9"), D("1.0")), (D("12.00"), True))
        self.assertEqual(self.charts["seedling"].rate_for(D("44.9"), D("1.0")), (D("10.00"), True))

    def test_wet_leaf_is_below_standard(self):
        self.assertEqual(self.charts["clonal"].rate_for(D("70.0"), D("6.0")), (D("27.40"), False))
        self.assertEqual(self.charts["clonal"].rate_for(D("70.0"), D("6.1")), (D("12.00"), True))
        self.assertEqual(self.charts["seedling"].rate_for(D("60.0"), D("7.2")), (D("10.00"), True))

    def test_above_the_chart_uses_the_top_row(self):
        self.assertEqual(self.charts["clonal"].rate_for(D("88.5"), D("0.0")), (D("38.50"), False))
        self.assertEqual(self.charts["clonal"].rate_for(D("86.0"), D("1.0")), self.charts["clonal"].rate_for(D("85.0"), D("1.0")))
        self.assertEqual(self.charts["seedling"].rate_for(D("83.0"), D("0.0")), (D("33.50"), False))


if __name__ == "__main__":
    unittest.main()
