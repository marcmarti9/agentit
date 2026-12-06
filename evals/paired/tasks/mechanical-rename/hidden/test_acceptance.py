import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class Acceptance(unittest.TestCase):
    def test_new_name_is_exported_and_works(self):
        import shop
        from shop.cart import Cart

        self.assertEqual(7, shop.compute_total([(2, 2), (3, 1)]))
        self.assertIn("compute_total", shop.__all__)
        cart = Cart()
        cart.add(4, 2)
        self.assertEqual(8, cart.total())

    def test_old_name_is_gone_from_code(self):
        import shop
        import shop.pricing

        self.assertFalse(hasattr(shop, "calc"))
        self.assertFalse(hasattr(shop.pricing, "calc"))

    def test_docs_use_new_name(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("compute_total", readme)
        self.assertNotIn("shop.calc", readme)
