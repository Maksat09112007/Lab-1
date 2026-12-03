"""Творческое задание (тесты написаны ДО реализации).
Новое требование: необязательный параметр ndigits - округление результата."""
import unittest
from solution import average


class AverageRoundingTests(unittest.TestCase):
    def test_round_two_digits(self):
        self.assertEqual(average([1, 2, 2], 2), 1.67)

    def test_round_zero_digits(self):
        self.assertEqual(average([1, 2, 4], 0), 2)

    def test_default_no_rounding(self):
        self.assertAlmostEqual(average([1, 2, 2]), 5 / 3)

    def test_invalid_ndigits(self):
        with self.assertRaises(ValueError):
            average([1, 2], "2")


if __name__ == "__main__":
    unittest.main()
