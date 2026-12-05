import unittest

from billing.invoice import invoice_total
from billing.refund import refund_amount


class BillingTests(unittest.TestCase):
    def test_simple_total(self):
        self.assertEqual(30.0, invoice_total([(10.0, 3)]))

    def test_full_refund(self):
        self.assertEqual(10.0, refund_amount(10.0, 1))
