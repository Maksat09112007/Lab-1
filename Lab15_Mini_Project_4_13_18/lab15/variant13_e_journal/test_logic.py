import unittest

import logic


class ELogicTest(unittest.TestCase):
    def setUp(self):
        self.j = {}
        logic.add_student(self.j, "Иванов Иван")
        logic.add_student(self.j, "Петрова Анна")
        logic.add_student(self.j, "Сидоров Пётр")
        logic.add_grade(self.j, "Иванов Иван", 70)
        logic.add_grade(self.j, "Иванов Иван", 90)
        logic.add_grade(self.j, "Петрова Анна", 95)

    def test_add_student_normalizes_name(self):
        name = logic.add_student(self.j, "  Ким   Алия ")
        self.assertEqual(name, "Ким Алия")
        self.assertIn("Ким Алия", self.j)

    def test_duplicate_student(self):
        with self.assertRaises(ValueError):
            logic.add_student(self.j, "Иванов  Иван")

    def test_duplicate_ignores_case(self):
        with self.assertRaises(ValueError):
            logic.add_student(self.j, "иванов иван")
        logic.add_grade(self.j, "ПЕТРОВА АННА", 80)
        self.assertEqual(self.j["Петрова Анна"], [95, 80])

    def test_invalid_names(self):
        for bad in ("", "   ", "Иванов2"):
            with self.assertRaises(ValueError):
                logic.add_student(self.j, bad)

    def test_grade_boundaries(self):
        logic.add_grade(self.j, "Сидоров Пётр", 0)
        logic.add_grade(self.j, "Сидоров Пётр", 100)
        self.assertEqual(self.j["Сидоров Пётр"], [0, 100])
        for bad in (-1, 101):
            with self.assertRaises(ValueError):
                logic.add_grade(self.j, "Сидоров Пётр", bad)
        self.assertEqual(self.j["Сидоров Пётр"], [0, 100])

    def test_grade_unknown_student(self):
        with self.assertRaises(KeyError):
            logic.add_grade(self.j, "Неизвестный", 50)

    def test_parse_score_errors(self):
        self.assertEqual(logic.parse_score("88,5"), 88.5)
        for bad in ("", "пять"):
            with self.assertRaises(ValueError):
                logic.parse_score(bad)

    def test_search_case_insensitive(self):
        self.assertEqual(logic.find_students(self.j, "ИВА"), ["Иванов Иван"])
        self.assertEqual(logic.find_students(self.j, "ров"),
                         ["Петрова Анна", "Сидоров Пётр"])
        self.assertEqual(logic.find_students(self.j, "Зайцев"), [])
        with self.assertRaises(ValueError):
            logic.find_students(self.j, " ")

    def test_sort_by_average(self):
        self.assertEqual(logic.sorted_students(self.j, "average"),
                         [("Петрова Анна", 95.0), ("Иванов Иван", 80.0),
                          ("Сидоров Пётр", None)])

    def test_sort_by_name_and_bad_key(self):
        names = [n for n, _ in logic.sorted_students(self.j, "name")]
        self.assertEqual(names, ["Иванов Иван", "Петрова Анна", "Сидоров Пётр"])
        with self.assertRaises(ValueError):
            logic.sorted_students(self.j, "age")

    def test_group_average(self):
        self.assertEqual(logic.group_average(self.j), 85.0)
        with self.assertRaises(ValueError):
            logic.group_average({"Пустой": []})

    def test_remove_student(self):
        logic.remove_student(self.j, "Сидоров Пётр")
        self.assertNotIn("Сидоров Пётр", self.j)
        with self.assertRaises(KeyError):
            logic.remove_student(self.j, "Сидоров Пётр")


if __name__ == "__main__":
    unittest.main()
