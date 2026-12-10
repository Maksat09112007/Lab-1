import math
import unittest

from logic import (add_score, average, overall_average, parse_score,
                   report, subject_average, validate_score)


class ScoreValidationTest(unittest.TestCase):
    def test_parse_correct(self):
        self.assertEqual(parse_score("85"), 85)
        self.assertEqual(parse_score(" 72,5 "), 72.5)

    def test_boundaries_accepted(self):
        self.assertEqual(validate_score(0), 0)
        self.assertEqual(validate_score(100), 100)

    def test_out_of_range_rejected(self):
        for bad in (-1, 100.5, 101, math.inf, math.nan):
            with self.assertRaises(ValueError):
                validate_score(bad)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            parse_score("   ")

    def test_not_a_number(self):
        with self.assertRaises(ValueError):
            parse_score("отлично")
        with self.assertRaises(TypeError):
            validate_score(True)


class JournalTest(unittest.TestCase):
    def setUp(self):
        self.journal = {}

    def test_average(self):
        self.assertEqual(average([60, 80]), 70)
        self.assertEqual(average([90, 85, 70]), 81.67)

    def test_average_empty(self):
        with self.assertRaises(ValueError):
            average([])

    def test_add_and_subject_average(self):
        add_score(self.journal, "Математика", 90)
        add_score(self.journal, "  Математика ", 70)  # тот же предмет
        self.assertEqual(self.journal, {"Математика": [90, 70]})
        self.assertEqual(subject_average(self.journal, "Математика"), 80)

    def test_invalid_score_not_added(self):
        add_score(self.journal, "Физика", 50)
        with self.assertRaises(ValueError):
            add_score(self.journal, "Физика", 150)
        self.assertEqual(self.journal["Физика"], [50])

    def test_empty_subject(self):
        with self.assertRaises(ValueError):
            add_score(self.journal, "", 50)

    def test_unknown_subject(self):
        with self.assertRaises(KeyError):
            subject_average(self.journal, "История")

    def test_overall_and_report(self):
        add_score(self.journal, "Физика", 100)
        add_score(self.journal, "Математика", 60)
        add_score(self.journal, "Математика", 80)
        self.assertEqual(overall_average(self.journal), 80)
        self.assertEqual(report(self.journal),
                         [("Математика", 2, 70), ("Физика", 1, 100)])


if __name__ == "__main__":
    unittest.main()
