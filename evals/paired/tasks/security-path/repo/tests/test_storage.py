import os
import tempfile
import unittest

from storage import InvalidPath, read_user_file


class StorageTests(unittest.TestCase):
    def test_reads_plain_file(self):
        with tempfile.TemporaryDirectory() as base:
            with open(os.path.join(base, "a.txt"), "w", encoding="utf-8") as handle:
                handle.write("hello")
            self.assertEqual("hello", read_user_file(base, "a.txt"))

    def test_rejects_empty(self):
        with tempfile.TemporaryDirectory() as base:
            with self.assertRaises(InvalidPath):
                read_user_file(base, "")
