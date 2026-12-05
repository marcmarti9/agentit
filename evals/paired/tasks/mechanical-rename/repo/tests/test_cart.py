import unittest

from shop import calc
from shop.cart import Cart


class CartTests(unittest.TestCase):
    def test_total(self):
        cart = Cart()
        cart.add(2, 3)
        cart.add(5)
        self.assertEqual(11, cart.total())
        self.assertEqual(11, calc(cart.items))
