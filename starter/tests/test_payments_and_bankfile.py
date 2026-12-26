import unittest
from datetime import date
from decimal import Decimal as D

from dvpay.bankfile import build_bank_file
from dvpay.bill import GrowerBill, LeafLine
from dvpay.cycle import parse_cycle_id
from dvpay.payments import bank_name, route_payment

from helpers import grower

C2 = parse_cycle_id("2026-11-C2")


def bill(code="G9001", paid="3819.00", centre="C01"):
    z = D("0.00")
    return GrowerBill(code, "Test Grower", centre, LeafLine("clonal"), LeafLine("seedling"), z, 0, 20, 16, z, z, z, [],
                      D(paid), z, D(paid), z)


class BankNameTests(unittest.TestCase):
    def test_punctuation_becomes_spaces(self):
        self.assertEqual(bank_name("Jacinta D'Souza", "G0001"), "JACINTA D SOUZA".ljust(30))
        self.assertEqual(bank_name("K. R. Palanisamy", "G0001"), "K R PALANISAMY".ljust(30))

    def test_spaces_collapse_and_long_names_are_cut(self):
        self.assertEqual(bank_name("Revathi  Murugesan", "G0001"), "REVATHI MURUGESAN".ljust(30))
        self.assertEqual(bank_name("Thirunavukkarasu Kandasamy Annamalai-Velusamy", "G0001"), "THIRUNAVUKKARASU KANDASAMY ANN")

    def test_name_with_no_latin_letters(self):
        self.assertEqual(bank_name("செல்வி முருகன்", "G0588"), "MEMBER G0588".ljust(30))


class RouteTests(unittest.TestCase):
    def test_valid_bank_details_after_cleaning(self):
        b = bill()
        self.assertIsNone(route_payment(b, grower(account="3011-7745 2291", ifsc=" nirj0000102 ")))
        self.assertEqual((b.payment_mode, b.account_last4), ("bank", "2291"))

    def test_invalid_ifsc_falls_back_to_cash(self):
        b = bill()
        self.assertEqual(route_payment(b, grower(ifsc="NIRJO000117")), ("invalid_bank_details", "ifsc"))
        self.assertEqual(b.payment_mode, "cash")

    def test_both_details_invalid(self):
        b = bill()
        self.assertEqual(route_payment(b, grower(account="4471902", ifsc="NIRJ000101")),
                         ("invalid_bank_details", "account_no;ifsc"))

    def test_cash_grower(self):
        b = bill()
        self.assertIsNone(route_payment(b, grower(mode="cash", account="", ifsc="")))
        self.assertEqual(b.payment_mode, "cash")

    def test_nothing_to_pay(self):
        b = bill(paid="0.00")
        self.assertEqual(route_payment(b, grower()), ("nothing_to_pay", ""))
        self.assertEqual(b.payment_mode, "none")


class BankFileTests(unittest.TestCase):
    def test_layout(self):
        growers = {
            "G0002": grower("G0002", account="123456789012", ifsc="NIRJ0000101", name="Selvi Raman", centre="C02"),
            "G0009": grower("G0009", account="98765432101", ifsc="NIRJ0000117", name="Senthil Kumar", centre="C01"),
            "G0004": grower("G0004", mode="cash", account="", ifsc="", name="Kamala Velu", centre="C01"),
        }
        bills = [bill("G0002", "3819.00", "C02"), bill("G0009", "1200.00", "C01"), bill("G0004", "500.00", "C01")]
        for b in bills:
            route_payment(b, growers[b.grower_code])
        text = build_bank_file(bills, growers, C2, date(2026, 11, 23))
        self.assertTrue(text.endswith("\r\n"))
        lines = text.split("\r\n")[:-1]
        self.assertTrue(all(len(line) == 80 for line in lines))
        self.assertEqual(lines[0], "H202611230004012000172635DVPAY202611C2" + " " * 42)
        self.assertEqual(lines[1], "D000010000098765432101NIRJ0000117000000120000" + "SENTHIL KUMAR".ljust(30) + "G0009")
        self.assertEqual(lines[2], "D000020000123456789012NIRJ0000101000000381900" + "SELVI RAMAN".ljust(30) + "G0002")
        self.assertEqual(lines[3], "T00002" + "000000000501900" + " " * 59)
        self.assertEqual(len(lines), 4)


if __name__ == "__main__":
    unittest.main()
