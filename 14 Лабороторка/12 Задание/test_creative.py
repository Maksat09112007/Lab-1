"""Творческое задание (тесты написаны ДО реализации).
Новое требование: параметр keep ("first" по умолчанию / "last")."""
import unittest
from solution import remove_duplicates


class RemoveDuplicatesKeepTests(unittest.TestCase):
    def test_keep_last(self):
        self.assertEqual(remove_duplicates([1, 2, 1, 3, 2], keep="last"), [1, 3, 2])

    def test_keep_first_explicit(self):
        self.assertEqual(remove_duplicates([1, 2, 1], keep="first"), [1, 2])

    def test_default_is_first(self):
        self.assertEqual(remove_duplicates([4, 5, 4]), [4, 5])

    def test_invalid_keep(self):
        with self.assertRaises(ValueError):
            remove_duplicates([1, 2], keep="middle")


if __name__ == "__main__":
    unittest.main()
