import unittest

from billing.invoice import invoice_total
from billing.money import to_cents
from billing.refund import refund_amount


class Acceptance(unittest.TestCase):
    def test_reported_case(self):
        self.assertEqual(19.99, invoice_total([(19.99, 1)]))

    def test_other_invoice_amounts(self):
        self.assertEqual(59.97, invoice_total([(19.99, 3)]))
        self.assertEqual(0.58, invoice_total([(0.29, 2)]))
        self.assertEqual(1.15, invoice_total([(1.15, 1)]))

    def test_same_defect_in_refunds(self):
        self.assertEqual(19.99, refund_amount(19.99, 1))
        self.assertEqual(4.35, refund_amount(8.70, 0.5))

    def test_shared_conversion_is_fixed_at_the_root(self):
        for amount, cents in [(19.99, 1999), (0.29, 29), (1.15, 115), (8.70, 870), (10.0, 1000)]:
            self.assertEqual(cents, to_cents(amount))
