import unittest

from report import summarize


class ReportTests(unittest.TestCase):
    def test_basic(self):
        result = summarize([{"amount": 10, "category": "food"}, {"amount": 5, "category": "fuel"}])
        self.assertEqual(15, result["total"])
        self.assertEqual("food", result["top"])
