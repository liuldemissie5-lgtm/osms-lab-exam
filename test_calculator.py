import unittest

from calculator import add, subtract


class TestCalculator(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_and_zero(self):
        self.assertEqual(add(-4, 4), 0)
        self.assertEqual(add(0, 0), 0)

    def test_add_floats(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -2), -3)
        self.assertEqual(subtract(0, 5), -5)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(5.5, 2.0), 3.5)


if __name__ == "__main__":
    unittest.main()
