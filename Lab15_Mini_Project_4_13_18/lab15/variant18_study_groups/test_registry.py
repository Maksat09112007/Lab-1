import unittest

from registry import GroupRegistry


class RegistryTest(unittest.TestCase):
    def setUp(self):
        self.r = GroupRegistry()
        self.r.add_group("ИС25-21")
        self.r.add_group("ИС25-22", max_size=1)
        self.r.add_student("ИС25-21", "S1", "Иванов Иван")
        self.r.add_student("ИС25-21", "S2", "Петрова Анна")
        self.r.add_grade("S1", 70)
        self.r.add_grade("s1", 90)
        self.r.add_grade("S2", 100)

    def test_duplicate_group(self):
        with self.assertRaises(ValueError):
            self.r.add_group(" ис25-21 ")

    def test_student_id_unique_across_groups(self):
        with self.assertRaises(ValueError):
            self.r.add_student("ИС25-22", "S1", "Двойник Иван")
        self.assertEqual(len(self.r.groups["ИС25-22"].students), 0)

    def test_unknown_group_and_student(self):
        with self.assertRaises(KeyError):
            self.r.add_student("НЕТ-01", "S9", "Ким Алия")
        with self.assertRaises(KeyError):
            self.r.add_grade("S99", 50)

    def test_move_student(self):
        self.r.move_student("S1", "ИС25-22")
        self.assertIn("S1", self.r.groups["ИС25-22"].students)
        self.assertNotIn("S1", self.r.groups["ИС25-21"].students)
        self.assertEqual(self.r.check_consistency(), [])

    def test_move_to_full_group_keeps_state(self):
        self.r.move_student("S1", "ИС25-22")
        with self.assertRaises(ValueError):  # вместимость 1
            self.r.move_student("S2", "ИС25-22")
        self.assertIn("S2", self.r.groups["ИС25-21"].students)

    def test_find_students(self):
        found = self.r.find_students("ИВ")
        self.assertEqual([(c, s.student_id) for c, s in found], [("ИС25-21", "S1")])
        self.assertEqual(self.r.find_students("Зайцев"), [])

    def test_statistics(self):
        rows, total = self.r.statistics()
        self.assertEqual(rows[0], {"group": "ИС25-21", "students": 2, "average": 86.67,
                                   "best": "Петрова Анна (100.0)"})
        self.assertEqual(rows[1]["average"], None)
        self.assertEqual(total, {"groups": 2, "students": 2, "average": 86.67})

    def test_consistency_detects_duplicate(self):
        student = self.r.groups["ИС25-21"].students["S1"]
        self.r.groups["ИС25-22"].students["S1"] = student  # порча данных в обход API
        problems = self.r.check_consistency()
        self.assertEqual(len(problems), 1)
        self.assertIn("S1", problems[0])

    def test_remove_group_with_students(self):
        with self.assertRaises(ValueError):
            self.r.remove_group("ИС25-21")
        self.r.remove_group("ИС25-22")
        self.assertNotIn("ИС25-22", self.r.groups)


if __name__ == "__main__":
    unittest.main()
