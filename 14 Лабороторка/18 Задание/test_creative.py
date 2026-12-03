"""Творческое задание (тесты написаны ДО реализации).
Новое требование: параметр ignore_other - игнорировать посторонние символы."""
import unittest
from solution import is_balanced


class IgnoreOtherTests(unittest.TestCase):
    def test_expression_ok(self):
        self.assertTrue(is_balanced("(a+b)*(c)", ignore_other=True))

    def test_expression_unclosed(self):
        self.assertFalse(is_balanced("(a+b", ignore_other=True))

    def test_only_letters(self):
        self.assertTrue(is_balanced("abc", ignore_other=True))

    def test_default_still_raises(self):
        with self.assertRaises(ValueError):
            is_balanced("(a)")


if __name__ == "__main__":
    unittest.main()
