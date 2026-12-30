import unittest
from basket import Basket


class TestBasket(unittest.TestCase):

    def setUp(self):
        self.basket = Basket()

    def test_add_item(self):
        self.basket.add_item("Pizza", 100)
        self.assertEqual(self.basket.get_total(), 100)

    def test_increase_quantity(self):
        self.basket.add_item("Pizza", 100)
        self.basket.increase_quantity("Pizza")
        self.assertEqual(self.basket.get_total(), 200)

    def test_decrease_quantity(self):
        self.basket.add_item("Pizza", 100, 2)
        self.basket.decrease_quantity("Pizza")
        self.assertEqual(self.basket.get_total(), 100)

    def test_remove_item_at_zero(self):
        self.basket.add_item("Pizza", 100)
        self.basket.decrease_quantity("Pizza")
        self.assertEqual(self.basket.get_total(), 0)

    def test_max_quantity(self):
        self.basket.add_item("Pizza", 100, 5)

        with self.assertRaises(ValueError):
            self.basket.increase_quantity("Pizza")

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            self.basket.add_item("Pizza", 0)

    def test_total_price(self):
        self.basket.add_item("Pizza", 100, 2)
        self.basket.add_item("Burger", 50, 1)
        self.assertEqual(self.basket.get_total(), 250)


if __name__ == "__main__":
    unittest.main(verbosity=2)