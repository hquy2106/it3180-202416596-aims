import unittest

from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc


class TestCart(unittest.TestCase):
    def test_total_cost(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("The Lion King", "Animation", "Roger Allers", 87, 19.95))
        cart.add_dvd(DigitalVideoDisc("Star Wars", "Science Fiction", "George Lucas", 87, 24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", "Animation", cost=18.99))
        self.assertAlmostEqual(cart.total_cost(), 63.89, places=2)

    def test_add_dvd_until_full(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DigitalVideoDisc(f"DVD {i + 1}", cost=10.0)))
        self.assertFalse(cart.add_dvd(DigitalVideoDisc("DVD 21", cost=10.0)))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)

    def test_discount_valid(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Movie", cost=100.0))
        self.assertAlmostEqual(cart.total_cost_with_discount(20), 80.0, places=2)

    def test_discount_invalid_percent(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Movie", cost=100.0))
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(-5)

    def test_sort_by_title(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        titles = [dvd.title for dvd in cart.sort_by_title()]
        self.assertEqual(titles, ["Aladdin", "Star Wars", "The Lion King"])

    def test_sort_by_cost(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        costs = [dvd.cost for dvd in cart.sort_by_cost()]
        self.assertEqual(costs, [24.95, 19.95, 18.99])


if __name__ == "__main__":
    unittest.main()
