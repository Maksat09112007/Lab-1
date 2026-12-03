import unittest
from solution import average


class AverageTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(average([1, 2, 3, 4, 5]), 3)

    def test_single_element(self):
        self.assertEqual(average([7]), 7)

    def test_negative_and_zero(self):
        self.assertEqual(average([-5, 0, 5]), 0)

    def test_float(self):
        self.assertAlmostEqual(average([0.1, 0.2, 0.3]), 0.2)

    def test_tuple(self):
        self.assertEqual(average((2, 4)), 3)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            average([])

    def test_non_number(self):
        with self.assertRaises(ValueError):
            average([1, "2", 3])


if __name__ == "__main__":
    unittest.main()
