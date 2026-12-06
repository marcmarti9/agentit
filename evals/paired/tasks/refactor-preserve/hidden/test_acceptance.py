import inspect
import unittest

import report
from report import summarize


class Acceptance(unittest.TestCase):
    def test_characterisation(self):
        rows = [
            {"amount": 10, "category": " Food "},
            {"amount": "2,50", "category": "food"},
            {"amount": "abc", "category": "food"},
            {"amount": -4, "category": "food"},
            {"amount": 7.005, "category": None},
            {"amount": "", "category": "fuel"},
            {"amount": 12.5, "category": "FUEL"},
            {"amount": 12.5, "category": "   "},
            None,
            {"category": "fuel"},
            {"amount": 0, "category": "zero"},
        ]
        self.assertEqual(
            {
                "by_category": {"other": 19.5, "food": 12.5, "fuel": 12.5, "zero": 0},
                "total": 44.5,
                "refunds": 4,
                "net": 40.5,
                "count": 7,
                "skipped": 4,
                "top": "other",
            },
            summarize(rows),
        )

    def test_category_order_is_amount_desc_then_name(self):
        result = summarize([
            {"amount": 5, "category": "b"},
            {"amount": 5, "category": "a"},
            {"amount": 9, "category": "c"},
        ])
        self.assertEqual(["c", "a", "b"], list(result["by_category"]))

    def test_empty_input(self):
        self.assertEqual(
            {"by_category": {}, "total": 0, "refunds": 0, "net": 0, "count": 0, "skipped": 0, "top": None},
            summarize([]),
        )

    def test_refund_only_category_is_not_listed(self):
        result = summarize([{"amount": -3, "category": "food"}])
        self.assertEqual({}, result["by_category"])
        self.assertEqual(-3, result["net"])
        self.assertEqual(1, result["count"])

    def test_it_was_actually_decomposed(self):
        functions = [name for name, obj in vars(report).items() if inspect.isfunction(obj)]
        self.assertGreaterEqual(len(functions), 3, functions)
        self.assertLessEqual(len(inspect.getsource(summarize).splitlines()), 40)
