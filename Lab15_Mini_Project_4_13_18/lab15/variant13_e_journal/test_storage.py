import json
import os
import tempfile
import unittest

import storage


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "journal.json")

    def tearDown(self):
        self.dir.cleanup()

    def test_missing_file_gives_empty_journal(self):
        self.assertEqual(storage.load_journal(self.path), {})

    def test_save_and_load_roundtrip(self):
        data = {"Иванов Иван": [70, 90.5], "Петрова Анна": []}
        storage.save_journal(data, self.path)
        self.assertEqual(storage.load_journal(self.path), data)
        self.assertFalse(os.path.exists(self.path + ".tmp"))

    def test_corrupted_file(self):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write("{не json")
        with self.assertRaises(ValueError):
            storage.load_journal(self.path)

    def test_invalid_structure(self):
        for bad in ([1, 2], {"Иванов": 5}, {"Иванов": [150]},
                    {"Иванов Иван": [], "иванов иван": []}):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(bad, f)
            with self.assertRaises(ValueError):
                storage.load_journal(self.path)


if __name__ == "__main__":
    unittest.main()
