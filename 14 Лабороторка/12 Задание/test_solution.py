import unittest
from solution import remove_duplicates


class RemoveDuplicatesTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(remove_duplicates([1, 2, 2, 3, 1]), [1, 2, 3])

    def test_keeps_first_occurrence_order(self):
        self.assertEqual(remove_duplicates([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_empty(self):
        self.assertEqual(remove_duplicates([]), [])

    def test_all_same(self):
        self.assertEqual(remove_duplicates([5, 5, 5]), [5])

    def test_no_duplicates(self):
        self.assertEqual(remove_duplicates([9, 4, 7]), [9, 4, 7])

    def test_negative_and_zero(self):
        self.assertEqual(remove_duplicates([0, -1, 0, -1, 2]), [0, -1, 2])

    def test_original_not_changed(self):
        data = [1, 1, 2]
        remove_duplicates(data)
        self.assertEqual(data, [1, 1, 2])

    def test_not_a_list(self):
        with self.assertRaises(ValueError):
            remove_duplicates("1122")


if __name__ == "__main__":
    unittest.main()
