import unittest

from models import Group, Student


class StudentTest(unittest.TestCase):
    def test_create_and_average(self):
        s = Student(" s01 ", "  Иванов   Иван ", [70, 90])
        self.assertEqual((s.student_id, s.name), ("S01", "Иванов Иван"))
        self.assertEqual(s.average(), 80)
        self.assertIsNone(Student("S02", "Ким Алия").average())

    def test_invalid_student(self):
        for sid, name in (("", "Иванов"), ("S1", "  "), ("S1", "Иванов2")):
            with self.assertRaises(ValueError):
                Student(sid, name)

    def test_grade_boundaries(self):
        s = Student("S1", "Иванов")
        s.add_grade(0)
        s.add_grade(100)
        for bad in (-0.5, 101):
            with self.assertRaises(ValueError):
                s.add_grade(bad)
        with self.assertRaises(TypeError):
            s.add_grade("90")
        self.assertEqual(s.grades, [0, 100])


class GroupTest(unittest.TestCase):
    def setUp(self):
        self.g = Group("ис25-21", max_size=2)
        self.g.add_student(Student("S1", "Петрова Анна", [95]))

    def test_capacity_and_duplicates(self):
        with self.assertRaises(ValueError):
            self.g.add_student(Student("s1", "Другой Студент"))
        self.g.add_student(Student("S2", "Иванов Иван", [60]))
        with self.assertRaises(ValueError):  # вместимость 2
            self.g.add_student(Student("S3", "Ким Алия"))

    def test_stats(self):
        self.g.add_student(Student("S2", "Иванов Иван", [65, 75]))
        self.assertEqual(self.g.code, "ИС25-21")
        self.assertEqual(self.g.average(), 78.33)
        self.assertEqual(self.g.best_student().student_id, "S1")
        self.assertIsNone(Group("ПУСТАЯ").best_student())

    def test_roundtrip_dict(self):
        copy = Group.from_dict(self.g.to_dict())
        self.assertEqual(copy.to_dict(), self.g.to_dict())


if __name__ == "__main__":
    unittest.main()
