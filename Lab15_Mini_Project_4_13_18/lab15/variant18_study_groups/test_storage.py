import json
import os
import tempfile
import unittest

import storage
from registry import GroupRegistry


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "groups.json")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, data):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False))

    def test_missing_file(self):
        self.assertEqual(storage.load_registry(self.path).groups, {})

    def test_save_load_roundtrip(self):
        r = GroupRegistry()
        r.add_group("ИС25-21")
        r.add_student("ИС25-21", "S1", "Иванов Иван")
        r.add_grade("S1", 88.5)
        storage.save_registry(r, self.path)
        loaded = storage.load_registry(self.path)
        self.assertEqual(loaded.to_dict(), r.to_dict())

    def test_corrupted_json(self):
        self.write("{groups: ")
        with self.assertRaises(ValueError):
            storage.load_registry(self.path)

    def test_inconsistent_file_rejected(self):
        student = {"id": "S1", "name": "Иванов Иван", "grades": []}
        bad_files = [
            {"groups": [{"code": "A", "students": [student]},
                        {"code": "B", "students": [student]}]},   # один ID в двух группах
            {"groups": [{"code": "A"}, {"code": "a"}]},             # группа дважды
            {"groups": [{"code": "A", "students": [{"id": "S1", "name": "Ким",
                                                    "grades": [120]}]}]},
            {"groups": [{"code": "A", "students": [{"name": "Без ID"}]}]},
            {"groups": [{"code": "A", "max_size": 1,
                         "students": [student, dict(student, id="S2")]}]},
            [1, 2, 3],
        ]
        for data in bad_files:
            with self.subTest(data=data):
                self.write(data)
                with self.assertRaises(ValueError):
                    storage.load_registry(self.path)

    def test_save_refuses_inconsistent(self):
        r = GroupRegistry()
        r.add_group("A")
        r.add_group("B")
        s = r.add_student("A", "S1", "Иванов Иван")
        r.groups["B"].students["S1"] = s
        with self.assertRaises(ValueError):
            storage.save_registry(r, self.path)
        self.assertFalse(os.path.exists(self.path))


if __name__ == "__main__":
    unittest.main()
