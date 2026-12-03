import unittest
from solution import is_balanced


class BracketsTests(unittest.TestCase):
    def test_simple(self):
        self.assertTrue(is_balanced("()"))

    def test_nested(self):
        self.assertTrue(is_balanced("(())"))

    def test_sequence(self):
        self.assertTrue(is_balanced("()()"))

    def test_empty(self):
        self.assertTrue(is_balanced(""))

    def test_wrong_order(self):
        self.assertFalse(is_balanced(")("))

    def test_closing_first_equal_count(self):
        self.assertFalse(is_balanced("))(("))

    def test_unclosed(self):
        self.assertFalse(is_balanced("(()"))

    def test_extra_closing(self):
        self.assertFalse(is_balanced("())"))

    def test_invalid_character(self):
        with self.assertRaises(ValueError):
            is_balanced("(a)")

    def test_not_a_string(self):
        with self.assertRaises(ValueError):
            is_balanced(123)


if __name__ == "__main__":
    unittest.main()
